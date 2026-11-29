#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HUB_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TRACK_ROOT="${1:?usage: run_train.sh LAB_ROOT [CONFIG] [TRAIN_ARGS...]}"
shift
TRACK_ROOT="$(cd "$TRACK_ROOT" && pwd)"

source "$HUB_ROOT/scripts/env.sh"
cd "$TRACK_ROOT"
PYTHON_BIN="${PYTHON:-$HUB_ROOT/.venv/bin/python}"
CONFIG="${1:-scripts/train_config.yaml}"
if [[ $# -gt 0 ]]; then
  shift
fi

# Nested hub checkouts use this exact source without fetching or installing.
export PYTHONPATH="$HUB_ROOT${PYTHONPATH:+:$PYTHONPATH}"
exec "$PYTHON_BIN" scripts/train.py --config "$CONFIG" "$@"
