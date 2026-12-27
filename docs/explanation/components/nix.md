# Nix Component

The Nix component gives generated projects a reproducible environment layer: a flake with a development shell, a formatter, and a buildable default package.

## Design decisions

- The devshell provides the tools the other components need (uv and prek always, Node.js additionally with TypeScript), making `nix develop` the common denominator across components. It deliberately does not manage Python dependencies: the Python component owns those through uv, so Nix provides interpreter-agnostic tooling while uv locks the project environment — the two managers never compete.
- The default package is a `pkgs.hello` placeholder that projects replace; keeping it buildable is what makes `nix flake check` and `nix build` meaningful in Template CI before customization.
- The `formatter` output pins nixfmt as the one formatting tool, used by the `nixfmt` hook and `nix fmt` alike.

Selecting Nix also enables the `nix` manager in Renovate (see [renovate](renovate.md)), but `flake.lock` is not refreshed automatically: Nix cannot enforce the 7-day release wait. Run `nix flake update` to refresh it.

## Related

- [Prek hooks](../prek.md)
