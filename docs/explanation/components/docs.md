# Docs Component

The Docs component is the only one always included: every generated project gets a documentation site built with [Zensical](https://zensical.org/) and organized by [Diataxis](https://diataxis.fr/) — `tutorials/`, `how-to/`, `reference/`, `explanation/`, each with an `index.md`. Custom CSS and JS are generated empty under `docs/stylesheets/`.

## Generated content and `.generated/`

Coverage tables and API pages are generated at build time into the gitignored `.generated/` directory and embedded with the Snippets extension (`--8<--`): Python coverage from the coverage report, Python API from docstrings (mkdocstrings), Nix API from RFC 145 doc comments (nixdoc). Keeping fragments out of Git avoids committing build artifacts and keeps the docs truthful about the current code. The Docs workflow generates them before building; the local commands are in the project's development how-to.

## Build and publishing

Zensical is configured in `zensical.toml` with nav mirroring the quadrants. With Python selected, the docs tooling is pinned as Python dependency groups so Renovate keeps it updated; without Python, the docs build with `uvx zensical` and no Python environment at all. The Docs workflow deploys to GitHub Pages from `main` after a one-time Pages setup.

A new language needs exactly three additions — one generator step in `docs.yml`, one API page, matching nav and `exclude_docs` entries — a symmetry the template maintains deliberately.

## Related

- [Continuous integration](../continuous-integration.md)
