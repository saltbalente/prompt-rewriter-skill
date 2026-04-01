#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "== Spanish example =="
python "$ROOT_DIR/scripts/rewrite_prompt.py" --mode rewrite < "$ROOT_DIR/examples/messy-spanish.txt"
echo
echo "== English example =="
python "$ROOT_DIR/scripts/rewrite_prompt.py" --mode structure < "$ROOT_DIR/examples/messy-english.txt"
echo
echo "== JSON example =="
python "$ROOT_DIR/scripts/rewrite_prompt.py" --json --mode rewrite < "$ROOT_DIR/examples/messy-spanish.txt"
