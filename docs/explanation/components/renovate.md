# Renovate Component

The Renovate component configures automated dependency updates for generated projects through `.github/renovate.json`, rendered from [`template/.github/renovate.json.jinja`](../../../template/.github/renovate.json.jinja). The config is per-project rather than in shared org settings, so it travels with the project and is versioned by `copier update`. The `github-actions`, `npm`, `pep621`, `pip_requirements`, `dockerfile`, and `docker-compose` managers are always enabled, and `nix` is added with the Nix component. Updates are grouped so dependency maintenance stays reviewable: one PR for minor and patch updates, and a separate one for major updates. Releases must be 7 days old before Renovate proposes them.

## Update levels

The `renovate_level` question switches the automerge posture:

| Level | Behavior |
|---|---|
| `minimal` | No automerge; every update is a PR a human merges. The default. |
| `patch` | Patch updates get their own PR, which merges itself when checks pass. Minor and major updates wait for a human. |
| `minor` | Minor, patch, pin, and digest updates merge themselves when checks pass. Major updates wait for a human. |
| `yolo` | Everything merges itself when checks pass, including major updates and lock file maintenance. |

Lock file maintenance automerges only at `yolo`. It refreshes everything the version ranges allow, and open-ended ranges such as `pytest>=8.0` allow major updates.

The split is intentionally coarse: the levels only decide how much human review dependency updates get, not which ecosystems are scanned — that follows from the selected components.

## Why automerge is safe here

The generated CI runs the same hooks locally and in CI (prek per component, tests, docs build), so an automerged dependency PR has already passed the project's full check set. That is the premise the levels rely on; if a project weakens its CI, it should also lower its automerge level.

## Related

- [How-to: change the Renovate level](../../how-to/change-renovate-level.md)
- [Nix component](nix.md) — where the `nix` manager comes from.
