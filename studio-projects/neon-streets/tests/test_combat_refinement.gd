extends SceneTree
const Combo = preload("res://scripts/combat/combo.gd")
const Coordinator = preload("res://scripts/combat/attack_coordinator.gd")
var failures := 0
var checks := 0

func check(condition: bool, label_text: String) -> void:
	checks += 1
	if not condition:
		failures += 1
		push_error("FAIL: " + label_text)
	else:
		print("PASS: " + label_text)

func _initialize() -> void:
	var pool = Coordinator.new(2)
	check(pool.try_acquire(1) and pool.try_acquire(2), "two attack reservations")
	check(not pool.try_acquire(3) and pool.count() == 2, "third attacker denied")
	check(pool.try_acquire(1) and pool.count() == 2, "idempotent reservation")
	pool.release(1)
	check(pool.try_acquire(3) and pool.count() == 2, "released slot reused")
	pool.release(99)
	check(pool.count() == 2, "unknown release safe")
	var combo = Combo.new()
	combo.request_kick()
	check(combo.index == 3 and not combo.active(), "kick startup")
	for i in range(9):
		combo.advance()
	check(combo.active() and combo.can_hit(1, Vector2(80, 0), 1, 0), "kick extended reach")
	check(not combo.can_hit(2, Vector2(85, 0), 1, 0), "kick range limit")
	check(combo.register_hit(1) == 18 and combo.register_hit(1) == 0, "kick damage once")
	combo.request()
	for i in range(20):
		combo.advance()
	check(not combo.busy(), "kick does not chain")
	combo.request()
	for i in range(5):
		combo.advance()
	combo.request_kick()
	check(combo.index == 0, "kick cannot interrupt punch")
	combo.cancel()
	print("M2 refinement: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
