extends RefCounted
const Volume = preload("res://scripts/combat/combat_volume.gd")
# Fixed-tick attack timeline. Each swing owns its hit registry.
const ATTACKS := [
	{"startup": 5, "active": 3, "recovery": 10, "damage": 10, "reach": 54.0},
	{"startup": 6, "active": 3, "recovery": 11, "damage": 12, "reach": 60.0},
	{"startup": 8, "active": 4, "recovery": 16, "damage": 20, "reach": 72.0},
	{"startup": 9, "active": 4, "recovery": 16, "damage": 18, "reach": 84.0},
	{"startup": 4, "active": 8, "recovery": 10, "damage": 22, "reach": 76.0},
	{"startup": 8, "active": 6, "recovery": 24, "damage": 30, "reach": 100.0}
]
var index := -1
var tick := 0
var buffered := false
var hit_ids: Dictionary = {}

func busy() -> bool:
	return index >= 0

func request() -> void:
	if not busy():
		_start(0)
	elif index < 2 and tick >= int(ATTACKS[index].startup):
		buffered = true

func request_kick() -> void:
	if not busy():
		_start(3)

func request_aerial() -> void:
	if not busy():
		_start(4)

func request_special() -> void:
	if not busy():
		_start(5)

func _start(next: int) -> void:
	index = next
	tick = 0
	buffered = false
	hit_ids.clear()

func cancel() -> void:
	_start(-1)

func advance() -> void:
	if not busy():
		return
	tick += 1
	var data: Dictionary = ATTACKS[index]
	if tick >= int(data.startup) + int(data.active) + int(data.recovery):
		if buffered and index < 2:
			_start(index + 1)
		else:
			cancel()

func active() -> bool:
	if not busy():
		return false
	var data: Dictionary = ATTACKS[index]
	return tick >= int(data.startup) and tick < int(data.startup) + int(data.active)

func can_hit(id: int, offset: Vector2, facing: float, height_difference: float, half_size: Vector2 = Vector2.ZERO, vertical_extent: float = 0.0) -> bool:
	if not active() or hit_ids.has(id):
		return false
	if index == 5:
		return absf(offset.x) <= 100.0 + half_size.x and absf(offset.y) <= 36.0 + half_size.y and absf(height_difference) <= 24.0 + vertical_extent
	return Volume.overlaps(offset, facing, float(ATTACKS[index].reach), 18.0, height_difference, half_size, vertical_extent)

func register_hit(id: int) -> int:
	if not active() or hit_ids.has(id):
		return 0
	hit_ids[id] = true
	return int(ATTACKS[index].damage)
