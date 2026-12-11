# Customize a Project After Generation

The generated project ships with placeholders. Fill them in without breaking future `copier update` runs.

## What to customize first

1. **Nix** — replace the `pkgs.hello` default package in `flake.nix` with your build and add devshell packages; keep the `formatter` output, the `nixfmt` hook and CI use it.
2. **Python** — set the description in `python/pyproject.toml`, add dependencies, and replace `python/src/main.py` and `python/tests/test_main.py` with your code. Adjust the coverage threshold if the default does not fit.
3. **TypeScript** — replace `ts/src/index.ts` and its test, and add dependencies in `ts/package.json`.
4. **Docs** — write the project pages under `docs/` (start with `docs/explanation/architecture.md`, which is a template) and the README. Custom CSS and JS go in `docs/stylesheets/`.

## Expect conflicts on update

Copier reconciles your edits with template changes using conflict markers in the files you touched. To keep updates painless: keep generated files close to their template shape and move project-specific logic into your own files; prefer configuration over diverging directory structures; after each `copier update`, resolve conflicts and run `uvx prek run -a` plus the component test commands before committing.

The docs embed generated fragments from the gitignored `.generated/` directory (coverage, API pages); the Docs workflow generates them, and the project's development how-to has the local commands.
