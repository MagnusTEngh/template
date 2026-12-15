# Change the Renovate update level

Switch how aggressively Renovate updates dependencies in a generated project. The level is one of `minimal`, `patch`, `minor`, or `yolo` (see [../explanation/components/renovate.md](../explanation/components/renovate.md) for what each level does).

## 1. Rerun the update with the new level

From the project root:

```bash
uvx copier update --trust --data renovate_level=patch
```

Copier re-renders `.github/renovate.json` with the new automerge settings.

## 2. Verify

```bash
git diff .github/renovate.json
```

What each level changes is described in [../explanation/components/renovate.md](../explanation/components/renovate.md).

## 3. Commit

```bash
git add -A
git commit -m "Change Renovate level"
```
