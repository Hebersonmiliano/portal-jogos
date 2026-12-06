extends Node2D
const Player = preload("res://scripts/player.gd")
var stage_camera: Camera2D
var player: CharacterBody2D
var status: Label

func _ready() -> void:
	_register_inputs()
	var actors := Node2D.new()
	actors.y_sort_enabled = true
	add_child(actors)
	player = Player.new()
	player.position = Vector2(140, 430)
	var shape := CollisionShape2D.new()
	var capsule := RectangleShape2D.new()
	capsule.size = Vector2(36, 14)
	shape.shape = capsule
	player.add_child(shape)
	actors.add_child(player)
	stage_camera = Camera2D.new()
	var camera := stage_camera
	camera.limit_left = 0
	camera.limit_right = 2400
	camera.limit_top = 0
	camera.limit_bottom = 540
	camera.position_smoothing_enabled = true
	camera.position_smoothing_speed = 8.0
	add_child(camera)
	camera.position = Vector2(480, 270)
	camera.make_current()
	camera.reset_smoothing()
	var hud := CanvasLayer.new()
	add_child(hud)
	var header := Label.new()
	header.position = Vector2(20, 12)
	header.text = "PORTAL PIXEL STUDIO  /  M1 — ARENA DE MOVIMENTO"
	header.add_theme_font_size_override("font_size", 18)
	hud.add_child(header)
	status = Label.new()
	status.position = Vector2(20, 40)
	status.text = "WASD / setas / controle: mover  |  K / Espaço / A: salto"
	hud.add_child(status)

func _process(_delta: float) -> void:
	if is_instance_valid(player):
		stage_camera.position.x = clampf(player.position.x, 480.0, 1920.0)

func _register_inputs() -> void:
	_bind("move_left", [KEY_A, KEY_LEFT], JOY_BUTTON_DPAD_LEFT, JOY_AXIS_LEFT_X, -1.0)
	_bind("move_right", [KEY_D, KEY_RIGHT], JOY_BUTTON_DPAD_RIGHT, JOY_AXIS_LEFT_X, 1.0)
	_bind("move_up", [KEY_W, KEY_UP], JOY_BUTTON_DPAD_UP, JOY_AXIS_LEFT_Y, -1.0)
	_bind("move_down", [KEY_S, KEY_DOWN], JOY_BUTTON_DPAD_DOWN, JOY_AXIS_LEFT_Y, 1.0)
	_bind("jump", [KEY_K, KEY_SPACE], JOY_BUTTON_A)

func _bind(action: String, keys: Array, button: int, axis: int = -1, direction: float = 0.0) -> void:
	if InputMap.has_action(action):
		return
	InputMap.add_action(action, 0.2)
	for code in keys:
		var key := InputEventKey.new()
		key.physical_keycode = code
		InputMap.action_add_event(action, key)
	var pad := InputEventJoypadButton.new()
	pad.button_index = button
	InputMap.action_add_event(action, pad)
	if axis >= 0:
		var motion := InputEventJoypadMotion.new()
		motion.axis = axis
		motion.axis_value = direction
		InputMap.action_add_event(action, motion)

func _draw() -> void:
	draw_rect(Rect2(0, 0, 2400, 540), Color("#101629"))
	for i in range(20):
		var x := float(i * 120)
		var top := 90.0 + float((i * 47) % 90)
		draw_rect(Rect2(x, top, 114, 330 - top), Color("#252d48"))
		for j in range(3):
			draw_rect(Rect2(x + 14 + j * 30, top + 25, 18, 28), Color("#97633c"))
		draw_rect(Rect2(x + 8, 240, 98, 75), Color("#17283b"))
		draw_rect(Rect2(x + 14, 220, 86, 8), Color("#ca4aab") if i % 2 == 0 else Color("#29b9c7"))
	draw_rect(Rect2(0, 315, 2400, 35), Color("#555367"))
	draw_rect(Rect2(0, 350, 2400, 190), Color("#20283a"))
	for i in range(30):
		draw_rect(Rect2(i * 80, 475, 40, 3), Color("#b7a37a"))
	for i in range(12):
		draw_rect(Rect2(i * 200 + 20, 355, 65, 2), Color("#834f85"))
	draw_line(Vector2(40, 350), Vector2(2360, 350), Color("#29b9c7"), 2)
	draw_line(Vector2(40, 505), Vector2(2360, 505), Color("#29b9c7"), 2)
