# TypeScript Component

The TypeScript component generates an npm-based project entirely under `ts/`, mirroring the Python component so the two coexist without competing at the repository root: `src/`, `tests/`, and configs (`tsconfig.json`, `vitest.config.ts`, `biome.json`) copied verbatim.

## Tool choices

- **Vitest** with v8 coverage for tests (`npm test`).
- **Biome** for both linting and formatting — one tool replaces ESLint + Prettier, matching the template's preference for minimal toolchain surface.
- **tsc** for type checking, separate from Biome's lint.

## Hooks and CI

The component's hooks (`tsc`, `vitest`, `biome-lint`, `biome-format`) run as separate CI jobs (Node 22) that mirror the local prek hooks one-to-one; the mapping is in the [components reference](../../reference/components.md). Template CI exercises the TypeScript side in the all-components matrix, and the `npm` manager in Renovate brings dependency updates as grouped PRs.

## Related

- [Python component](python.md)
- [Nix component](nix.md) — where the Node.js runtime comes from in devshells.
