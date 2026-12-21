#!/usr/bin/env bash
# Generate or validate this checkout; never install, commit, bundle, or push.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT/hanji-palette"
case "${1:-}" in
  validate)
    uv run python -m hanji_palette.cli validate
    ;;
  generate)
    uv run python -m hanji_palette.cli validate
    uv run python -m hanji_palette.cli generate -o "$ROOT"
    ;;
  test)
    uv run pytest -q
    ;;
  *)
    printf 'Usage: bash manage.sh [validate|generate|test]\n' >&2
    exit 1
    ;;
esac
