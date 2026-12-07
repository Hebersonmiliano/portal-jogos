extends Node2D
const Motion = preload("res://scripts/movement.gd")
const ActorArt = preload("res://scripts/art/actor_art.gd")
var art_ticks := 0
var art_moving := false
var gait_phase := 0.0
const Vitality = preload("res://scripts/combat/vitality.gd")
const Formation = preload("res://scripts/combat/formation.gd")
const Volume = preload("res://scripts/combat/combat_volume.gd")
signal impact(point: Vector2, direction: float, heavy: bool)
var formation_slot := -1
signal defeated
var health = Vitality.new(40)
var target
var stun := 0
var windup := 0
var recovery := 0
var facing := -1.0
var flash := 0
var hitstop_ticks := 0
var coordinator
var held_by: Node2D
var throw_ticks := 0
var throw_direction := 1.0
var throw_damage := 0
var throw_height := 0.0
const THROW_TICKS := 24
const Recovery = preload("res://scripts/combat/recovery.gd")
var recovery_state = Recovery.new()

func can_be_grabbed() -> bool:
	return health.current > 0 and not recovery_state.protected() and not is_instance_valid(held_by) and throw_ticks == 0

func begin_hold(owner: Node2D) -> bool:
	if not can_be_grabbed() or not is_instance_valid(owner):
		return false
	held_by = owner
	_release_slot()
	windup = 0
	recovery = 0
	stun = 0
	hitstop_ticks = 0
	return true

func end_hold(owner: Node2D) -> void:
	if held_by == owner:
		held_by = null
		recovery = maxi(recovery, 12)

func launch(owner: Node2D, direction: float, damage: int) -> bool:
	if held_by != owner or not is_instance_valid(owner) or health.current <= 0:
		return false
	end_hold(owner)
	throw_direction = -1.0 if direction < 0.0 else 1.0
	throw_damage = maxi(0, damage)
	throw_ticks = THROW_TICKS
	return true

func _release_slot() -> void:
	if coordinator != null:
		coordinator.release(get_instance_id())

func _exit_tree() -> void:
	_release_slot()

func _ready() -> void:
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_to_group("lab_enemy")
	health.defeated.connect(_on_defeated)

func _on_defeated() -> void:
	_release_slot()
	remove_from_group("lab_enemy")
	defeated.emit()
	queue_free()

func receive_hit(amount: int, direction: float) -> void:
	if recovery_state.protected():
		return
	if health.apply_damage(amount):
		held_by = null
		throw_ticks = 0
		throw_height = 0.0
		throw_damage = 0
		_release_slot()
		hitstop_ticks = 3
		stun = 16
		windup = 0
		recovery = 12
		flash = 8
		position = Motion.constrain(position + Vector2(direction * 20, 0))
		if amount >= 28 and health.current > 0:
			recovery_state.start()
			stun = 0
			hitstop_ticks = 0

func _physics_process(delta: float) -> void:
	art_moving = false
	if health.current <= 0:
		return
	if recovery_state.locked():
		recovery_state.advance()
		queue_redraw()
		return
	recovery_state.advance()
	if is_instance_valid(held_by):
		queue_redraw()
		return
	if throw_ticks > 0:
		throw_ticks -= 1
		position = Motion.constrain(position + Vector2(throw_direction * 260.0 * delta, 0))
		throw_height = sin(PI * float(throw_ticks) / float(THROW_TICKS)) * 48.0
		if throw_ticks == 0:
			var damage := throw_damage
			throw_damage = 0
			throw_height = 0.0
			var landing_point := global_position + Vector2(0, -12)
			receive_hit(damage, throw_direction)
			if damage > 0:
				impact.emit(landing_point, throw_direction, true)
		queue_redraw()
		return
	if not is_instance_valid(target):
		_release_slot()
		return
	if hitstop_ticks > 0:
		hitstop_ticks -= 1
		queue_redraw()
		return
	if target.health.current <= 0:
		_release_slot()
		windup = 0
		queue_redraw()
		return
	art_ticks += 1
	flash = maxi(0, flash - 1)
	var offset: Vector2 = target.position - position
	if absf(offset.x) > 1.0 and windup == 0:
		facing = signf(offset.x)
	if stun > 0:
		stun -= 1
	elif windup > 0:
		windup -= 1
		if windup == 0:
			if Volume.overlaps(offset, facing, 48.0, 18.0, target.height):
				var hit_point: Vector2 = target.global_position + Vector2(0, -60)
				var before: int = target.health.current
				target.receive_hit(8, facing)
				if target.health.current < before:
					impact.emit(hit_point, facing, false)
			_release_slot()
			recovery = 40
	elif recovery > 0:
		recovery -= 1
	elif target.health.current > 0:
		if absf(offset.x) <= 42.0 and absf(offset.y) <= 12.0:
			if coordinator == null or coordinator.try_acquire(get_instance_id()):
				windup = 22
		else:
			var move := Vector2(signf(offset.x) if absf(offset.x) > 36.0 else 0.0, signf(offset.y) if absf(offset.y) > 8.0 else 0.0)
			var approach := move.limit_length() * Vector2(72, 54)
			if formation_slot >= 0:
				approach = Formation.approach_velocity(position, Formation.approach_point(target.position, formation_slot))
			var previous_position := position
			position = Motion.constrain(position + approach * delta)
			var travel := position - previous_position
			art_moving = travel.length_squared() > 0.0001
			if art_moving:
				gait_phase = ActorArt.gait_advance(gait_phase, travel, 72.0)
	queue_redraw()

func visual_frame() -> int:
	if health.current <= 0 or recovery_state.down > 0:
		return 39
	if recovery_state.getup > 0:
		return ActorArt.getup(recovery_state.getup)
	if throw_ticks > 0:
		return 43
	if is_instance_valid(held_by) or stun > 0:
		return 37 if stun > 8 else 38
	if windup > 0:
		return 15 if windup > 11 else 44
	if recovery > 34:
		return 16 if recovery >= 38 else 45
	if recovery > 0:
		return 17 if recovery > 17 else 46
	return ActorArt.gait_frame(gait_phase) if art_moving else ActorArt.idle(art_ticks)

func _draw() -> void:
	ActorArt.paint(self, ActorArt.BRAWLER, visual_frame(), facing, throw_height, flash > 0)
	var bar_y := -142.0 - throw_height
	if recovery_state.down > 0:
		bar_y = -42.0
	elif recovery_state.getup > 0:
		bar_y = -90.0
	draw_rect(Rect2(-24, bar_y, 48, 5), Color("#331d34"))
	draw_rect(Rect2(-24, bar_y, 48.0 * health.current / health.maximum, 5), Color("#f28088"))
	if windup > 0:
		draw_circle(Vector2(0, bar_y - 12), 5, Color("#ffce66"))
