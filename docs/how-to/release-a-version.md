# Release a new template version

`copier update` applies the diff between the version recorded in a project's `.copier-answers.yml` and a template Git tag, so releasing a version means tagging a commit.

## 1. Merge the changes

All template changes reach `main` through pull requests; Template CI must be green (see [contribute.md](contribute.md)).

## 2. Tag the release

Tags follow semantic versioning, without a leading `v`:

```bash
git tag 1.2.3
git push origin 1.2.3
```

Choose the version from the change size: breaking changes to generated projects (file moves, removed components, renamed questions) bump the major, template additions bump the minor, fixes bump the patch.

## 3. Verify the tag

```bash
uvx copier update --help
```

is not enough on its own — from a project generated at an older tag, run `uvx copier update --trust` and confirm it picks up the new version (`Copier will use the tag ...`).

Until the first tag exists, projects record the commit hash as `_commit` and `copier update` cannot select a version range; tagging unblocks updates for existing projects.

## Tips

- Do not retag a version that projects already updated to; append a new tag instead.
- After a release, generated projects update on their own schedule — see [update-a-project.md](update-a-project.md).
