# Owl reference for coding agents: source

`owl.llm.md` is an unedited copy of the `owl.llm.md` asset of the Owl release
[v3.0.0-beta.2](https://github.com/odoo/owl/releases/tag/v3.0.0-beta.2)
(source in the Owl repo: `packages/owl/owl.llm.md`). The Owl version it
describes is on its line 3. Do not edit it; replace it with a newer release.

The first release that ships it is v3.0.0-beta.2. Odoo saas-20.1 bundles Owl
3.0.0-beta.1, which has no such file; the differences that matter are
stricter checks in beta.2 (`t-esc` and unknown directives throw,
`onWillUpdateProps` deprecated), so following the reference is safe on
beta.1. The checkout's `addons/web/static/lib/owl/owl.d.ts` decides exact
signatures.

## Refresh

When Odoo bundles a newer Owl, compare its version with line 3 of the
reference:

```bash
grep -m1 -o 'version = "[^"]*"' community/addons/web/static/lib/owl/owl.js
sed -n 3p pos-agent-kit/docs/owl/owl.llm.md
```

If the bundled version is newer, download that release's asset (keep this
file's tag link in sync):

```bash
curl -fsSL -o pos-agent-kit/docs/owl/owl.llm.md \
  https://github.com/odoo/owl/releases/download/v<version>/owl.llm.md
```
