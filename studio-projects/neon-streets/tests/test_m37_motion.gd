extends SceneTree
const Art = preload("res://scripts/art/actor_art.gd")
const Combo = preload("res://scripts/combat/combo.gd")
var checks := 0
var failures := 0

func check(value: bool, message: String) -> void:
	checks += 1
	if value:
		print("PASS: " + message)
	else:
		failures += 1
		push_error("FAIL: " + message)

func _initialize() -> void:
	var atlas := Art.MOTION_ATLAS.get_image()
	check(atlas.get_size() == Vector2i(384, 864), "M3.7 atlas has 36 cells")
	var masks: Array[PackedByteArray] = []
	var all_unique := true
	var no_clipping := true
	var pivots := true
	for id in 36:
		var pose := atlas.get_region(Rect2i(Art.motion_region(id)))
		var rect := pose.get_used_rect()
		no_clipping = no_clipping and rect.position.x > 0 and rect.position.y > 0 and rect.end.x < 96 and rect.size.y >= 50
		var pivot_y := 81 if id in [3, 7] else 84
		pivots = pivots and rect.end.y == pivot_y
		var pixels := pose.get_data()
		all_unique = all_unique and not masks.has(pixels)
		masks.append(pixels)
	check(no_clipping, "all M3.7 frames have transparent margins")
	check(pivots, "grounded support line and two flight lifts aligned")
	check(all_unique, "every new source pose differs")
	check(Art.motion_cell(0, false) != Art.motion_cell(0, true), "guard atlases remain character-specific")
	check(Art.motion_cell(Art.RUN_FIRST, false) == 0 and Art.motion_cell(Art.RUN_LAST, false) == 7, "running renders the authored gait")
	check(Art.motion_cell(Art.RUN_FIRST, true) == -1 and Art.motion_cell(5, false) == -1, "existing brawler motion and walk retain their original atlas")
	check(Art.motion_cell(12, false) == -1 and Art.motion_cell(39, true) == -1, "airborne and down still use dedicated poses")
	var distinct_impacts := {}
	for attack_index in 4:
		var data: Dictionary = Combo.ATTACKS[attack_index]
		var startup := int(data.startup)
		var active := int(data.active)
		var recovery := int(data.recovery)
		var prepare := Art.motion_cell(Art.attack_detailed(attack_index, startup - 1, startup, active, recovery), false)
		var impact := Art.motion_cell(Art.attack_detailed(attack_index, startup, startup, active, recovery), false)
		var retract := Art.motion_cell(Art.attack_detailed(attack_index, startup + active, startup, active, recovery), false)
		var guard := Art.motion_cell(Art.attack_detailed(attack_index, startup + active + recovery - 1, startup, active, recovery), false)
		check(prepare >= 0 and impact >= 0 and retract >= 0 and guard >= 0 and [prepare, impact, retract, guard] == [impact - 1, impact, impact + 1, impact - 2], "phases render distinctly for hero attack %d" % attack_index)
		distinct_impacts[impact] = true
	check(distinct_impacts.size() == 4, "two punches, hook and kick have different impacts")
	check(Art.motion_cell(44, true) == 21 and Art.motion_cell(16, true) == 22 and Art.motion_cell(17, true) == 23, "brawler telegraph, impact and recoil use distinct poses")
	print("M3.7 motion art: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
