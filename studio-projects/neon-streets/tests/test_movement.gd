extends SceneTree
const Motion = preload("res://scripts/movement.gd")

func _initialize() -> void:
	var failures := 0
	if Motion.planar_velocity(Vector2.RIGHT) != Vector2(150, 0):
		failures += 1
	if Motion.planar_velocity(Vector2.ZERO) != Vector2.ZERO:
		failures += 1
	var diagonal := Motion.planar_velocity(Vector2(1, 1)) / Motion.SPEED
	if not is_equal_approx(diagonal.length(), 1.0):
		failures += 1
	if Motion.constrain(Vector2(-10, 900)) != Vector2(40, 505):
		failures += 1
	if Motion.constrain(Vector2(2500, 0)) != Vector2(2360, 350):
		failures += 1
	var jump := Vector2(0, Motion.JUMP_SPEED)
	var peak := 0.0
	for tick in range(120):
		jump = Motion.step_jump(jump, 1.0 / 60.0)
		peak = maxf(peak, jump.x)
	if peak < 45.0 or peak > 65.0:
		failures += 1
	if jump != Vector2.ZERO:
		failures += 1
	if Motion.step_jump(Vector2.ZERO, 1.0 / 60.0) != Vector2.ZERO:
		failures += 1
	print("M1 movement: 8 conditions; failures: ", failures)
	quit(1 if failures > 0 else 0)
