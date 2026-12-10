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
const Energy = preload("res://scripts/combat/energy.gd")
const Recovery = preload("res://scripts/combat/recovery.gd")
var energy = Energy.new()
var recovery_state = Recovery.new()

func try_special() -> bool:
	if health.current <= 0 or recovery_state.locked() or stun_ticks > 0 or hitstop_ticks > 0 or grapple_recovery > 0 or combo.busy() or grapple.target() != null or height > 0.0 or vertical_speed > 0.0:
		return false
	if not energy.spend():
		return false
	combo.request_special()
	return true

func try_grab() -> bool:
	if not is_inside_tree() or health.current <= 0 or recovery_state.locked() or stun_ticks > 0 or hitstop_ticks > 0 or combo.busy() or grapple_recovery > 0 or grapple.target() != null or vertical_speed > 0.0:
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
	return true

func _exit_tree() -> void:
	release_grab()

func receive_hit(amount: int, direction: float) -> void:
	if recovery_state.protected():
		return
	if health.apply_damage(amount):
		reset_ground_gait()
		release_grab()
		combo.cancel()
		hitstop_ticks = 0
		stun_ticks = 18
		flash_ticks = 8
		position = Motion.constrain(position + Vector2(direction * 18, 0))
		if amount >= 20 and health.current > 0:
			recovery_state.start()
			stun_ticks = 0
			height = 0.0
			vertical_speed = 0.0

func _physics_process(delta: float) -> void:
	flash_ticks = maxi(0, flash_ticks - 1)
	if health.current <= 0:
		release_grab()
		reset_ground_gait()
		queue_redraw()
		return
	if recovery_state.locked():
		recovery_state.advance()
		reset_ground_gait()
		queue_redraw()
		return
	recovery_state.advance()
	if hitstop_ticks > 0:
		if Input.is_action_just_pressed("attack"):
			combo.request()
		hitstop_ticks -= 1
		queue_redraw()
		return
	if stun_ticks > 0:
		stun_ticks -= 1
		reset_ground_gait()
		var state := Motion.step_jump(Vector2(height, vertical_speed), delta)
		height = state.x
		vertical_speed = state.y
		queue_redraw()
		return
	if grapple_recovery > 0:
		grapple_recovery -= 1
		reset_ground_gait()
		queue_redraw()
		return
	var held = grapple.target()
	if is_instance_valid(held):
		reset_ground_gait()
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
		reset_ground_gait()
		queue_redraw()
		return
	if height <= 0.0 and vertical_speed <= 0.0:
		aerial_used = false
	if Input.is_action_just_pressed("special") and try_special():
		pass
	elif (Input.is_action_just_pressed("attack") or Input.is_action_just_pressed("kick")) and height > 0.0 and not aerial_used and not combo.busy():
		combo.request_aerial()
		aerial_used = true
	elif Input.is_action_just_pressed("attack") and height <= 0.0 and vertical_speed <= 0.0:
		combo.request()
	elif Input.is_action_just_pressed("kick") and height <= 0.0 and vertical_speed <= 0.0:
		combo.request_kick()
	if combo.busy():
		reset_ground_gait()
		if combo.index == 4:
			velocity = Vector2(facing * 180.0, 0.0)
			move_and_slide()
			position = Motion.constrain(position)
			var aerial_state := Motion.step_jump(Vector2(height, vertical_speed), delta)
			height = aerial_state.x
			vertical_speed = aerial_state.y
			if height <= 0.0:
				velocity = Vector2.ZERO
				combo.cancel()
				queue_redraw()
				return
		combo.advance()
		if combo.active():
			for target in get_tree().get_nodes_in_group("lab_enemy"):
				if target.throw_ticks == 0 and not target.recovery_state.protected() and not is_instance_valid(target.held_by) and combo.can_hit(target.get_instance_id(), target.position - position, facing, height, Volume.BODY_HALF, Volume.BODY_HEIGHT if combo.index == 4 else 0.0):
					var damage: int = combo.register_hit(target.get_instance_id())
					var impact_point: Vector2 = target.global_position + Vector2(0, -60)
					var hit_direction := facing
					if combo.index == 5:
						hit_direction = -1.0 if target.position.x < position.x else 1.0
					target.receive_hit(damage, hit_direction)
					if combo.index != 5:
						energy.reward()
					impact.emit(impact_point, hit_direction, combo.index >= 2)
					hitstop_ticks = HITSTOP_TICKS
		queue_redraw()
	else:
		super._physics_process(delta)

func visual_frame() -> int:
	if health.current <= 0 or recovery_state.down > 0:
		return 39
	if recovery_state.getup > 0:
		return ActorArt.getup(recovery_state.getup)
	if stun_ticks > 0:
		return 37 if stun_ticks > 9 else 38
	if grapple.target() != null:
		return 33
	if grapple_recovery > 0:
		return 34 + clampi(floori(float(18 - grapple_recovery) / 6.0), 0, 2)
	if combo.busy():
		var data: Dictionary = Combo.ATTACKS[combo.index]
		return ActorArt.attack_detailed(combo.index, combo.tick, int(data.startup), int(data.active), int(data.recovery))
	return super.visual_frame()

func _draw() -> void:
	ActorArt.paint(self, ActorArt.HERO, visual_frame(), facing, height, flash_ticks > 0)
	if recovery_state.safe > 0 and not recovery_state.locked() and health.current > 0:
		draw_arc(Vector2(0, -58), 32.0, 0.0, TAU, 24, Color(0.35, 0.9, 1.0, 0.6), 2.0)
	if combo.active() and combo.index == 5:
		draw_arc(Vector2(0, -50), 88.0, 0.0, TAU, 32, Color("#67e8f9"), 4.0)
