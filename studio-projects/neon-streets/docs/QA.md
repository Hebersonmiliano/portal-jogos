# M1 — Quality gate
Date: 2026-12-06. Runtime target: Godot 4.4.1 stable (validation target, not yet a certified version).
- Automated unit checks: eight conditions covering movement, normalization, bounds, jump and grounded state.
- Scene integration: six conditions covering floating motion, horizontal movement, independent depth, boundary and camera targets.
- Smoke: import and start main scene headlessly.
- Manual: keyboard and physical gamepad, diagonal movement, jump/landing, sprite sorting, camera smoothness, different aspect ratios, 30-minute soak and profiling.
- No Godot binary in current environment; outbound DNS lookup failed when attempting download. No runtime tests passed or failed yet. Review of source is not runtime evidence.
- CI workflow or local execution must complete, and manual tests must be recorded before M1 approval. M2 remains gated.
- Run with Git Bash/Linux: GODOT_BIN=/path/to/godot bash tools/qa.sh. On Windows use commands in README.
