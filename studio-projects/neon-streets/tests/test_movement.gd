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
	print("M1 movement failures: ", failures)
	quit(1 if failures > 0 else 0)
