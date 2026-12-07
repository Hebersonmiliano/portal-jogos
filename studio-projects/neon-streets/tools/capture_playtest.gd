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
	# Second screenshot at a different camera position demonstrates real parallax.
	lab.fighter.position = Vector2(1650, 430)
	lab.stage_camera.position = Vector2(1650, 270)
	lab.stage_camera.reset_smoothing()
	lab.city.update_parallax(1650)
	lab.fighter.queue_redraw()
	for i in range(5):
		await process_frame
		await RenderingServer.frame_post_draw
	var second := root.get_texture().get_image()
	if second == null or second.save_png("res://builds/preview/gameplay-east.png") != OK:
		push_error("Second capture failed")
		quit(1)
		return
	if Art.WALK_ATLAS.get_image().save_png("res://builds/preview/walk-m36.png") != OK or City.SKYLINE.get_image().save_png("res://builds/preview/skyline-m36.png") != OK or City.APERTURE.get_image().save_png("res://builds/preview/aperture-m36.png") != OK:
		push_error("M3.6 atlas export failed")
		quit(1)
		return
	lab.fighter.position = Vector2(220,430)
	lab.stage_camera.position = Vector2(480,270)
	lab.stage_camera.reset_smoothing()
	lab.fighter.velocity = Vector2(150,0)
	lab.fighter.gait_phase = 0.0
	lab.fighter.queue_redraw()
	for i in range(3):
		await process_frame
		await RenderingServer.frame_post_draw
	if root.get_texture().get_image().save_png("res://builds/preview/walk-gameplay.png") != OK:
		push_error("Walk preview failed")
		quit(1)
		return
	print("Rendered gameplay and M3.6 walk/depth art saved")
	lab.queue_free()
	await process_frame
	quit(0)
