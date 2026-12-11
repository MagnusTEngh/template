# TypeScript Component

The TypeScript component generates an npm-based project entirely under `ts/`, mirroring the Python component's structure so the two can coexist without competing at the repository root.

## Layout

- `ts/package.json` — private ESM package named after the project (lowercased, hyphenated), with scripts for typecheck, test, lint, and format (see [the template source](../../../template/ts/package.json.jinja)).
- `ts/src/index.ts`, `ts/tests/index.test.ts` — placeholders to replace.
- `ts/tsconfig.json`, `ts/vitest.config.ts`, `ts/biome.json` — tool configuration, copied verbatim.

## Tool choices

- **Vitest** for tests with v8 coverage (`npm test` runs `vitest run --coverage`).
- **Biome** for both linting and formatting — one tool replaces ESLint + Prettier, matching the template's preference for minimal toolchain surface.
- **tsc** for type checking, separate from Biome's lint.

## Hooks and CI

The component's hooks (`tsc`, `vitest`, `biome-lint`, `biome-format`) run as separate CI jobs (Node 22) that mirror the local prek hooks one-to-one; the mapping is in the [components reference](../../reference/components.md). Template CI exercises the TypeScript side in the all-components matrix.

## Renovate integration

The `npm` manager is enabled in `.github/renovate.json`, so TypeScript dependencies arrive as grouped update PRs like everything else.

## Design notes

- The component does not pin Node in the repo — CI installs Node 22 and the Nix devshell (when present) provides `nodejs`, so local and CI environments stay aligned through the components rather than a lockfile for the runtime itself.

## Related

- [Python component](python.md) — the equivalent structure and rationale.
- [Nix component](nix.md) — where the Node.js runtime comes from in devshells.
