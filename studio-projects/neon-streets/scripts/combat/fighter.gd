extends "res://scripts/player.gd"
signal impact(point: Vector2, direction: float, heavy: bool)
const Volume = preload("res://scripts/combat/combat_volume.gd")
const Combo = preload("res://scripts/combat/combo.gd")
const Vitality = preload("res://scripts/combat/vitality.gd")
var combo = Combo.new()
var health = Vitality.new(100)
var stun_ticks := 0
var flash_ticks := 0
var hitstop_ticks := 0
const HITSTOP_TICKS := 3
var aerial_used := false

func receive_hit(amount: int, direction: float) -> void:
	if health.apply_damage(amount):
		combo.cancel()
		hitstop_ticks = 0
		stun_ticks = 18
		flash_ticks = 8
		position = Motion.constrain(position + Vector2(direction * 18, 0))

func _physics_process(delta: float) -> void:
	flash_ticks = maxi(0, flash_ticks - 1)
	if health.current <= 0:
		velocity = Vector2.ZERO
		queue_redraw()
		return
	if hitstop_ticks > 0:
		if Input.is_action_just_pressed("attack"):
			combo.request()
		hitstop_ticks -= 1
		queue_redraw()
		return
	if stun_ticks > 0:
		stun_ticks -= 1
		velocity = Vector2.ZERO
		var state := Motion.step_jump(Vector2(height, vertical_speed), delta)
		height = state.x
		vertical_speed = state.y
		queue_redraw()
		return
	if height <= 0.0 and vertical_speed <= 0.0:
		aerial_used = false
	if (Input.is_action_just_pressed("attack") or Input.is_action_just_pressed("kick")) and height > 0.0 and not aerial_used and not combo.busy():
		combo.request_aerial()
		aerial_used = true
	elif Input.is_action_just_pressed("attack") and height <= 0.0 and vertical_speed <= 0.0:
		combo.request()
	elif Input.is_action_just_pressed("kick") and height <= 0.0 and vertical_speed <= 0.0:
		combo.request_kick()
	if combo.busy():
		velocity = Vector2.ZERO
		if combo.index == 4:
			velocity = Vector2(facing * 180.0, 0.0)
			move_and_slide()
			position = Motion.constrain(position)
			var aerial_state := Motion.step_jump(Vector2(height, vertical_speed), delta)
			height = aerial_state.x
			vertical_speed = aerial_state.y
			if height <= 0.0:
				combo.cancel()
				queue_redraw()
				return
		combo.advance()
		if combo.active():
			for target in get_tree().get_nodes_in_group("lab_enemy"):
				if combo.can_hit(target.get_instance_id(), target.position - position, facing, height, Volume.BODY_HALF, Volume.BODY_HEIGHT if combo.index == 4 else 0.0):
					var damage: int = combo.register_hit(target.get_instance_id())
					var impact_point: Vector2 = target.global_position + Vector2(0, -60)
					target.receive_hit(damage, facing)
					impact.emit(impact_point, facing, combo.index >= 2)
					hitstop_ticks = HITSTOP_TICKS
		queue_redraw()
	else:
		super._physics_process(delta)

func _draw() -> void:
	super._draw()
	if combo.active():
		draw_set_transform(Vector2(0, -height), 0.0, Vector2(facing, 1))
		if combo.index >= 3:
			draw_rect(Rect2(9, -42, 66, 14), Color("#334b76"))
			draw_rect(Rect2(67, -43, 15, 16), Color("#d7e1e9"))
		else:
			draw_rect(Rect2(18, -74, 36 + combo.index * 8, 12), Color("#f1c292"))
			draw_rect(Rect2(48 + combo.index * 8, -78, 10, 18), Color("#2ed8c3"))
		draw_set_transform(Vector2.ZERO)
	if flash_ticks > 0:
		draw_circle(Vector2(0, -62 - height), 7, Color("#fff1d0"))
