extends SceneTree
const Art = preload("res://scripts/art/actor_art.gd")
const City = preload("res://scripts/art/night_city.gd")
const Lab = preload("res://scenes/combat_lab.tscn")
var checks := 0
var failures := 0
func check(value: bool, msg: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + msg)
	else:
		print("PASS: " + msg)
func _initialize() -> void:
	call_deferred("_run")
func _run() -> void:
	var atlas := Art.WALK_ATLAS.get_image()
	check(atlas.get_size() == Vector2i(384,384), "walk atlas dimensions")
	var valid := true
	var aligned := true
	var unique := true
	for enemy in [false,true]:
		var cells: Array[PackedByteArray] = []
		for frame in range(4,12):
			var cell := atlas.get_region(Rect2i(Art.walk_region(frame,enemy)))
			var used := cell.get_used_rect()
			valid = valid and used.position.x > 0 and used.position.y > 0 and used.end.x < 96 and used.end.y < 96 and used.size.y > 45
			aligned = aligned and absi(used.end.y - 84) <= 1
			var data := cell.get_data()
			unique = unique and not cells.has(data)
			cells.append(data)
	check(valid, "all sixteen walk poses have transparent margins")
	check(aligned, "aligned ground baseline")
	check(unique, "eight distinct walk images for each actor")
	check(Art.walk_region(4,false) != Art.walk_region(4,true), "separate hero and thug sequences")
	check(Art.gait_frame(0.0) == 4 and Art.gait_frame(0.875) == 11 and Art.gait_frame(1.0) == 4, "gait wraps continuously")
	check(is_equal_approx(Art.gait_advance(0.0,Vector2(12,0),96.0),0.125), "horizontal step follows distance")
	check(is_equal_approx(Art.gait_advance(0.0,Vector2(0,7.2),96.0),0.125), "depth movement normalized")
	check(is_equal_approx(Art.gait_advance(0.5,Vector2.ZERO,96.0),0.5), "no travel no gait advance")
	check(Art.gait_frame(Art.gait_advance(0.875,Vector2(12,0),96.0)) == 4, "step at cycle boundary")
	check(City.SKYLINE.get_size() == Vector2(1200,90), "independent skyline texture")
	check(City.APERTURE.get_size() == Vector2(1200,270), "aperture matches street")
	var mask := City.APERTURE.get_image()
	check(mask.get_pixel(0,0).r < 0.05 and mask.get_pixel(500,10).r > 0.9 and mask.get_pixel(500,200).r < 0.05, "mask protects facade and ground")
	var lab = Lab.instantiate()
	root.add_child(lab)
	await process_frame
	lab.fighter.set_physics_process(false)
	lab.fighter.velocity = Vector2(150,0)
	lab.fighter.gait_phase = 0.5
	check(lab.fighter.visual_frame() == 8, "hero gait drives rendered state")
	var enemies := get_nodes_in_group("lab_enemy")
	for e in enemies:
		e.set_physics_process(false)
	var b = enemies[0]
	b.art_moving = true
	b.gait_phase = 0.75
	b.windup = 0
	b.recovery = 0
	b.stun = 0
	check(b.visual_frame() == 10, "enemy gait drives rendered state")
	check(lab.city.depth_material.get_shader_parameter("skyline") == City.SKYLINE and lab.city.depth_material.get_shader_parameter("aperture") == City.APERTURE, "actual separate textures bound")
	lab.queue_free()
	await process_frame
	print("M3.6 gait and depth: ",checks," conditions; failures: ",failures)
	quit(1 if failures else 0)
