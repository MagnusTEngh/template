# Docs Component

The Docs component is the only one always included: every generated project gets a documentation site built with [Zensical](https://zensical.org/) and organized by [Diataxis](https://diataxis.fr/) — `tutorials/`, `how-to/`, `reference/`, `explanation/`, ordered by `.nav.yml` files. Custom CSS and JS are generated empty under `docs/assets/`.

## Generated content and `.generated/`

Coverage tables and API pages are generated at build time into the gitignored `.generated/` directory and embedded with the Snippets extension (`--8<--`): Python coverage from the coverage report, Python API from docstrings (mkdocstrings), Nix API from RFC 145 doc comments (nixdoc). Keeping fragments out of Git avoids committing build artifacts and keeps the docs truthful about the current code. The Docs workflow generates them before building; the local commands are in the project's development how-to.

## Docs index for LLMs

`docs/llms.txt` lists every page with what it contains and when to read it, so an agent can pick the right page without opening them all; `AGENTS.md` points to it. The `llms-txt` prek hook builds it from each page's `what` and `when` frontmatter and fails when a page lacks them. Unlike the fragments in `.generated/`, the index is committed, because agents read it from a fresh checkout. A Copier task writes the first version, so it only lists pages of the selected components.

## Build and publishing

Zensical is configured in `zensical.toml` with nav mirroring the quadrants. With Python selected, the docs tooling is pinned as Python dependency groups so Renovate keeps it updated; without Python, the docs build with `uvx zensical` and no Python environment at all. The Docs workflow deploys to GitHub Pages from `main` after a one-time Pages setup.

Publishing is optional, because a Pages site can be public even when the repository is private. With `publish_docs` set to `false`, the workflow only builds the docs, so broken docs are still caught. To turn publishing off in an existing project:

```bash
uvx copier update --trust --data publish_docs=false
```

The answer is stored, so later updates keep it. This stops new deployments but does not take down a site that is already published; [unpublish it on GitHub](https://docs.github.com/en/pages/getting-started-with-github-pages/unpublishing-a-github-pages-site) as well.

A new language needs exactly three additions — one generator step in `docs.yml`, one API page, matching nav and `exclude_docs` entries — a symmetry the template maintains deliberately.

## Related

- [Continuous integration](../continuous-integration.md)
