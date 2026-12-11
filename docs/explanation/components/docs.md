# Docs Component

The Docs component is the only one that is always included: every generated project gets a documentation site built with [Zensical](https://zensical.org/) and organized by [Diataxis](https://diataxis.fr/).

## Structure

The four Diataxis quadrants map to folders, each with an `index.md`:

- `docs/tutorials/` — whole tasks taught start to finish.
- `docs/how-to/` — steps for one task (development, customizing appearance).
- `docs/reference/` — lookup facts: glossary, documentation rules, API pages, coverage.
- `docs/explanation/` — architecture overview and ADRs under `decisions/`.

Generated projects also receive `docs/stylesheets/extra.css` and `extra.js`, generated empty; the site only changes once a project fills them in.

## Generated content and the `.generated/` mechanism

Two kinds of pages are generated at build time rather than written by hand:

- **Coverage** — the Python coverage report is rendered as a Markdown fragment into the gitignored `.generated/` directory and embedded by `docs/reference/coverage.md` with the Snippets extension (`--8<--`).
- **API pages** — Python modules are extracted from docstrings by `python/scripts/gen_api_python.py` (mkdocstrings), Nix options from RFC 145 doc comments by `nixdoc`.

Keeping fragments out of Git avoids committing build artifacts and keeps the docs truthful about the current code. The Docs workflow generates the fragments before building; locally, the commands are in the project's `docs/how-to/development.md`.

## Build and publishing

- Zensical is configured in `zensical.toml` with nav mirroring the quadrants.
- With Python selected, Zensical and mkdocstrings are pinned as Python dependency groups so Renovate keeps them updated; without Python, the docs build with `uvx zensical` and no Python environment at all.
- The Docs workflow builds on every push and PR, and deploys to GitHub Pages from `main` after a one-time Pages setup.

## Extending to a new language

A new language needs exactly three things: one fragment-generation step in `docs.yml`, one API page, and matching nav plus `exclude_docs` entries — plus the usual component wiring. This symmetry is deliberate; see the root README's Docs section.

## Related

- [Continuous integration](../continuous-integration.md) — how the Docs workflow fits the CI picture.
