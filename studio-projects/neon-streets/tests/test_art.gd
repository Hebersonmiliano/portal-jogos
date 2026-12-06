extends SceneTree
const City = preload("res://scripts/art/night_city.gd")
const HUD = preload("res://scripts/art/combat_hud.gd")
const Lab = preload("res://scenes/combat_lab.tscn")
var checks := 0
var failures := 0

func _initialize() -> void:
	call_deferred("_run")

func check(value: bool, message: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + message)
	else:
		print("PASS: " + message)

func _run() -> void:
	check(City.layer_offset(480, 0.15) == 0, "parallax initial origin")
	check(City.layer_offset(1920, 0.15) == 1224, "distant parallax displacement")
	check(City.layer_offset(1920, 0.35) == 936, "middle parallax displacement")
	check(City.layer_offset(1920, 0.65) == 504, "near parallax displacement")
	check(City.layer_offset(3000, 0.15) == 1224 and City.layer_offset(0, 0.15) == 0, "parallax camera bounds")
	check(HUD.ratio(-5) == 0.0 and HUD.ratio(150) == 1.0, "HUD bar clamps")
	check(HUD.ratio(50) == 0.5 and HUD.ratio(0, 0) == 0.0, "HUD ratios safe")
	var lab = Lab.instantiate()
	root.add_child(lab)
	await process_frame
	var city = lab.city
	var hud = lab.combat_hud
	check(city.layers.size() == 3 and city.get_child_count() == 4, "three skyline layers and one fixed street")
	check(city.z_index < 0, "background behind actors")
	check(city.camera == lab.stage_camera, "parallax uses stage camera")
	city.update_parallax(960)
	check(city.layers[0].position.x > city.layers[1].position.x and city.layers[1].position.x > city.layers[2].position.x, "layer depth ordering")
	check(city.get_child(3).position == Vector2.ZERO, "foreground stays anchored to physics")
	check(hud.get_parent() is CanvasLayer and hud.size == Vector2(960, 540), "HUD independent of camera")
	lab.fighter.energy.current = 50
	lab.fighter.receive_hit(8, 1)
	lab._refresh_combat_hud()
	check(hud.hp == 92 and hud.energy == 50 and hud.enemies == 3, "live bars reflect combat state")
	for enemy in get_nodes_in_group("lab_enemy"):
		enemy.receive_hit(100, 1)
	lab._refresh_combat_hud()
	check(hud.points == 300 and hud.enemies == 0 and hud.result == "ARENA LIMPA", "live victory state")
	lab.feedback.set_reduced(true)
	lab._update_feedback_label()
	lab._refresh_combat_hud()
	check("reduzidos" in hud.options, "HUD reduced effects status")
	lab.queue_free()
	await process_frame
	print("M3 art and HUD: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
