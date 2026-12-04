#!/usr/bin/env bash
set -euo pipefail

echo "Running biome format..."
npm --prefix ts run format
