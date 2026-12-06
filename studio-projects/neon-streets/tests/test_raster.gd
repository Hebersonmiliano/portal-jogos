extends SceneTree
const Art = preload("res://scripts/art/actor_art.gd")
var checks := 0
var failures := 0
func check(value: bool, label_text: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + label_text)
	else:
		print("PASS: " + label_text)

func _initialize() -> void:
	var im := Art.RASTER.get_image()
	check(im.get_size() == Vector2i(384,192), "raster atlas dimensions")
	check(im.get_pixel(0,0).a == 0, "true transparency")
	var valid := true
	var margins := true
	var floor_line := true
	for i in range(8):
		var cell := im.get_region(Rect2i(Art.raster_region(i)))
		var used := cell.get_used_rect()
		if used.size.x < 20 or used.size.y < 40:
			valid = false
		if used.position.x < 1 or used.position.y < 1 or used.end.x >= 96 or used.end.y >= 96:
			margins = false
		if absi(used.end.y - 84) > 1:
			floor_line = false
	check(valid, "all eight raster poses populated")
	check(margins, "transparent cell perimeter")
	check(floor_line, "consistent ground baseline")
	check(Art.raster_frame(0,false) == 0 and Art.raster_frame(0,true) == 4, "distinct guards")
	check(Art.raster_frame(5,false) == 1 and Art.raster_frame(5,true) == 5, "walk pose selected")
	check(Art.raster_frame(16,false) == 2 and Art.raster_frame(25,false) == 3 and Art.raster_frame(16,true) == 6, "attack active poses")
	check(Art.raster_frame(37,true) == 7, "enemy recoil pose")
	check(Art.raster_frame(39,false) == -1 and Art.raster_frame(31,false) == -1 and Art.raster_frame(43,true) == -1, "unsupported pose fallback")
	print("M3 raster: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
