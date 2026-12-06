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
const Grapple = preload("res://scripts/combat/grapple.gd")
var grapple = Grapple.new()
var grapple_recovery := 0

func try_grab() -> bool:
	if not is_inside_tree() or health.current <= 0 or stun_ticks > 0 or hitstop_ticks > 0 or combo.busy() or grapple_recovery > 0 or grapple.target() != null or vertical_speed > 0.0:
		return false
	var best = null
	var best_distance := INF
	for enemy in get_tree().get_nodes_in_group("lab_enemy"):
		var offset: Vector2 = enemy.position - position
		if enemy.can_be_grabbed() and Grapple.eligible(offset, facing, height) and offset.length_squared() < best_distance:
			best = enemy
			best_distance = offset.length_squared()
	if best == null or not best.begin_hold(self):
		return false
	if not grapple.begin(best):
		best.end_hold(self)
		return false
	return true

func release_grab() -> void:
	var held = grapple.target()
	if is_instance_valid(held):
		held.end_hold(self)
	grapple.release()

func throw_grabbed() -> bool:
	var held = grapple.target()
	if not is_instance_valid(held) or not held.launch(self, facing, Grapple.THROW_DAMAGE):
		release_grab()
		return false
	grapple.release()
	grapple_recovery = 18
	impact.emit(held.global_position + Vector2(0, -60), facing, true)
	return true

func _exit_tree() -> void:
	release_grab()

func receive_hit(amount: int, direction: float) -> void:
	if health.apply_damage(amount):
		release_grab()
		combo.cancel()
		hitstop_ticks = 0
		stun_ticks = 18
		flash_ticks = 8
		position = Motion.constrain(position + Vector2(direction * 18, 0))

func _physics_process(delta: float) -> void:
	flash_ticks = maxi(0, flash_ticks - 1)
	if health.current <= 0:
		release_grab()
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
	if grapple_recovery > 0:
		grapple_recovery -= 1
		velocity = Vector2.ZERO
		queue_redraw()
		return
	var held = grapple.target()
	if is_instance_valid(held):
		velocity = Vector2.ZERO
		if held.held_by != self or held.health.current <= 0 or not grapple.advance():
			release_grab()
		elif Input.is_action_just_pressed("grab") or Input.is_action_just_pressed("attack"):
			throw_grabbed()
		else:
			held.position = Motion.constrain(position + Vector2(facing * 30, 0))
		queue_redraw()
		return
	if grapple.remaining > 0:
		release_grab()
	if Input.is_action_just_pressed("grab") and try_grab():
		velocity = Vector2.ZERO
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
				if target.throw_ticks == 0 and not is_instance_valid(target.held_by) and combo.can_hit(target.get_instance_id(), target.position - position, facing, height, Volume.BODY_HALF, Volume.BODY_HEIGHT if combo.index == 4 else 0.0):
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
	if grapple.target() != null:
		draw_set_transform(Vector2.ZERO, 0.0, Vector2(facing, 1))
		draw_rect(Rect2(17, -82, 25, 13), Color("#f1c292"))
		draw_set_transform(Vector2.ZERO)
	if flash_ticks > 0:
		draw_circle(Vector2(0, -62 - height), 7, Color("#fff1d0"))
