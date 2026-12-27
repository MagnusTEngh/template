# Components

Components are toggled by the `components` multiselect question (see [copier-questions.md](copier-questions.md)). The Docs component is always included. Exclusion rules per component live in `_exclude` in `copier.yml`.

| Component | Generates | Prek hooks | Renovate manager |
|---|---|---|---|
| `git` | `.gitattributes`, `.gitmessage`; runs `git init` after generation | — | — |
| `agents` | `AGENTS.md`, `.agents/README.md`, `.claude` symlink to `.agents` | — | — |
| `docs` | `docs/`, `zensical.toml`, `docs.yml` workflow | `markdownlint`, `llms-txt` (always, any component set) | — |
| `nix` | `flake.nix`, `nixfmt.sh`, `statix.sh`, `deadnix.sh` | `nixfmt`, `statix`, `deadnix` | `nix` |
| `python` | `python/` (uv project), `tests.yml` workflow, `ty.sh`, `pytest.sh`, `ruff.sh`, `ruff-format.sh` | `ty`, `pytest`, `ruff`, `ruff-format` | `pep621` |
| `typescript` | `ts/` (npm project), `tsc.sh`, `vitest.sh`, `biome.sh`, `biome-format.sh` | `tsc`, `vitest`, `biome-lint`, `biome-format` | `npm` |
| `renovate` | `.github/renovate.json` | — | — |

## Conditional workflow generation

- `prek.yml` is generated when Nix, Python or TypeScript is selected (it contains the per-hook jobs); markdownlint and `llms-txt` run there regardless.
- `tests.yml` (Checks & Coverage) is generated when Python is selected; it also runs the TypeScript steps when that component is selected.

## Always generated

Every generated project gets `docs/` with the Diataxis quadrants and the `docs/llms.txt` index, `zensical.toml`, `.gitignore`, `.markdownlint.json`, `.pre-commit-config.yaml`, the `docs.yml` workflow, and `.copier-answers.yml`.
