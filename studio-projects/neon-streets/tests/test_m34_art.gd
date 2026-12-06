extends SceneTree
const Art = preload("res://scripts/art/actor_art.gd")
const City = preload("res://scripts/art/night_city.gd")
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
	var im := Art.PRODUCTION.get_image()
	check(im.get_size() == Vector2i(384,384), "production atlas dimensions")
	var populated := true
	var margins := true
	var aligned := true
	for i in range(16):
		var cell := im.get_region(Rect2i(Art.production_region(i)))
		var used := cell.get_used_rect()
		if used.size.x < 20 or used.size.y < 16:
			populated = false
		if used.position.x < 1 or used.position.y < 1 or used.end.x >= 96 or used.end.y >= 96:
			margins = false
		if absi(used.end.y - 84) > 1:
			aligned = false
	check(populated, "all 16 poses populated")
	check(margins, "transparent cell perimeters")
	check(aligned, "aligned foot and ground baseline")
	var complete := true
	for f in range(Art.COUNT):
		for enemy in [false,true]:
			var pose := Art.production_frame(f,enemy)
			if pose < 0 or pose > 15:
				complete = false
	check(complete, "124 state entries resolve to raster poses")
	check(Art.production_frame(39,false) == 10 and Art.production_frame(39,true) == 14, "distinct ground poses")
	check(Art.production_frame(40,false) == 11 and Art.production_frame(40,true) == 15, "getup poses")
	check(Art.production_frame(12,false) == 8 and Art.production_frame(37,false) == 9, "jump and hit poses")
	check(Art.production_frame(16,false) == 2 and Art.production_frame(25,false) == 3 and Art.production_frame(16,true) == 6, "attack mapping")
	check(City.CITY_TEXTURE.get_size() == Vector2(1200,270), "city texture dimensions")
	check(City.WIDTH == 2400 and City.HEIGHT == 540, "world dimensions unchanged")
	print("M3.4 production art: ",checks," conditions; failures: ",failures)
	quit(1 if failures else 0)
