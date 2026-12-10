extends SceneTree
const Lab = preload("res://scenes/combat_lab.tscn")
const Art = preload("res://scripts/art/actor_art.gd")
const City = preload("res://scripts/art/night_city.gd")
const OUTPUT := "res://builds/preview/"
const TILE := Vector2i(160, 148)
const COLS := 8
const ROWS := 4

func _initialize() -> void:
	call_deferred("_run")

func _run() -> void:
	root.size = Vector2i(960, 540)
	var lab = Lab.instantiate()
	root.add_child(lab)
	for rival in get_nodes_in_group("lab_enemy"):
		rival.set_physics_process(false)
		rival.position.x += 1200.0
	var sheet := Image.create_empty(TILE.x * COLS, TILE.y * ROWS, false, Image.FORMAT_RGB8)
	var trace := FileAccess.open(OUTPUT + "motion-trace.csv", FileAccess.WRITE)
	if trace == null:
		push_error("Could not open motion trace.")
		quit(1)
		return
	trace.store_line("sample,input,frame,atlas_cell,x")
	await frame()
	for i in range(COLS * ROWS):
		var label := "guard"
		if i >= 4 and i < 24:
			Input.action_press("move_right")
			label = "walk"
		if i >= 12 and i < 24:
			Input.action_press("run")
			label = "run"
		if i >= 24:
			Input.action_release("move_right")
			Input.action_release("run")
			label = "attack"
		if i == 24:
			Input.action_press("attack")
		for tick in (6 if i < 24 else 3):
			await physics_frame
		if i == 24:
			Input.action_release("attack")
		await frame()
		var image := root.get_texture().get_image()
		image.convert(Image.FORMAT_RGB8)
		var center := Vector2i(lab.fighter.get_global_transform_with_canvas().origin)
		var top_left := center - Vector2i(TILE.x >> 1, TILE.y - 8)
		var visual: int = lab.fighter.visual_frame()
		sheet.blit_rect(image, Rect2i(top_left, TILE), Vector2i(i % COLS, floori(float(i) / COLS)) * TILE)
		trace.store_line("%d,%s,%d,%d,%.1f" % [i, label, visual, Art.motion_cell(visual, false), lab.fighter.position.x])
	trace.close()
	var status := sheet.save_png(OUTPUT + "motion-sequence.png")
	if status == OK:
		status = Art.MOTION_ATLAS.get_image().save_png(OUTPUT + "motion-m37.png")
	if status == OK:
		status = City.MIDGROUND.get_image().save_png(OUTPUT + "midground-m37.png")
	lab.queue_free()
	await process_frame
	if status != OK:
		push_error("Could not save motion capture.")
	quit(0 if status == OK else 1)

func frame() -> void:
	await process_frame
	await RenderingServer.frame_post_draw
