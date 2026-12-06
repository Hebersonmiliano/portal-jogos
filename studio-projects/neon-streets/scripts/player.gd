extends CharacterBody2D
const Motion = preload("res://scripts/movement.gd")
var height := 0.0
var vertical_speed := 0.0
var facing := 1.0
var stride := 0.0

func _physics_process(delta: float) -> void:
	var direction := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	velocity = Motion.planar_velocity(direction)
	move_and_slide()
	position = Motion.constrain(position)
	if absf(direction.x) > 0.01:
		facing = signf(direction.x)
	if Input.is_action_just_pressed("jump") and height <= 0.0:
		vertical_speed = Motion.JUMP_SPEED
	if height > 0.0 or vertical_speed > 0.0:
		height = maxf(0.0, height + vertical_speed * delta)
		vertical_speed -= Motion.GRAVITY * delta
		if height <= 0.0 and vertical_speed < 0.0:
			vertical_speed = 0.0
	stride += delta * 12.0 if direction.length_squared() > 0.01 else 0.0
	queue_redraw()

func _draw() -> void:
	draw_set_transform(Vector2.ZERO, 0.0, Vector2(1.0, 0.3))
	draw_circle(Vector2.ZERO, 23.0, Color(0, 0, 0, 0.45))
	draw_set_transform(Vector2(0, -height), 0.0, Vector2(facing, 1))
	var swing := sin(stride) * 5.0 if velocity.length_squared() > 1.0 else 0.0
	draw_rect(Rect2(-16, -43, 13, 39 + swing), Color("#334b76"))
	draw_rect(Rect2(3, -43, 13, 39 - swing), Color("#263856"))
	draw_rect(Rect2(-20, -7 + swing, 17, 7), Color("#d7e1e9"))
	draw_rect(Rect2(3, -7 - swing, 19, 7), Color("#d7e1e9"))
	draw_rect(Rect2(-23, -89, 46, 49), Color("#1c6878"))
	draw_rect(Rect2(-13, -84, 26, 40), Color("#4ed1c5"))
	draw_rect(Rect2(-29, -80, 11, 33), Color("#b67c57"))
	draw_rect(Rect2(18, -80, 11, 33), Color("#d9a37c"))
	draw_rect(Rect2(-14, -113, 28, 26), Color("#d9a37c"))
	draw_rect(Rect2(-16, -118, 30, 12), Color("#29283c"))
	draw_rect(Rect2(4, -104, 4, 4), Color("#222334"))
	draw_set_transform(Vector2.ZERO)
