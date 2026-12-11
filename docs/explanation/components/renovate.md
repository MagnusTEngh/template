# Renovate Component

The Renovate component configures automated dependency updates for generated projects through `.github/renovate.json`.

## What it generates

A Renovate config that:

- Enables only the managers the project actually uses: `github-actions` always; `npm`, `pip`, `dockerfile`, `docker-compose` as managers; `flake` when the Nix component is selected.
- Groups updates into a single "all dependencies" PR (plus per-ecosystem groups for Nix and Python), with `rangeStrategy: bump` so lockfiles and ranges move together.
- Schedules PRs outside working hours (`after 10pm every weekday`), rebases when the base branch moves, labels PRs `dependencies`, and enables vulnerability alerts.
- Runs lockfile maintenance nightly (`before 5am every weekday`).

## Update levels

The `renovate_level` question switches the automerge posture in the generated config:

| Level | Behavior |
|---|---|
| `minimal` | No automerge; every update is a PR a human merges. The default. |
| `patch` / `minor` | Automerge on; update PRs merge themselves when checks pass, at a reduced PR priority. |
| `yolo` | Automerge on at full priority. |

The split is intentionally coarse: the levels only decide how much human review dependency updates get, not which ecosystems are scanned — that follows from the selected components.

## Why automerge is safe here

The generated CI runs the same hooks locally and in CI (prek per component, tests, docs build), so an automerged dependency PR has already passed the project's full check set. That is the premise the levels rely on; if a project weakens its CI, it should also lower its automerge level.

## Design notes

- Renovate is configured per-project in the generated repo rather than shared org settings, so the config travels with the project and is versioned by `copier update`.
- `renovate.json` is excluded from Renovate's own scanning (`ignorePaths`) to avoid recursive updates.

## Related

- [How-to: change the Renovate level](../../how-to/change-renovate-level.md)
