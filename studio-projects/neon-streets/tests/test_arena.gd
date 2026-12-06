extends SceneTree
const Arena = preload("res://scenes/arena.tscn")
var failures := 0

func _initialize() -> void:
	call_deferred("_run")

func _check(condition: bool, description: String) -> void:
	if not condition:
		failures += 1
		push_error("FAIL: " + description)
	else:
		print("PASS: " + description)

func _run() -> void:
	var arena := Arena.instantiate()
	root.add_child(arena)
	await process_frame
	var player := arena.get("player") as CharacterBody2D
	var camera := arena.get("stage_camera") as Camera2D
	if player == null or camera == null:
		push_error("Arena missing player/camera")
		quit(1)
		return
	_check(player.motion_mode == CharacterBody2D.MOTION_MODE_FLOATING, "floating motion mode")
	var start := player.position
	Input.action_press("move_right")
	for tick in range(18):
		await physics_frame
	Input.action_release("move_right")
	await physics_frame
	_check(player.position.x > start.x + 20.0, "right movement")
	_check(is_equal_approx(player.position.y, start.y), "depth unchanged during horizontal movement")
	player.position = Vector2(2359, 504)
	Input.action_press("move_right")
	Input.action_press("move_down")
	for tick in range(12):
		await physics_frame
	Input.action_release("move_right")
	Input.action_release("move_down")
	await process_frame
	await process_frame
	_check(player.position.x <= 2360.01 and player.position.y <= 505.01, "walkable bounds")
	_check(is_equal_approx(camera.position.x, 1920.0), "right camera target limit")
	player.position = Vector2(40, 350)
	await process_frame
	await process_frame
	_check(is_equal_approx(camera.position.x, 480.0), "left camera target limit")
	arena.queue_free()
	await process_frame
	print("M1 arena: 6 conditions; failures: ", failures)
	quit(1 if failures > 0 else 0)
