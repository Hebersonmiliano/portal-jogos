#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
GODOT_BIN="${GODOT_BIN:-godot}"
LOG_DIR="$(mktemp -d)"
trap 'rm -rf "$LOG_DIR"' EXIT
run_check() {
  local name="$1"; shift
  "$GODOT_BIN" --headless --path . "$@" 2>&1 | tee "$LOG_DIR/$name.log"
  if grep -Eq '(^|[[:space:]])(SCRIPT ERROR:|ERROR:|Parse Error:)' "$LOG_DIR/$name.log"; then
    echo "QA failed: $name" >&2
    return 1
  fi
}
run_check import --editor --import --quit
run_check movement --script res://tests/test_movement.gd
run_check arena --script res://tests/test_arena.gd
run_check smoke --quit-after 120
echo "M1 headless QA completed"
