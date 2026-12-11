# Customize a project after generation

The generated project ships with placeholders and defaults. Fill them in without breaking future `copier update` runs.

## What to customize first

1. **Nix** — replace the `pkgs.hello` default package in `flake.nix` with your build and add packages to the devshell. Keep the `formatter` output; the `nixfmt` hook and CI use it.
2. **Python** — set the description in `python/pyproject.toml`, add dependencies, and replace `python/src/main.py` and `python/tests/test_main.py` with your code. Adjust the coverage `fail_under` threshold if 80% does not fit.
3. **TypeScript** — replace `ts/src/index.ts` and its test, and add dependencies in `ts/package.json`.
4. **Docs** — write the project pages under `docs/` (start with `docs/explanation/architecture.md`, which is a template) and the README.
5. **Appearance** — custom CSS and JS go in `docs/stylesheets/extra.css` and `docs/stylesheets/extra.js`; see the customize-appearance how-to in the project docs.

## Expect conflicts on update

Copier reconciles your edits with template changes using conflict markers in the files you touched. To keep updates painless:

- Keep generated files close to their template shape; move project-specific logic into your own files instead of heavily rewriting generated ones.
- Prefer configuration (pyproject settings, package.json scripts, Renovate JSON) over diverging directory structures.
- After each `copier update`, resolve conflicts, then run `uvx prek run -a` and the component test commands before committing.

## Regenerating docs fragments

The docs embed generated fragments from the gitignored `.generated/` directory (coverage table, API pages). Generate them before serving or building the docs locally — the exact commands are in the project's `docs/how-to/development.md` and run automatically in the Docs workflow.
