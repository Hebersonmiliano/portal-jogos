extends SceneTree
const Art = preload("res://scripts/art/actor_art.gd")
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
	check(Art.HERO.get_size() == Vector2(1536, 1536) and Art.BRAWLER.get_size() == Vector2(1536, 1536), "atlas dimensions")
	check(Art.PIVOT == Vector2(96, 168), "fixed foot pivot")
	check(Art.region(0) == Rect2(0, 0, 192, 192) and Art.region(61) == Rect2(960, 1344, 192, 192), "first and last atlas region")
	check(Art.region(-1) == Art.region(0) and Art.region(62) == Art.region(61), "frame bounds")
	var hero := Art.HERO.get_image()
	var brawler := Art.BRAWLER.get_image()
	check(hero != null and brawler != null and hero.get_pixel(0, 0).a == 0 and brawler.get_pixel(0, 0).a == 0, "transparent backgrounds")
	var valid := true
	for texture_image in [hero, brawler]:
		for f in range(Art.COUNT):
			var cell: Image = texture_image.get_region(Rect2i(Art.region(f)))
			var used := cell.get_used_rect()
			if used.size.x < 10 or used.size.y < 10 or used.position.x < 0 or used.position.y < 0 or used.end.x > Art.CELL or used.end.y > Art.CELL:
				valid = false
	check(valid, "all 124 sprite cells contain visible artwork")
	check(hero.get_data() != brawler.get_data(), "distinct character art")
	check(hero.get_region(Rect2i(Art.region(4))).get_data() != hero.get_region(Rect2i(Art.region(8))).get_data(), "walk frames differ")
	check(Art.idle(40) == 0 and Art.walk(40) == 4, "loop timing")
	check(Art.attack(0, 0, 5, 3) == 15 and Art.attack(0, 5, 5, 3) == 16 and Art.attack(0, 8, 5, 3) == 17, "attack phases mapped")
	check(Art.attack(5, 8, 8, 6) == 31 and Art.getup(18) == 40 and Art.getup(1) == 42, "special and getup poses")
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
	check(fighter.visual_frame() < 4, "player uses idle frame")
	fighter.velocity = Vector2(100, 0)
	check(fighter.visual_frame() >= 4 and fighter.visual_frame() <= 11, "player walks using atlas")
	fighter.height = 20
	check(fighter.visual_frame() >= 12 and fighter.visual_frame() <= 14, "jump selects pose")
	fighter.height = 0
	fighter.combo.request()
	check(fighter.visual_frame() == 15, "combat startup pose")
	for i in range(5):
		fighter.combo.advance()
	check(fighter.visual_frame() == 16, "combat active pose")
	fighter.combo.cancel()
	fighter.recovery_state.start()
	check(fighter.visual_frame() == 39, "player knockdown pose")
	var enemy = enemies[0]
	enemy.windup = 20
	check(enemy.visual_frame() == 15, "enemy telegraph pose")
	enemy.windup = 0
	enemy.recovery = 39
	check(enemy.visual_frame() == 16, "enemy strike pose")
	enemy.throw_ticks = 12
	check(enemy.visual_frame() == 43, "enemy thrown pose")
	lab.queue_free()
	await process_frame
	print("M3 sprite atlas: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
