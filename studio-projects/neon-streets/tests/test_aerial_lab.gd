extends SceneTree
const Lab = preload("res://scenes/combat_lab.tscn")
var failures := 0
var checks := 0
func _initialize() -> void:
	call_deferred("_run")

func check(condition: bool, label_text: String) -> void:
	checks += 1
	if not condition:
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
	for enemy in enemies:
		enemy.set_physics_process(false)
		enemy.position = Vector2(1000, 430)
	var victim = enemies[0]
	victim.position = fighter.position + Vector2(70, 0)
	fighter.height = 35.0
	fighter.vertical_speed = 20.0
	fighter.combo.request_aerial()
	var start_x: float = fighter.position.x
	# CharacterBody2D uses idle delta for movement outside a physics frame.
	for i in range(4):
		await physics_frame
		fighter._physics_process(fighter.get_physics_process_delta_time())
	check(fighter.position.x > start_x and fighter.height > 0, "aerial advances without suspending gravity")
	check(victim.health.current == 18, "live aerial damage")
	check(lab.impact_fx.bursts.size() == 1, "impact signal creates effect")
	fighter.hitstop_ticks = 0
	fighter.height = 1.0
	fighter.vertical_speed = -200.0
	await physics_frame
	fighter._physics_process(fighter.get_physics_process_delta_time())
	check(fighter.height == 0.0 and not fighter.combo.busy(), "landing cancels aerial")
	lab.queue_free()
	await process_frame
	print("M2 aerial integration: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
