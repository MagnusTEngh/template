# Copier Questions

All questions are defined in `copier.yml` at the repository root.

| Question | Variable | Type | Default | Values |
|---|---|---|---|---|
| What is your project name? | `project_name` | str | — | free text |
| Which components should be included? | `components` | multiselect | all of them | `git`, `nix`, `python`, `typescript`, `agents`, `renovate` |
| Renovate update level | `renovate_level` | choice | `minimal` | `minimal`, `patch`, `minor`, `yolo` |

## Behavior derived from answers

- `components` drives the `_exclude` list, which removes every file belonging to unselected components — including the docs pages for their API and coverage.
- `renovate_level` switches the automerge settings in `.github/renovate.json`.
- `project_name` is rendered into the README title, `python/pyproject.toml`, `ts/package.json` (lowercased, hyphenated), the flake description, and the devshell name.

## Answers file

Answers are stored in `.copier-answers.yml` in the generated project, together with `_src_path` and `_commit` (the template tag or commit it was generated from). The file is marked "never edit manually"; change answers with `copier update --data ...` instead. See [../explanation/copier.md](../explanation/copier.md).

## Template configuration

- `_subdirectory: template` — the project content lives in `template/`.
- `_templates_suffix: .jinja` — only `.jinja` files are rendered; all other files are copied verbatim.
- `_min_copier_version: "9.0.0"`.
- One `_task` runs `git init` after generation when the `git` component is selected (hence `--trust`).
