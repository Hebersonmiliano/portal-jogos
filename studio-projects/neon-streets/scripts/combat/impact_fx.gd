extends Node2D
# Bounded, deterministic visual feedback; no gameplay or physics dependency.
const MAX_BURSTS := 12
const LIFE := 0.18
var bursts: Array[Dictionary] = []
var enabled := true

func burst(point: Vector2, direction: float, heavy: bool) -> void:
	if not enabled:
		return
	if bursts.size() >= MAX_BURSTS:
		bursts.pop_front()
	bursts.append({"point": point, "direction": direction, "heavy": heavy, "age": 0.0})
	queue_redraw()

func _process(delta: float) -> void:
	if bursts.is_empty():
		return
	for i in range(bursts.size() - 1, -1, -1):
		bursts[i].age += delta
		if bursts[i].age >= LIFE:
			bursts.remove_at(i)
	queue_redraw()

func _draw() -> void:
	for b in bursts:
		var age: float = b.age
		var progress := age / LIFE
		var center: Vector2 = b.point
		var direction: float = b.direction
		var count := 8 if b.heavy else 5
		for i in range(count):
			var angle := float(i) * TAU / float(count)
			var ray := Vector2(cos(angle) * direction, sin(angle))
			var start := center + ray * (5.0 + progress * 24.0)
			var color := Color(1.0, 0.77, 0.39, 1.0 - progress)
			draw_line(start, start + ray * (10.0 * (1.0 - progress)), color, 2.0)
