# Update a generated project

Apply improvements from the latest template version to an existing project. See [../explanation/copier.md](../explanation/copier.md) for how the update mechanism works.

## Requirements

- The project is a Git repository with a clean working tree.
- `.copier-answers.yml` is committed at the project root.
- The template has a Git tag for the version you want (see [release-a-version.md](release-a-version.md)).

## 1. Run the update

From the project root:

```bash
uvx copier update --trust
```

Copier re-asks any question whose default changed, then applies the template diff between the recorded version and the latest tag.

## 2. Resolve conflicts

If you modified a file the template also changed, Copier writes it with conflict markers:

```
<<<<<<< Changes to apply
=======
>>>>>>> Current template
```

Edit each file, keep the side you want, and remove the markers. Run `git grep '<<<<<<<'` to find any you missed.

## 3. Verify

Run the checks the template generated, at minimum the prek hooks:

```bash
uvx prek run -a
```

and the build/test commands for each selected component (see `docs/how-to/development.md` in the project).

## 4. Commit

```bash
git add -A
git commit -m "Update template"
```

## Changing answers while updating

Pass new answers on the command line instead of editing `.copier-answers.yml`:

```bash
uvx copier update --trust --data project_name="New Name"
```

See [change-components.md](change-components.md) and [change-renovate-level.md](change-renovate-level.md) for the two most common cases.
