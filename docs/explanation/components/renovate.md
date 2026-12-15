# Renovate Component

The Renovate component configures automated dependency updates for generated projects through `.github/renovate.json`, rendered from [`template/.github/renovate.json.jinja`](../../../template/.github/renovate.json.jinja). The config is per-project rather than in shared org settings, so it travels with the project and is versioned by `copier update`. Managers follow the selected components (`github-actions` always; ecosystem managers with their components; `flake` with Nix), and updates are grouped into a single PR so dependency maintenance stays reviewable.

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

## Related

- [How-to: change the Renovate level](../../how-to/change-renovate-level.md)
- [Nix component](nix.md) — where the `flake` manager comes from.
