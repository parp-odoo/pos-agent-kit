#!/usr/bin/env python3
"""Record docs/skills.gif: the kit's skills in the Claude Code `/` menu.

Drives a real `claude` session in a pseudo-terminal (no prompt is sent), keeps
only the menu and the input box (no header with account or path), and writes
an asciinema cast. Needs `pip install pyte`, the skills linked by
`install.sh --skills`, and an empty folder to run in (its trust prompt is
answered Yes).

    python3 docs/record_skills.py /tmp/skills.cast "$(mktemp -d)"
    agg --font-size 18 --theme monokai --last-frame-duration 3 /tmp/skills.cast docs/skills.gif
"""
import fcntl, json, os, pty, select, signal, struct, sys, termios, time
import pyte

OUT, CWD = sys.argv[1], sys.argv[2]
COLS, ROWS, WINDOW = 104, 30, 7
CAPTION = "\033[2mClaude Code after  pos-agent-kit/install.sh --skills  (real session, menu only)\033[0m"
screen = pyte.Screen(COLS, ROWS); stream = pyte.ByteStream(screen)
pid, fd = pty.fork()
if pid == 0:
    os.chdir(CWD)
    os.environ.update(TERM="xterm-256color")
    os.execvp("claude", ["claude"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", ROWS, COLS, 0, 0))

def pump(sec):
    end = time.time() + sec
    while time.time() < end:
        if select.select([fd], [], [], 0.03)[0]:
            stream.feed(os.read(fd, 65536))

NAMED = {"black": 30, "red": 31, "green": 32, "brown": 33, "yellow": 33, "blue": 34,
         "magenta": 35, "cyan": 36, "white": 37}

def sgr(ch):
    codes = ["0"]
    if ch.bold: codes.append("1")
    if ch.italics: codes.append("3")
    if ch.reverse: codes.append("7")
    for color, base in ((ch.fg, 0), (ch.bg, 10)):
        if color == "default": continue
        if color in NAMED: codes.append(str(NAMED[color] + base))
        elif len(color) == 6:
            r, g, b = (int(color[i:i + 2], 16) for i in (0, 2, 4))
            codes.append(f"{38 + base};2;{r};{g};{b}")
    return "\033[" + ";".join(codes) + "m"

def window():
    lines = screen.display
    bottom = max(i for i, l in enumerate(lines) if l.startswith("──"))
    rows = range(bottom - WINDOW + 1, bottom + 1)
    out = []
    for y in rows:
        row, cur, s = screen.buffer[y], None, ""
        for x in range(COLS):
            ch = row[x]; code = sgr(ch)
            if code != cur: s += code; cur = code
            s += ch.data
        if "Update installed" in "".join(c.data for c in row.values()):
            s = ""  # unrelated status line
        out.append(s.rstrip() + "\033[0m")
    return out

frames = []  # [hold_seconds, lines]
def snap(hold): frames.append([hold, window()])

pump(6); os.write(fd, b"\x1b[B"); pump(0.5); os.write(fd, b"\r"); pump(8)  # trust the empty demo folder
snap(1.0)
def type_(text, hold_last):
    for i, c in enumerate(text):
        os.write(fd, c.encode()); pump(0.25)
        snap(hold_last if i == len(text) - 1 else 0.09)
type_("/odoo", 1.6)
for _ in range(4):  # stops on /odoo-guidelines; the next item is not from the kit
    os.write(fd, b"\x1b[B"); pump(0.4); snap(1.0)
for _ in range(4):
    os.write(fd, b"\x7f"); pump(0.15); snap(0.05)
type_("niche", 3.0)
os.write(fd, b"\x1b"); pump(0.3); os.write(fd, b"\x1b"); pump(0.3)
os.kill(pid, signal.SIGTERM)

t = 0.0
with open(OUT, "w") as f:
    f.write(json.dumps({"version": 2, "width": COLS, "height": WINDOW + 2}) + "\n")
    for hold, lines in frames:
        f.write(json.dumps([round(t, 3), "o", "\033[H\033[2J" + CAPTION + "\r\n\r\n" + "\r\n".join(lines)], ensure_ascii=False) + "\n")
        t += hold
    f.write(json.dumps([round(t, 3), "o", ""]) + "\n")
print(len(frames), "frames,", round(t, 1), "s")
