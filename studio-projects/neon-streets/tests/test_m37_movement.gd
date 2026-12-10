extends SceneTree
const Lab = preload("res://scenes/combat_lab.tscn")
const Art = preload("res://scripts/art/actor_art.gd")

var checks := 0
var failures := 0

func check(ok: bool, description: String) -> void:
	checks += 1
	if ok:
		print("PASS: ", description)
	else:
		failures += 1
		push_error("FAIL: " + description)

func _initialize() -> void:
	call_deferred("_run")

func _run() -> void:
	var lab := Lab.instantiate()
	root.add_child(lab)
	await process_frame
	var fighter = lab.fighter
	for enemy in get_nodes_in_group("lab_enemy"):
		enemy.set_physics_process(false)

	var events := InputMap.action_get_events("run")
	check(events.size() == 2 and events[0].physical_keycode == KEY_SHIFT and events[1].button_index == JOY_BUTTON_LEFT_STICK, "Shift and L3 registered")

	Input.action_press("move_right")
	for tick in range(15):
		await physics_frame
	check(is_equal_approx(fighter.velocity.x, 150.0) and fighter.visual_frame() in range(4, 12), "walk uses 150 and authored step")
	Input.action_press("run")
	var entered := false
	var left_at_support := false
	var phase_advances := true
	var contact_only := true
	var previous_phase: float = fighter.gait_phase
	for tick in range(35):
		await physics_frame
		var phase: float = fighter.gait_phase
		phase_advances = phase_advances and fposmod(phase - previous_phase, 1.0) > 0.0 and fposmod(phase - previous_phase, 1.0) < 0.05
		if fighter.gait_running and not entered:
			contact_only = fighter.support_phase(phase) != fighter.support_phase(previous_phase)
			entered = true
		previous_phase = phase
	check(entered and contact_only and phase_advances and is_equal_approx(fighter.velocity.x, 225.0) and fighter.visual_frame() in range(Art.RUN_FIRST, Art.RUN_LAST + 1), "run accelerates and switches atlas at contact without resetting phase")

	Input.action_release("run")
	for tick in range(35):
		await physics_frame
		var phase: float = fighter.gait_phase
		if not fighter.gait_running and not left_at_support:
			left_at_support = fighter.support_phase(phase) != fighter.support_phase(previous_phase)
		previous_phase = phase
	check(left_at_support and is_equal_approx(fighter.velocity.x, 150.0), "walk resumes at contact after run release")

	fighter.position = Vector2(2360, fighter.position.y)
	Input.action_press("run")
	await physics_frame
	var stationary_phase: float = fighter.gait_phase
	for tick in range(12):
		await physics_frame
	check(fighter.velocity.is_zero_approx() and fighter.gait_phase == stationary_phase and fighter.visual_frame() in range(0, 4), "holding run into boundary settles to guard with stationary phase")
	check(is_zero_approx(fighter.run_blend), "blocked motion stores no run momentum")

	Input.action_release("move_right")
	Input.action_press("move_left")
	for tick in range(2):
		await physics_frame
	check(fighter.facing == -1.0 and fighter.position.x < 2360.0 and fighter.velocity.x < -150.0 and fighter.velocity.x > -175.0 and not fighter.gait_running, "reverse out of boundary starts from a walking support")
	for tick in range(34):
		await physics_frame
	check(fighter.gait_running, "reverse movement reaches running pose")

	Input.action_release("move_left")
	Input.action_press("move_right")
	for tick in range(2):
		await physics_frame
	check(fighter.facing == 1.0 and fighter.velocity.x > 150.0 and fighter.velocity.x < 175.0 and not fighter.gait_running, "direct reversal turns from a walking support and ramps again")
	fighter.position = Vector2(700, 430)
	for tick in range(34):
		await physics_frame
	Input.action_press("attack")
	await physics_frame
	await physics_frame
	Input.action_release("attack")
	var attack_origin: Vector2 = fighter.position
	check(fighter.combo.busy() and fighter.velocity.is_zero_approx() and is_zero_approx(fighter.run_blend), "run enters attack with no planar carryover")
	check(fighter.visual_frame() == 15 or fighter.visual_frame() == 44, "attack starts in anticipation phase")
	for tick in range(4):
		await physics_frame
	check(fighter.position == attack_origin and fighter.combo.active(), "active attack keeps origin and uses original timeline")
	var strike_tick: int = fighter.combo.tick
	fighter.hitstop_ticks = 3
	for tick in range(3):
		await physics_frame
	check(fighter.combo.tick == strike_tick and fighter.position == attack_origin, "hitstop freezes attack timeline and phase")
	Input.action_release("run")
	for tick in range(24):
		await physics_frame
	check(not fighter.combo.busy() and fighter.velocity.x > 149.99 and fighter.visual_frame() in range(4, 12), "direction held through attack returns to walk")
	Input.action_release("move_right")

	lab.queue_free()
	await process_frame
	print("M3.7 movement integration: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
