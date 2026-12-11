# Git Component

The Git component is the smallest one: it provides repository hygiene files and initializes the repository.

## What it does

- Generates `.gitattributes`, which declares per-file-type handling (line endings, text/binary marking, Linguist settings). This keeps diffs and checkouts consistent across operating systems.
- Generates `.gitmessage`, a commit message template. With `git config commit.template .gitmessage`, `git commit` opens the template so subjects and bodies follow the project convention.
- Runs a Copier post-generation task that runs `git init` when the target directory is not already a repository.

## Why it exists as a component

Everything else in the template assumes Git exists (prek hooks, workflows, `.copier-answers.yml` tracking), but some consumers generate into directories that are already repositories, so the configuration files are optional while the behavior adapts. The `git init` task is guarded to do nothing when `.git` already exists — which is also why `copier copy` needs `--trust`: tasks are shell commands Copier asks you to approve.

## Design notes

- The files are copied verbatim (no `.jinja` suffix): they contain nothing project-specific.
- Prek hook scripts (`.prek/hooks/`) are always generated but only wired into the pre-commit config when their component is selected; `.gitattributes`/`.gitmessage` are the only files excluded outright when Git is deselected.

## Related

- [Prek hooks](../prek.md)
