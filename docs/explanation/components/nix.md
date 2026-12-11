# Nix Component

The Nix component gives generated projects a reproducible environment layer: a flake with a development shell, a formatter, and a buildable default package.

## What it generates

`flake.nix` (from `flake.nix.jinja`) with:

- **devShells** — `nix develop` provides the tools for the other components (uv always; Node.js additionally when TypeScript is selected), so the Nix shell is the common denominator across components rather than Nix-specific.
- **packages** — a default package placeholder (`pkgs.hello`) that projects replace with their real build; Template CI asserts `nix flake check` and `nix build` work, so the placeholder keeps CI meaningful before customization.
- **formatter** — `nixfmt-tree`, which is what the `nixfmt` prek hook and `nix fmt` use, keeping formatting pinned to one tool.

The devshell deliberately does not manage Python dependencies: the Python component owns those through uv. Nix provides the interpreter-agnostic tooling; uv locks and syncs the project environment. This split avoids the two managers fighting over the same environment.

## Hooks and CI

- Prek hooks: `nixfmt` (format), `statix` (lint), `deadnix` (dead code) — each a thin script calling the tool, runnable per component via `prek run -a --group nix`.
- `prek.yml` runs the three hooks as separate CI jobs, each installing Nix first.
- Template CI goes further: `nix flake check`, `nix flake show`, and `nix build` of the generated flake, plus `nixdoc` for the Nix API docs fragment.

## Renovate integration

Selecting Nix enables the `flake` manager in `.github/renovate.json`, so nixpkgs inputs get grouped update PRs under "nix dependencies" alongside the other managers.

## Related

- [Renovate component](renovate.md)
- [Prek hooks](../prek.md)
