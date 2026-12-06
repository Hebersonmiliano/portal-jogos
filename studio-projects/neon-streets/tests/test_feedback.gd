extends SceneTree
const Feedback = preload("res://scripts/combat/feedback.gd")
const Formation = preload("res://scripts/combat/formation.gd")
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
	var light := Feedback.make_sound(false)
	var heavy := Feedback.make_sound(true)
	check(light.mix_rate == 22050 and light.format == AudioStreamWAV.FORMAT_16_BITS and not light.stereo, "original PCM format")
	check(light.data.size() == int(22050 * 0.09) * 2, "light impact duration")
	check(heavy.data.size() > light.data.size() and heavy.data != light.data, "heavy sound differs")
	var fb = Feedback.new()
	fb.muted = true
	fb.on_impact(Vector2.ZERO, 1, true)
	check(fb.shake_strength == 6.0 and fb.shake_remaining == 0.15, "heavy shake initialized")
	var left: float = fb.step_shake(0.01, 480)
	check(left >= 0.0 and left <= 6.0, "left edge shake bounded")
	fb.on_impact(Vector2.ZERO, 1, true)
	var right: float = fb.step_shake(0.01, 1920)
	check(right <= 0.0 and right >= -6.0, "right edge shake bounded")
	check(fb.step_shake(1.0, 960) == 0.0 and fb.shake_strength == 0.0, "shake expires")
	fb.set_reduced(true)
	fb.on_impact(Vector2.ZERO, 1, true)
	check(fb.shake_remaining == 0.0 and fb.step_shake(0.01, 960) == 0.0, "reduced effects suppress shake")
	fb.free()
	var p := Vector2(500, 430)
	check(Formation.approach_point(p, 0) == Vector2(540, 418), "right upper lane")
	check(Formation.approach_point(p, 1) == Vector2(460, 430), "left central lane")
	check(Formation.approach_point(p, 2) == Vector2(540, 442), "right lower lane")
	check(Formation.approach_point(Vector2(40, 350), 1).x == 80, "left boundary fallback")
	check(Formation.approach_point(Vector2(2360, 505), 2) == Vector2(2320, 505), "right boundary and depth clamp")
	check(Formation.approach_velocity(p, p) == Vector2.ZERO, "approach deadzone")
	check(Formation.approach_velocity(p, p + Vector2(100, 100)).length() <= 72.0, "diagonal steering normalized")
	print("M2 feedback and formation: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
