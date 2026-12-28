# Copier Questions

The questions — their types, defaults, and choices — are defined in [`copier.yml`](../../copier.yml), which is the source of truth. In short: `project_name` (free text), `components` (multiselect: `git`, `nix`, `python`, `typescript`, `agents`, `renovate`, all enabled by default), `renovate_level` (`minimal`, `patch`, `minor`, `yolo`, default `minimal`), and `publish_docs` (yes/no, default yes).

## Behavior derived from answers

- `components` drives the `_exclude` list, which removes every file belonging to unselected components — including the docs pages for their API and coverage.
- `renovate_level` switches the automerge settings in `.github/renovate.json` (see [../explanation/components/renovate.md](../explanation/components/renovate.md)).
- `publish_docs` controls whether the generated Docs workflow deploys to GitHub Pages. When it is `false`, the workflow still builds the docs on pull requests and `main`, but has no Pages upload, `deploy` job, or Pages permissions (see [../explanation/components/docs.md](../explanation/components/docs.md#build-and-publishing)).
- `project_name` is rendered into the README title, `python/pyproject.toml` and `ts/package.json` (both lowercased and hyphenated), the flake description, and the devshell name.

## Answers file

Answers are stored in `.copier-answers.yml` in the generated project, together with `_src_path` and `_commit` (the template tag or commit it was generated from). The file is marked "never edit manually"; change answers with `copier update --data ...` instead. See [../explanation/copier.md](../explanation/copier.md).

## Template configuration

- `_subdirectory: template` — the project content lives in `template/`.
- `_templates_suffix: .jinja` — only `.jinja` files are rendered; all other files are copied verbatim.
- `_min_copier_version: "9.0.0"`.
- `_tasks` run after generation (hence `--trust`): `git init` with the `git` component, the `.claude` symlink with `agents`, and always the script that writes `docs/llms.txt`.
