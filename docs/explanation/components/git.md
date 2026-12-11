# Git Component

The Git component provides repository hygiene files and initializes the repository.

## What it does

Generates `.gitattributes` (consistent line endings and diffs across operating systems) and `.gitmessage` (a commit message template, used via `git config commit.template .gitmessage`), then runs `git init` when the target is not already a repository.

## Why it is a component

Everything else in the template assumes Git exists, but generation may target an already-initialized repository, so the configuration files are optional while the behavior adapts — the `git init` task does nothing when `.git` exists. That task is also why `copier copy` needs `--trust`: Copier asks you to approve shell tasks.

The files are copied verbatim (no `.jinja` suffix); they contain nothing project-specific.

## Related

- [Prek hooks](../prek.md)
