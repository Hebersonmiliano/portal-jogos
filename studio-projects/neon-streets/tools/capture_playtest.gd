extends SceneTree
const Lab = preload("res://scenes/combat_lab.tscn")
const Art = preload("res://scripts/art/actor_art.gd")
const City = preload("res://scripts/art/night_city.gd")

func _initialize() -> void:
	call_deferred("_run")

func _run() -> void:
	root.size = Vector2i(960, 540)
	var lab = Lab.instantiate()
	root.add_child(lab)
	lab.fighter.set_physics_process(false)
	lab.fighter.position = Vector2(220, 430)
	var enemies := get_nodes_in_group("lab_enemy")
	for enemy in enemies:
		enemy.set_physics_process(false)
	for i in range(5):
		await process_frame
		await RenderingServer.frame_post_draw
	var shot := root.get_texture().get_image()
	if shot == null or shot.get_width() < 960 or shot.get_height() < 540:
		push_error("Screenshot failed")
		quit(1)
		return
	if shot.save_png("res://builds/preview/gameplay.png") != OK or Art.HERO.get_image().save_png("res://builds/preview/hero-atlas.png") != OK or Art.BRAWLER.get_image().save_png("res://builds/preview/brawler-atlas.png") != OK:
		push_error("PNG write failed")
		quit(1)
		return
	if Art.RASTER.get_image().save_png("res://builds/preview/raster-preview.png") != OK:
		push_error("Raster atlas write failed")
		quit(1)
		return
	if Art.PRODUCTION.get_image().save_png("res://builds/preview/raster-m34.png") != OK or City.CITY_TEXTURE.get_image().save_png("res://builds/preview/neon-street-m34.png") != OK:
		push_error("Production art export failed")
		quit(1)
		return
	print("Rendered gameplay and M3.4 production art saved")
	lab.queue_free()
	await process_frame
	quit(0)
