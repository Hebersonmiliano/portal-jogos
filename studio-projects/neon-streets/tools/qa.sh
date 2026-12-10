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
run_check combat --script res://tests/test_combat.gd
run_check combat_lab --script res://tests/test_combat_lab.gd
run_check lab_smoke res://scenes/combat_lab.tscn --quit-after 120
run_check refinement --script res://tests/test_combat_refinement.gd
run_check impact_lab --script res://tests/test_impact_lab.gd
run_check aerial --script res://tests/test_aerial.gd
run_check aerial_lab --script res://tests/test_aerial_lab.gd
run_check grapple --script res://tests/test_grapple.gd
run_check grapple_lab --script res://tests/test_grapple_lab.gd
run_check feedback --script res://tests/test_feedback.gd
run_check feedback_lab --script res://tests/test_feedback_lab.gd
run_check special --script res://tests/test_special.gd
run_check special_lab --script res://tests/test_special_lab.gd
run_check art --script res://tests/test_art.gd
run_check sprites --script res://tests/test_sprites.gd
run_check sprite_refinement --script res://tests/test_sprite_refinement.gd
run_check raster --script res://tests/test_raster.gd
run_check m34_art --script res://tests/test_m34_art.gd
run_check m35_art --script res://tests/test_m35_art.gd
run_check m36_art --script res://tests/test_m36_art.gd
run_check m37_stage --script res://tests/test_m37_stage.gd
run_check m37_motion --script res://tests/test_m37_motion.gd
run_check m37_movement --script res://tests/test_m37_movement.gd
echo "M1/M2/M3 headless QA completed"
