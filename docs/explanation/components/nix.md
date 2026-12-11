# Nix Component

The Nix component gives generated projects a reproducible environment layer: a flake with a development shell, a formatter, and a buildable default package.

## What it generates

`flake.nix` (from `flake.nix.jinja`) with:

- **devShells** — `nix develop` provides the tools for the other components (uv always; Node.js additionally when TypeScript is selected), so the Nix shell is the common denominator across components rather than Nix-specific.
- **packages** — a default package placeholder (`pkgs.hello`) that projects replace with their real build; Template CI asserts `nix flake check` and `nix build` work, so the placeholder keeps CI meaningful before customization.
- **formatter** — `nixfmt-tree`, which is what the `nixfmt` prek hook and `nix fmt` use, keeping formatting pinned to one tool.

The devshell deliberately does not manage Python dependencies: the Python component owns those through uv. Nix provides the interpreter-agnostic tooling; uv locks and syncs the project environment. This split avoids the two managers fighting over the same environment.

## Hooks and CI

The component's hooks (`nixfmt`, `statix`, `deadnix`) are tagged `groups: [nix]`, so they run as one unit per component ([components reference](../../reference/components.md), [prek hooks](../prek.md)). Template CI additionally runs `nix flake check`, `nix build`, and `nixdoc` for the Nix API docs fragment; see [continuous integration](../continuous-integration.md).

## Renovate integration

Selecting Nix enables the `flake` manager in `.github/renovate.json`, so nixpkgs inputs get grouped update PRs under "nix dependencies" alongside the other managers.

## Related

- [Renovate component](renovate.md)
- [Prek hooks](../prek.md)
