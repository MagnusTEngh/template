#!/usr/bin/env bash
set -euo pipefail

echo "Running biome lint..."
npm --prefix ts run lint
