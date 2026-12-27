# Agents Component

The Agents component scaffolds a repository for AI coding agents alongside humans: it generates `AGENTS.md`, the instruction file agents read first, which points them at the project's docs conventions and states the working rules. The generated development how-to also explains how to add skills and plugins, without recommending specific ones.

## Why it is a component

Not every project wants agent scaffolding committed, and the file is opinionated — it encodes a preferred contribution workflow. Skills are never bundled: they are installed on demand per project, keeping the template free of vendored third-party content (`markdownlint` excludes `.agents/` for the same reason). Skills are kept in `.agents/`, a tool-neutral directory, and a generation task symlinks `.claude` to it for compatibility with Claude Code. `.agents/README.md` explains this and shows up under both paths.

## Related

- [Docs component](docs.md) — the conventions AGENTS.md points to.
