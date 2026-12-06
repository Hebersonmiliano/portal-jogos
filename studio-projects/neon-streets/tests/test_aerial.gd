extends SceneTree
const Combo = preload("res://scripts/combat/combo.gd")
const Volume = preload("res://scripts/combat/combat_volume.gd")
const FX = preload("res://scripts/combat/impact_fx.gd")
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
	check(Volume.attack_rect(Vector2.ZERO, -1, 54, 18) == Rect2(-54, -18, 54, 36), "mirrored attack volume")
	check(Volume.hurt_rect(Vector2.ZERO) == Rect2(-8, -5, 16, 10), "independent hurt volume")
	check(Volume.overlaps(Vector2(62, 23), 1, 54, 18, 0, Volume.BODY_HALF), "body edge overlap")
	check(not Volume.overlaps(Vector2(63, 23), 1, 54, 18, 0, Volume.BODY_HALF), "outside body edge")
	check(not Volume.overlaps(Vector2(-9, 0), 1, 54, 18, 0, Volume.BODY_HALF), "behind body rejected")
	var combo = Combo.new()
	combo.request_aerial()
	check(combo.index == 4 and not combo.active(), "aerial startup")
	for i in range(4):
		combo.advance()
	check(combo.active(), "aerial active")
	check(combo.can_hit(1, Vector2(72, 10), 1, 45, Volume.BODY_HALF, Volume.BODY_HEIGHT), "aerial vertical reach")
	check(not combo.can_hit(2, Vector2(72, 10), 1, 49, Volume.BODY_HALF, Volume.BODY_HEIGHT), "aerial height limit")
	check(combo.register_hit(1) == 22 and combo.register_hit(1) == 0, "aerial damage once")
	var fx = FX.new()
	for i in range(20):
		fx.burst(Vector2(i, 0), 1, true)
	check(fx.bursts.size() == FX.MAX_BURSTS, "bounded impact pool")
	fx._process(0.2)
	check(fx.bursts.is_empty(), "impact expiry")
	fx.enabled = false
	fx.burst(Vector2.ZERO, 1, true)
	check(fx.bursts.is_empty(), "reduced effects option")
	fx.free()
	print("M2 aerial and volume: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
