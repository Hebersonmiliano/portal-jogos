extends Node2D
const Motion = preload("res://scripts/movement.gd")
const Vitality = preload("res://scripts/combat/vitality.gd")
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

func _release_slot() -> void:
	if coordinator != null:
		coordinator.release(get_instance_id())

func _exit_tree() -> void:
	_release_slot()

func _ready() -> void:
	add_to_group("lab_enemy")
	health.defeated.connect(_on_defeated)

func _on_defeated() -> void:
	_release_slot()
	remove_from_group("lab_enemy")
	defeated.emit()
	queue_free()

func receive_hit(amount: int, direction: float) -> void:
	if health.apply_damage(amount):
		_release_slot()
		hitstop_ticks = 3
		stun = 16
		windup = 0
		recovery = 12
		flash = 8
		position = Motion.constrain(position + Vector2(direction * 20, 0))

func _physics_process(delta: float) -> void:
	if health.current <= 0 or not is_instance_valid(target):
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
	flash = maxi(0, flash - 1)
	var offset: Vector2 = target.position - position
	if absf(offset.x) > 1.0:
		facing = signf(offset.x)
	if stun > 0:
		stun -= 1
	elif windup > 0:
		windup -= 1
		if windup == 0:
			if absf(offset.x) <= 48.0 and absf(offset.y) <= 18.0 and target.height <= 24.0:
				target.receive_hit(8, facing)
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
			position = Motion.constrain(position + move.limit_length() * Vector2(72, 54) * delta)
	queue_redraw()

func _draw() -> void:
	draw_set_transform(Vector2.ZERO, 0.0, Vector2(1, 0.28))
	draw_circle(Vector2.ZERO, 22, Color(0, 0, 0, 0.45))
	draw_set_transform(Vector2.ZERO, 0.0, Vector2(facing, 1))
	draw_rect(Rect2(-16, -43, 13, 43), Color("#3d314e"))
	draw_rect(Rect2(3, -43, 13, 43), Color("#3d314e"))
	draw_rect(Rect2(-22, -83, 44, 43), Color("#d65d6e") if flash == 0 else Color("#fff1d0"))
	draw_rect(Rect2(-12, -108, 24, 26), Color("#bc8e68"))
	draw_rect(Rect2(-13, -112, 26, 10), Color("#61396a"))
	draw_rect(Rect2(17, -74, 26 if windup > 0 else 12, 14), Color("#e2ab80"))
	draw_set_transform(Vector2.ZERO)
	draw_rect(Rect2(-24, -123, 48, 5), Color("#331d34"))
	draw_rect(Rect2(-24, -123, 48.0 * health.current / health.maximum, 5), Color("#f28088"))
	if windup > 0:
		draw_circle(Vector2(0, -135), 5, Color("#ffce66"))
