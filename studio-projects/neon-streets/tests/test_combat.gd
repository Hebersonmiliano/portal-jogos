extends SceneTree
const Combo = preload("res://scripts/combat/combo.gd")
const Vitality = preload("res://scripts/combat/vitality.gd")
var failures := 0
var checks := 0
func check(value: bool, message: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + message)
	else:
		print("PASS: " + message)

func _initialize() -> void:
	var combo = Combo.new()
	combo.request()
	check(combo.busy() and not combo.active(), "startup")
	for i in range(5):
		combo.advance()
	check(combo.active(), "first active frame")
	check(combo.can_hit(1, Vector2(40, 10), 1, 0), "valid target")
	check(not combo.can_hit(2, Vector2(-40, 0), 1, 0), "behind rejected")
	check(not combo.can_hit(2, Vector2(55, 0), 1, 0), "out of reach rejected")
	check(not combo.can_hit(2, Vector2(40, 19), 1, 0), "depth rejected")
	check(not combo.can_hit(2, Vector2(40, 0), 1, 25), "height rejected")
	check(combo.register_hit(1) == 10 and combo.register_hit(1) == 0, "one hit per swing")
	combo.request()
	for i in range(13):
		combo.advance()
	check(combo.index == 1 and combo.tick == 0, "combo continuation")
	for i in range(6):
		combo.advance()
	check(combo.can_hit(1, Vector2(45, 0), 1, 0) and combo.register_hit(1) == 12, "next swing resets registry")
	combo.cancel()
	check(not combo.busy() and not combo.active(), "interrupt")
	var hp = Vitality.new(40)
	check(not hp.apply_damage(-5) and hp.current == 40, "invalid damage rejected")
	check(hp.apply_damage(10) and hp.current == 30, "health decreases")
	check(hp.apply_damage(90) and hp.current == 0 and not hp.apply_damage(1), "health clamps and death idempotent")
	print("M2 combat: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
