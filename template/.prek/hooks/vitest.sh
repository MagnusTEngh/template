#!/usr/bin/env bash
set -euo pipefail

echo "Running vitest..."
npm --prefix ts run test
