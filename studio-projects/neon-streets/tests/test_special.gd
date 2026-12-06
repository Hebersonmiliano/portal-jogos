extends SceneTree
const Energy = preload("res://scripts/combat/energy.gd")
const Recovery = preload("res://scripts/combat/recovery.gd")
const Combo = preload("res://scripts/combat/combo.gd")
var checks := 0
var failures := 0
func check(value: bool, label_text: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + label_text)
	else:
		print("PASS: " + label_text)

func _initialize() -> void:
	var energy = Energy.new()
	check(energy.current == 100, "full starting energy")
	check(energy.spend() and energy.current == 50, "special costs fifty")
	check(energy.spend() and energy.current == 0 and not energy.spend(), "insufficient energy rejected")
	energy.reward()
	check(energy.current == 8, "normal impact restores energy")
	for i in range(20):
		energy.reward()
	check(energy.current == 100, "energy cap")
	var state = Recovery.new()
	check(not state.locked() and not state.protected(), "normal state")
	state.start()
	check(state.locked() and state.protected(), "down protects actor")
	for i in range(30):
		state.advance()
	check(state.down == 0 and state.getup == 18 and state.locked(), "getup follows down")
	for i in range(18):
		state.advance()
	check(not state.locked() and state.protected(), "post getup invulnerability")
	for i in range(24):
		state.advance()
	check(not state.protected(), "invulnerability expires")
	var combo = Combo.new()
	combo.request_special()
	check(combo.index == 5 and not combo.active(), "special startup")
	for i in range(8):
		combo.advance()
	check(combo.active(), "special active")
	check(combo.can_hit(1, Vector2(-70, 0), 1, 0) and combo.can_hit(2, Vector2(70, 0), 1, 0), "special hits both sides")
	check(not combo.can_hit(3, Vector2(110, 0), 1, 0), "special range bounded")
	check(combo.register_hit(1) == 30 and combo.register_hit(1) == 0, "special deduplication")
	print("M2 special: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
