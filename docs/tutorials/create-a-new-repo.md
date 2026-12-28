# Create a new repo from the template

In this tutorial you generate a new project from the template, verify it, and push it to a new GitHub repository. The template is a [Copier](https://copier.readthedocs.io/) template, so generation goes through `copier copy`.

## Prerequisites

- [uv](https://docs.astral.sh/uv/) installed (`copier` runs via `uvx`)
- `git` installed and configured with your name and email
- Optionally `gh` (GitHub CLI) for creating the remote repository

## 1. Generate the project

From your projects directory, run:

```bash
uvx copier copy --trust gh:MagnusTEngh/template my-project
```

- `--trust` is required because the template runs a post-generation task (`git init`); Copier asks for confirmation before running untrusted tasks.
- Answer the prompts:
  - **What is your project name?** — used for the README title, Python project name, and flake description.
  - **Which components should be included?** — a multiselect with everything enabled by default; deselect what you do not need.
  - **Renovate update level?** — `minimal` (no automerge) by default; see [how-to/change-renovate-level.md](../how-to/change-renovate-level.md).

## 2. Verify the result

```bash
cd my-project
ls -a
```

Expected, with all components:

- `.copier-answers.yml` — records the template source and your answers; required for later updates.
- `.pre-commit-config.yaml` and `.prek/` — hooks per selected component.
- `.gitattributes`, `.gitmessage` — Git component.
- `AGENTS.md` — Agents component.
- `docs/`, `zensical.toml` — Docs component (always included).
- `flake.nix` — Nix component.
- `python/` — Python component.
- `ts/` — TypeScript component.
- `.github/workflows/` and `.github/renovate.json` — CI and Renovate.

The git component also initialized a repository for you.

## 3. Install dependencies and run the hooks

With Python:

```bash
cd python
uv sync --all-groups
cd ..
uv run --project python prek run -a
```

With only Nix/TypeScript, install per component instead (see `docs/how-to/development.md` inside the generated project).

## 4. Make the first commit

```bash
git add -A
git commit -m "Initial commit"
```

## 5. Create the GitHub repository and push

With `gh`:

```bash
gh repo create my-project --source . --public --push
```

Or create an empty repository on github.com and push manually:

```bash
git remote add origin git@github.com:<owner>/my-project.git
git push -u origin main
```

## 6. Enable the docs site (one-time)

Skip this step if you answered no to publishing the docs.

Settings → Pages → Source: **GitHub Actions**, or:

```bash
gh api -X POST repos/<owner>/my-project/pages -f build_type=workflow
```

The Docs workflow then publishes the site to `https://<owner>.github.io/my-project/`.

## Next steps

- Fill in the placeholders: the default package in `flake.nix`, the description in `python/pyproject.toml`, and the project skeleton (see [how-to/customize-after-generation.md](../how-to/customize-after-generation.md)).
- Keep the project current with template improvements: [how-to/update-a-project.md](../how-to/update-a-project.md).
