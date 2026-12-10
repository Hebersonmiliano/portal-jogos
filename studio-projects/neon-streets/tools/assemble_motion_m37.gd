extends SceneTree
## Converte as duas folhas-fonte transparentes em células de 96 px para o jogo.
## Uso: godot --headless --path . --script res://tools/assemble_motion_m37.gd
const CELL := 96
const PIVOT := Vector2i(48, 84)
const SOURCE := "res://docs/art-source/"
const TARGET := "res://assets/characters/motion-m37.png"
# Pivôs X no espaço da célula-fonte, medidos na base do quadril nas corridas
# e no centro dos apoios nas poses de guarda e combate.
const FIRST_ANCHORS := [
	132, 130, 132, 134, 132, 131, 135, 133,
	128, 123, 129, 131, 128, 125, 124, 130,
	128, 130, 128, 132, 127, 128, 126, 130,
]
const SECOND_ANCHORS := [171, 175, 173, 181, 169, 178, 173, 185, 177, 202, 178, 191]
const FLIGHT_LIFT := {3: 3, 7: 3}

func _initialize() -> void:
	var first := Image.load_from_file(SOURCE + "motion-guard-run-m37.png")
	var second := Image.load_from_file(SOURCE + "motion-hero-attacks-m37.png")
	if first == null or second == null:
		push_error("As folhas-fonte M3.7 são necessárias.")
		quit(1)
		return
	var atlas := Image.create_empty(4 * CELL, 9 * CELL, false, Image.FORMAT_RGBA8)
	if not pack(first, 6, 0, atlas) or not pack(second, 3, 6, atlas):
		quit(1)
		return
	quit(0 if atlas.save_png(TARGET) == OK else 1)

func pack(sheet: Image, rows: int, start_row: int, atlas: Image) -> bool:
	var step := Vector2(float(sheet.get_width()) / 4.0, float(sheet.get_height()) / rows)
	for row in rows:
		for col in 4:
			var origin := Vector2i(roundi(col * step.x), roundi(row * step.y))
			var end := Vector2i(roundi((col + 1) * step.x), roundi((row + 1) * step.y))
			var pose := sheet.get_region(Rect2i(origin, end - origin))
			pose.convert(Image.FORMAT_RGBA8)
			# Remove a névoa residual do gerador e mantenha a borda de pixel opaca.
			for y in pose.get_height():
				for x in pose.get_width():
					var pixel := pose.get_pixel(x, y)
					pixel = Color(pixel.r, pixel.g, pixel.b, 1.0) if pixel.a >= 0.49 else Color(0, 0, 0, 0)
					pose.set_pixel(x, y, pixel)
			var used := pose.get_used_rect()
			if not used.has_area():
				push_error("Pose vazia em %d, %d" % [row, col])
				return false
			var index := row * 4 + col
			var anchor_x: int = FIRST_ANCHORS[index] if start_row == 0 else SECOND_ANCHORS[index]
			var lift: int = FLIGHT_LIFT.get(index, 0) if start_row == 0 else 0
			var scale_factor := 0.33 if start_row == 0 else 0.235
			pose = pose.get_region(used)
			pose.resize(roundi(used.size.x * scale_factor), roundi(used.size.y * scale_factor), Image.INTERPOLATE_NEAREST)
			var top_left := PIVOT - Vector2i(roundi((anchor_x - used.position.x) * scale_factor), pose.get_height() + lift)
			if not Rect2i(Vector2i.ZERO, Vector2i(CELL, CELL)).encloses(Rect2i(top_left, pose.get_size())):
				push_error("Pose fora da célula em %d, %d" % [row, col])
				return false
			var dest := Vector2i(col, start_row + row) * CELL + top_left
			atlas.blit_rect(pose, Rect2i(Vector2i.ZERO, pose.get_size()), dest)
	return true
