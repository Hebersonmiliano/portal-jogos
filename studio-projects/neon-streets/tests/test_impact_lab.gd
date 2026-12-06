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
	var lab := Lab.instantiate()
	root.add_child(lab)
	await process_frame
	var fighter = lab.get("fighter")
	var enemies := get_nodes_in_group("lab_enemy")
	if fighter == null or enemies.size() != 3:
		push_error("Missing combat actors")
		quit(1)
		return
	fighter.set_physics_process(false)
	for enemy in enemies:
		enemy.set_physics_process(false)
		enemy.position = fighter.position + Vector2(40, 0)
		enemy._physics_process(1.0 / 60.0)
	check(lab.coordinator.count() == 2 and enemies[2].windup == 0, "live attack cap")
	enemies[0].receive_hit(1, 1)
	check(lab.coordinator.count() == 1 and enemies[0].windup == 0, "damage releases attack slot")
	enemies[2]._physics_process(1.0 / 60.0)
	check(lab.coordinator.count() == 2 and enemies[2].windup == 22, "waiting enemy acquires slot")
	enemies[1].receive_hit(100, 1)
	check(lab.coordinator.count() == 1, "defeat releases attack slot")
	enemies[0].position = fighter.position + Vector2(40, 0)
	enemies[2].position = fighter.position + Vector2(200, 0)
	fighter.combo.request()
	for i in range(5):
		fighter._physics_process(1.0 / 60.0)
	check(fighter.hitstop_ticks == 3 and enemies[0].health.current == 29, "impact triggers hitstop and damage")
	for i in range(3):
		fighter._physics_process(1.0 / 60.0)
	check(fighter.combo.tick == 5 and fighter.hitstop_ticks == 0, "three ticks freeze attack timeline")
	fighter._physics_process(1.0 / 60.0)
	check(fighter.combo.tick == 6 and enemies[0].health.current == 29, "resume without repeated damage")
	lab.queue_free()
	await process_frame
	print("M2 impact integration: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
