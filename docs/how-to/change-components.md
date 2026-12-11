# Add or remove components in a generated project

Change which components a generated project includes. Component choices are stored in `.copier-answers.yml` and re-applied by Copier.

## 1. Rerun the update with a new component list

From the project root, pass the full list you want — components you omit are not added back:

```bash
uvx copier update --trust --data components='["git", "python", "renovate"]'
```

Copier re-renders the project with the new answers. Adding a component generates its files (for example `flake.nix` for `nix`, `.prek/hooks/*` for its hooks, and matching workflow jobs).

## 2. Remove leftovers when removing a component

Copier does not delete files that a removed component previously generated. Remove them by hand, for example for `typescript`:

```bash
git rm -r ts/
```

and for `nix`, `flake.nix` plus the nix hook entries the update leaves in `.pre-commit-config.yaml` if any. Renovate's `.github/renovate.json` regenerates automatically on the next update.

## 3. Verify

Run the hooks and checks for the components still selected:

```bash
uvx prek run -a
```

CI mirrors the same hooks per component, so a green pipeline is the reference.

## 4. Commit

```bash
git add -A
git commit -m "Update template components"
```

## Reference

- What each component provides: [../reference/components.md](../reference/components.md)
- Why components are toggled with exclusions rather than deleted: [../explanation/copier.md](../explanation/copier.md)
