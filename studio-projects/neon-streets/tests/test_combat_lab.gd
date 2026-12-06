extends SceneTree
const Lab = preload("res://scenes/combat_lab.tscn")
var failures := 0
var checks := 0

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
	var lab := Lab.instantiate()
	root.add_child(lab)
	await process_frame
	var fighter = lab.get("fighter")
	var enemies := get_nodes_in_group("lab_enemy")
	check(enemies.size() == 3 and lab.get("remaining") == 3, "three enemies spawn")
	if enemies.size() != 3 or fighter == null:
		quit(1)
		return
	for enemy in enemies:
		enemy.set_physics_process(false)
	var target = enemies[0]
	target.position = fighter.position + Vector2(35, 0)
	fighter.combo.request()
	for i in range(12):
		await physics_frame
	check(target.health.current == 30, "live swing damages once")
	fighter.receive_hit(8, -1)
	check(fighter.health.current == 92 and not fighter.combo.busy(), "damage interrupts fighter")
	for enemy in enemies:
		enemy.receive_hit(100, 1)
	await process_frame
	check(lab.get("remaining") == 0 and lab.get("score") == 300, "defeat and score counted")
	check(get_nodes_in_group("lab_enemy").is_empty(), "defeated enemies removed")
	lab.queue_free()
	await process_frame
	print("M2 integration: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
