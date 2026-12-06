extends SceneTree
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
	enemies[0].position = fighter.position + Vector2(70, 0)
	enemies[1].position = fighter.position + Vector2(-70, 0)
	enemies[2].position = fighter.position + Vector2(200, 0)
	check(fighter.try_special() and fighter.energy.current == 50, "live special spends energy")
	check(not fighter.try_special() and fighter.energy.current == 50, "active special cannot spend twice")
	for i in range(8):
		fighter._physics_process(1.0 / 60.0)
	check(enemies[0].health.current == 10 and enemies[1].health.current == 10 and enemies[2].health.current == 40, "special hits both sides only in range")
	check(enemies[0].recovery_state.down == 30 and not enemies[0].can_be_grabbed(), "special knocks down enemy")
	check(fighter.energy.current == 50, "special does not refund energy")
	enemies[0].receive_hit(8, 1)
	check(enemies[0].health.current == 10, "downed enemy protected")
	for i in range(48):
		enemies[0]._physics_process(1.0 / 60.0)
	check(not enemies[0].recovery_state.locked() and enemies[0].recovery_state.protected(), "enemy gets up safely")
	for i in range(24):
		enemies[0]._physics_process(1.0 / 60.0)
	check(not enemies[0].recovery_state.protected(), "enemy protection expires")
	fighter.receive_hit(20, -1)
	check(fighter.health.current == 80 and fighter.recovery_state.locked() and not fighter.combo.busy(), "heavy damage knocks down player")
	fighter.receive_hit(8, 1)
	check(fighter.health.current == 80 and not fighter.try_special(), "player protected and special locked")
	for i in range(48):
		fighter._physics_process(1.0 / 60.0)
	check(not fighter.recovery_state.locked() and fighter.recovery_state.protected(), "player stands and remains protected")
	for i in range(24):
		fighter._physics_process(1.0 / 60.0)
	fighter.receive_hit(8, 1)
	check(fighter.health.current == 72, "player vulnerability returns")
	lab.queue_free()
	await process_frame
	print("M2 special integration: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
