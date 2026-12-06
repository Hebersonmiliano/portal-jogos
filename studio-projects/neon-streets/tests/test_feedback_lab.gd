extends SceneTree
const Lab = preload("res://scenes/combat_lab.tscn")
var checks := 0
var failures := 0

func _initialize() -> void:
	call_deferred("_run")

func check(value: bool, label_text: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + label_text)
	else:
		print("PASS: " + label_text)

func _run() -> void:
	var lab = Lab.instantiate()
	root.add_child(lab)
	await process_frame
	var fighter = lab.fighter
	fighter.set_physics_process(false)
	var enemies := get_nodes_in_group("lab_enemy")
	if enemies.size() != 3:
		quit(1)
		return
	for enemy in enemies:
		enemy.set_physics_process(false)
	var fb = lab.feedback
	check(fb.voices.size() == 4 and fb.light_sound != null and fb.heavy_sound != null, "bounded audio voices initialized")
	check(enemies[0].formation_slot == 0 and enemies[1].formation_slot == 1 and enemies[2].formation_slot == 2, "three distinct approach slots")
	fb.set_muted(true)
	fighter.impact.emit(Vector2(500, 370), 1, true)
	check(fb.shake_remaining > 0 and lab.impact_fx.bursts.size() == 1, "impact routed to shake and particles")
	fb.set_reduced(true)
	check(fb.camera.offset == Vector2.ZERO and lab.impact_fx.bursts.is_empty() and not lab.impact_fx.enabled, "reduction clears active effects")
	fighter.impact.emit(Vector2(500, 370), 1, true)
	check(fb.shake_remaining == 0 and lab.impact_fx.bursts.is_empty(), "reduction suppresses future visual effects")
	fb.set_reduced(false)
	fb.set_muted(false)
	fb.on_impact(Vector2.ZERO, 1, true)
	check(fb.voices[0].stream == fb.heavy_sound, "heavy impact routed to audio voice")
	fb.set_muted(true)
	var all_stopped := true
	for voice in fb.voices:
		if voice.playing:
			all_stopped = false
	check(all_stopped, "mute stops all voices")
	lab.queue_free()
	await process_frame
	print("M2 feedback integration: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
