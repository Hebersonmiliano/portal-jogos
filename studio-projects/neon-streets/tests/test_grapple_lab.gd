extends SceneTree
const Lab = preload("res://scenes/combat_lab.tscn")
var failures := 0
var checks := 0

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
		enemy.position = fighter.position + Vector2(200, 0)
	var victim = enemies[0]
	victim.position = fighter.position + Vector2(35, 0)
	enemies[1].position = fighter.position + Vector2(40, 0)
	victim._physics_process(1.0 / 60.0)
	check(lab.coordinator.count() == 1, "enemy holds attack reservation")
	check(fighter.try_grab() and fighter.grapple.target() == victim, "nearest eligible target selected")
	check(victim.held_by == fighter and lab.coordinator.count() == 0 and victim.windup == 0, "grab interrupts attack and releases slot")
	var hold_position: Vector2 = victim.position
	victim._physics_process(1.0 / 60.0)
	check(victim.position == hold_position and victim.windup == 0, "held enemy AI suspended")
	check(not fighter.try_grab(), "second grab rejected")
	check(fighter.throw_grabbed() and fighter.grapple.target() == null and victim.throw_ticks == 24, "throw releases hold and launches")
	var start_x: float = victim.position.x
	for i in range(12):
		victim._physics_process(1.0 / 60.0)
	check(victim.position.x > start_x and victim.throw_height > 40.0 and victim.health.current == 40, "throw travels with arc before damage")
	for i in range(12):
		victim._physics_process(1.0 / 60.0)
	check(victim.throw_ticks == 0 and victim.throw_height == 0.0 and victim.health.current == 12, "landing applies damage exactly once")
	victim._physics_process(1.0 / 60.0)
	check(victim.health.current == 12, "landing damage not repeated")
	fighter.grapple_recovery = 0
	enemies[1].position = fighter.position + Vector2(30, 0)
	check(fighter.try_grab(), "second target can be grabbed after recovery")
	fighter.receive_hit(8, -1)
	check(fighter.grapple.target() == null and enemies[1].held_by == null, "player damage releases held enemy")
	fighter.stun_ticks = 0
	enemies[1].position = fighter.position + Vector2(30, 0)
	check(fighter.try_grab(), "grab after stun")
	fighter.grapple.remaining = 1
	fighter._physics_process(1.0 / 60.0)
	check(fighter.grapple.target() == null and enemies[1].held_by == null, "timeout releases held enemy")
	lab.queue_free()
	await process_frame
	print("M2 grapple integration: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
