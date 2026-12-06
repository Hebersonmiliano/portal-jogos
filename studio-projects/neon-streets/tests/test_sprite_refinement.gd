extends SceneTree
const Art = preload("res://scripts/art/actor_art.gd")
var checks := 0
var failures := 0

func check(value: bool, message: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + message)
	else:
		print("PASS: " + message)

func _initialize() -> void:
	var hero := Art.HERO.get_image()
	var enemy := Art.BRAWLER.get_image()
	var h := hero.get_region(Rect2i(Art.region(0)))
	var e := enemy.get_region(Rect2i(Art.region(0)))
	var different := 0
	var occupied := 0
	for y in range(Art.CELL):
		for x in range(Art.CELL):
			var a := h.get_pixel(x, y).a > 0.5
			var b := e.get_pixel(x, y).a > 0.5
			if a or b:
				occupied += 1
			if a != b:
				different += 1
	check(occupied > 0 and float(different) / float(maxi(1, occupied)) > 0.08, "silhouettes differ beyond recolor")
	var margins_ok := true
	var frames_unique := true
	for im in [hero, enemy]:
		for f in range(Art.COUNT):
			var cell: Image = im.get_region(Rect2i(Art.region(f)))
			var used := cell.get_used_rect()
			if used.position.x < 1 or used.position.y < 1 or used.end.x >= Art.CELL or used.end.y >= Art.CELL:
				margins_ok = false
		for attack in range(6):
			for phase in range(3):
				if im.get_region(Rect2i(Art.region(15 + attack * 3 + phase))).get_data() == im.get_region(Rect2i(Art.region(44 + attack * 3 + phase))).get_data():
					frames_unique = false
	check(margins_ok, "every occupied cell has transparent perimeter")
	check(frames_unique, "36 transitional poses differ from keyframes")
	check(hero.get_region(Rect2i(Art.region(16))).get_data() != hero.get_region(Rect2i(Art.region(19))).get_data(), "alternating punches distinct")
	check(hero.get_region(Rect2i(Art.region(25))).get_data() != hero.get_region(Rect2i(Art.region(28))).get_data(), "ground kick and flying kick distinct")
	check(Art.attack_detailed(0, 0, 5, 3, 10) == 15 and Art.attack_detailed(0, 3, 5, 3, 10) == 44, "anticipation phase")
	check(Art.attack_detailed(0, 5, 5, 3, 10) == 16 and Art.attack_detailed(0, 6, 5, 3, 10) == 45, "active phase starts at unchanged tick")
	check(Art.attack_detailed(0, 8, 5, 3, 10) == 17 and Art.attack_detailed(0, 13, 5, 3, 10) == 46, "recovery phase")
	check(Art.attack_detailed(5, 37, 8, 6, 24) == 61, "last transition index")
	print("M3 sprite refinement: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
