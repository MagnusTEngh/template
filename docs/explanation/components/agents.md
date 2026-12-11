# Agents Component

The Agents component scaffolds a repository for AI coding agents alongside humans.

## What it does

- Generates `AGENTS.md`, the conventional instruction file agents read first. The generated version points agents at the project's docs conventions and states the working rules (branches and PRs, no destructive Git actions, ask before impactful decisions).
- The generated `docs/how-to/development.md` includes instructions for installing agent skills from [skills.sh](https://skills.sh) via `npx skills@latest add ...` or manually from GitHub with `gh`, into `.agents/skills/`.
- It also documents optional task tracking with [bd (beads)](https://github.com/beads/beads) for issue triage and project memory.

## Why it is a component

Not every project wants agent scaffolding committed, and the file is opinionated (it encodes a preferred contribution workflow). Toggling it keeps the rest of the template neutral. When it is selected, `AGENTS.md` also bridges the docs system: agents are told where the Diataxis conventions live so that documentation written by agents follows the same rules as documentation written by humans.

## Design notes

- Skills are never bundled; they are installed on demand and updated by re-running the installer. This keeps the template free of vendored third-party content and lets each project choose its own skill set.
- `markdownlint` excludes `.agents/` from linting since skill files are third-party.

## Related

- [Docs component](docs.md) — the conventions AGENTS.md points to.
