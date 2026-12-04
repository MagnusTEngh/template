#!/usr/bin/env bash
set -euo pipefail

echo "Running tsc..."
npm --prefix ts run typecheck
