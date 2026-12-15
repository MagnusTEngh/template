# Agents Component

The Agents component scaffolds a repository for AI coding agents alongside humans: it generates `AGENTS.md`, the instruction file agents read first, which points them at the project's docs conventions and states the working rules. The generated development how-to also documents installing agent skills (via [skills.sh](https://skills.sh) with `npx`, or manually from GitHub with `gh`) and optional task tracking with [bd (beads)](https://github.com/beads/beads).

## Why it is a component

Not every project wants agent scaffolding committed, and the file is opinionated — it encodes a preferred contribution workflow. Skills are never bundled: they are installed on demand per project, keeping the template free of vendored third-party content (`markdownlint` excludes `.agents/` for the same reason). The generation tasks also symlink `.claude` to `.agents/` so Claude Code reads the same agent files through one canonical, tool-neutral directory.

## Related

- [Docs component](docs.md) — the conventions AGENTS.md points to.
