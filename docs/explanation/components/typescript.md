# TypeScript Component

The TypeScript component generates an npm-based project entirely under `ts/`, mirroring the Python component's structure so the two can coexist without competing at the repository root.

## Layout

- `ts/package.json` — private ESM package named after the project (lowercased, hyphenated), with scripts: `typecheck`, `test`, `lint`, `format`, `format:check`.
- `ts/src/index.ts`, `ts/tests/index.test.ts` — placeholders to replace.
- `ts/tsconfig.json`, `ts/vitest.config.ts`, `ts/biome.json` — tool configuration, copied verbatim.

## Tool choices

- **Vitest** for tests with v8 coverage (`npm test` runs `vitest run --coverage`).
- **Biome** for both linting and formatting — one tool replaces ESLint + Prettier, matching the template's preference for minimal toolchain surface.
- **tsc** for type checking, separate from Biome's lint.

## Hooks and CI

Prek hooks `tsc`, `vitest`, `biome-lint`, and `biome-format` are tagged `groups: [typescript]` and run as four separate jobs in the generated `prek.yml` (Node 22). The Checks & Coverage workflow installs npm dependencies and covers the TypeScript side when Python is also selected; Template CI runs `npm install` and the full hook set in the all-components matrix.

## Renovate integration

The `npm` manager is enabled in `.github/renovate.json` for all projects with the manager configured; TypeScript dependencies therefore arrive as grouped update PRs like everything else.

## Design notes

- The component does not pin Node in the repo — CI installs Node 22 and the Nix devshell (when present) provides `nodejs`, so local and CI environments stay aligned through the components rather than a lockfile for the runtime itself.

## Related

- [Python component](python.md) — the equivalent structure and rationale.
- [Nix component](nix.md) — where the Node.js runtime comes from in devshells.
