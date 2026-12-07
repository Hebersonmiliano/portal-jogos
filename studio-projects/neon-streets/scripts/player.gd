extends CharacterBody2D
const Motion = preload("res://scripts/movement.gd")
const ActorArt = preload("res://scripts/art/actor_art.gd")
var art_ticks := 0
var height := 0.0
var vertical_speed := 0.0
var facing := 1.0
var stride := 0.0
var gait_phase := 0.0

func _ready() -> void:
	motion_mode = CharacterBody2D.MOTION_MODE_FLOATING
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST

func _physics_process(delta: float) -> void:
	var direction := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	velocity = Motion.planar_velocity(direction)
	var previous_position := position
	move_and_slide()
	position = Motion.constrain(position)
	if absf(direction.x) > 0.01:
		facing = signf(direction.x)
	if Input.is_action_just_pressed("jump") and height <= 0.0:
		vertical_speed = Motion.JUMP_SPEED
	var jump_state := Motion.step_jump(Vector2(height, vertical_speed), delta)
	height = jump_state.x
	vertical_speed = jump_state.y
	art_ticks += 1
	stride += delta * 12.0 if direction.length_squared() > 0.01 else 0.0
	if height <= 0.0:
		gait_phase = ActorArt.gait_advance(gait_phase, position - previous_position, 96.0)
	queue_redraw()

func visual_frame() -> int:
	if height > 0.0:
		return 12 if vertical_speed > 100.0 else (13 if vertical_speed > -100.0 else 14)
	if velocity.length_squared() > 1.0:
		return ActorArt.gait_frame(gait_phase)
	return ActorArt.idle(art_ticks)

func _draw() -> void:
	ActorArt.paint(self, ActorArt.HERO, visual_frame(), facing, height)
