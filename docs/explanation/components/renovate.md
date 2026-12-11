# Renovate Component

The Renovate component configures automated dependency updates for generated projects through `.github/renovate.json`, rendered from [`template/.github/renovate.json.jinja`](../../../template/.github/renovate.json.jinja). Grouping, scheduling, and range handling are configured in that file; this page explains the shape of the decisions.

## Managers follow components

The config enables only the managers the project actually uses: `github-actions` always, the ecosystem managers with their components (`npm`, `pip`, `dockerfile`, `docker-compose`), and `flake` when the Nix component is selected. Updates are grouped into a single PR (plus per-ecosystem groups for Nix and Python) so dependency maintenance stays reviewable.

## Update levels

The `renovate_level` question switches the automerge posture:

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

## Related

- [How-to: change the Renovate level](../../how-to/change-renovate-level.md)
- [Nix component](nix.md) — where the `flake` manager comes from.
