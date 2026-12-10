extends CharacterBody2D
const Motion = preload("res://scripts/movement.gd")
const ActorArt = preload("res://scripts/art/actor_art.gd")
const WALK_CYCLE := 96.0
const RUN_CYCLE := 132.0
const RUN_SPEED_SCALE := 1.5
const RUN_BLEND_RATE := 5.0
const SETTLE_TICKS := 4

var art_ticks := 0
var height := 0.0
var vertical_speed := 0.0
var facing := 1.0
var gait_phase := 0.0
var run_blend := 0.0
var gait_running := false
var settle_ticks := 0

func _ready() -> void:
	motion_mode = CharacterBody2D.MOTION_MODE_FLOATING
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST

func _physics_process(delta: float) -> void:
	var direction := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	var grounded := height <= 0.0
	var was_moving := grounded and velocity.length_squared() > 1.0
	if absf(direction.x) > 0.01:
		var next_facing := signf(direction.x)
		if grounded and next_facing != facing:
			reset_ground_gait()
		facing = next_facing
	if grounded:
		var wants_run := Input.is_action_pressed("run") and not direction.is_zero_approx()
		run_blend = move_toward(run_blend, 1.0 if wants_run else 0.0, RUN_BLEND_RATE * delta)
	velocity = Motion.planar_velocity(direction) * lerpf(1.0, RUN_SPEED_SCALE, run_blend)
	var previous_position := position
	move_and_slide()
	position = Motion.constrain(position)
	var travel := position - previous_position
	velocity = travel / delta
	if Input.is_action_just_pressed("jump") and grounded:
		vertical_speed = Motion.JUMP_SPEED
	var jump_state := Motion.step_jump(Vector2(height, vertical_speed), delta)
	height = jump_state.x
	vertical_speed = jump_state.y
	if height <= 0.0 and not direction.is_zero_approx() and travel.is_zero_approx():
		run_blend = 0.0
	if height > 0.0:
		settle_ticks = 0
	elif velocity.length_squared() > 1.0:
		var previous_support := support_phase(gait_phase)
		gait_phase = ActorArt.gait_advance(gait_phase, travel, lerpf(WALK_CYCLE, RUN_CYCLE, run_blend))
		# Both cycles put contact at the beginning of each half-stride.
		if support_phase(gait_phase) != previous_support:
			gait_running = run_blend >= 0.5
		settle_ticks = 0
		art_ticks = 0
	elif was_moving:
		settle_ticks = SETTLE_TICKS
	elif settle_ticks > 0:
		settle_ticks -= 1
	else:
		gait_running = false
		art_ticks += 1
	queue_redraw()

static func support_phase(phase: float) -> float:
	return floorf(fposmod(phase, 1.0) * 2.0) * 0.5

func reset_ground_gait() -> void:
	velocity = Vector2.ZERO
	run_blend = 0.0
	gait_running = false
	gait_phase = support_phase(gait_phase)
	settle_ticks = 0
	art_ticks = 0

func _gait_frame(phase: float) -> int:
	var walk_frame := ActorArt.gait_frame(phase)
	return ActorArt.RUN_FIRST + walk_frame - 4 if gait_running else walk_frame

func visual_frame() -> int:
	if height > 0.0:
		return 12 if vertical_speed > 100.0 else (13 if vertical_speed > -100.0 else 14)
	if velocity.length_squared() > 1.0 or settle_ticks > SETTLE_TICKS / 2.0:
		return _gait_frame(gait_phase)
	if settle_ticks > 0:
		return _gait_frame(support_phase(gait_phase))
	return ActorArt.idle(art_ticks)

func _draw() -> void:
	ActorArt.paint(self, ActorArt.HERO, visual_frame(), facing, height)
