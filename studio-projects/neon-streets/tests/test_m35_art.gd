extends SceneTree
const Art = preload("res://scripts/art/actor_art.gd")
const City = preload("res://scripts/art/night_city.gd")
const Lab = preload("res://scenes/combat_lab.tscn")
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
	call_deferred("_run")
func _run() -> void:
	check(City.skyline_shift(480) == 0.0, "skyline starts at original art")
	check(City.skyline_shift(1920) == 48.0, "skyline displacement bounded")
	check(City.skyline_shift(0) == 0.0 and City.skyline_shift(3000) == 48.0, "camera extremes clamped")
	check(City.light_tint(520).r > City.light_tint(800).r, "warm practical light zone")
	check(City.light_tint(800).b > City.light_tint(520).b, "cool shade tint")
	check(Art.pose_offset(0) == Vector2.ZERO and Art.pose_offset(2) == Vector2(0,-2), "idle movement bounded")
	check(Art.pose_scale(2).y > 1.0 and Art.pose_scale(2).y <= 1.02, "idle breathing scale")
	check(Art.pose_offset(6) == Vector2(0,-3), "walking lift")
	check(Art.pose_offset(16) == Vector2.ZERO and Art.pose_scale(39) == Vector2.ONE, "combat and down pivot preserved")
	var lab = Lab.instantiate()
	root.add_child(lab)
	await process_frame
	var city = lab.city
	check(city.depth_material != null and city.get_child(3).material == city.depth_material, "shader applied to street")
	city.set_reduced(true)
	check(city.reduced and city.depth_material.get_shader_parameter("reduced") == true, "reduced grade switch")
	city.update_parallax(1920)
	check(is_equal_approx(float(city.depth_material.get_shader_parameter("sky_shift")), 48.0 / 2400.0) and city.get_child(3).position == Vector2.ZERO, "depth updates without moving ground")
	lab.queue_free()
	await process_frame
	print("M3.5 composition: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
