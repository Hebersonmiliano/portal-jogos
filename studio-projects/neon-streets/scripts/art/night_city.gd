extends Node2D
# Original procedural art; fixed seed and cached CanvasItem draw commands.
# No changes to combat collision, spawn coordinates or camera limits.
const WIDTH := 2400.0
const HEIGHT := 540.0
const FACTORS := [0.15, 0.35, 0.65]
var layers: Array[Node2D] = []
var camera: Camera2D

class Skyline extends Node2D:
	var band := 0
	func _draw() -> void:
		var rng := RandomNumberGenerator.new()
		rng.seed = 18073 + band * 101
		var palette := [Color("#161e3b"), Color("#202c49"), Color("#30354e")]
		var step := 60 + band * 32
		for i in range(44):
			var x := float(i * step - 100)
			var top := float(rng.randi_range(30 + band * 38, 160 + band * 20))
			var width := float(step - rng.randi_range(6, 15))
			draw_rect(Rect2(x, top, width, 330 - top), palette[band])
			draw_rect(Rect2(x + 2, top, width - 4, 3), Color("#3a4262"))
			if i % 4 == 0:
				draw_rect(Rect2(x + width * 0.6, top - 20, 2, 20), Color("#505876"))
				draw_rect(Rect2(x + width * 0.6 - 1, top - 22, 4, 3), Color("#da7196"))
			for y in range(int(top) + 12, 288, 19):
				for wx in range(8, int(width) - 6, 13):
					if rng.randf() > 0.54:
						var c := Color("#a98c72") if rng.randf() > 0.6 else Color("#485e7b")
						draw_rect(Rect2(x + wx, y, 5, 8), c)

class Street extends Node2D:
	func _draw() -> void:
		var rng := RandomNumberGenerator.new()
		rng.seed = 84920
		var neon := [Color("#e83ce8"), Color("#28b9ff"), Color("#ffb341"), Color("#59e5c6")]
		# Near facades and original abstract signage.
		for i in range(15):
			var x := float(i * 160)
			var c: Color = neon[i % neon.size()]
			draw_rect(Rect2(x, 150, 154, 180), Color("#151d2e"))
			draw_rect(Rect2(x + 3, 154, 148, 5), Color("#46516d"))
			draw_rect(Rect2(x + 7, 165, 140, 52), Color("#252b40"))
			for k in range(4):
				draw_rect(Rect2(x + 14 + k * 34, 173, 25, 34), Color("#141b2d"))
				draw_rect(Rect2(x + 18 + k * 34, 177, 17, 17), Color("#3b4e69"))
			draw_rect(Rect2(x + 9, 224, 136, 25), Color("#090f1e"))
			draw_rect(Rect2(x + 11, 226, 132, 21), c.darkened(0.68))
			draw_rect(Rect2(x + 14, 226, 126, 2), c)
			for k in range(7):
				draw_rect(Rect2(x + 22 + k * 15, 232, 9, 9), c.lightened(0.25))
			draw_rect(Rect2(x + 10, 259, 54, 66), Color("#101a2b"))
			draw_rect(Rect2(x + 69, 259, 76, 66), Color("#273a4c"))
			draw_rect(Rect2(x + 72, 262, 70, 60), Color("#182637"))
			for k in range(4):
				draw_rect(Rect2(x + 73, 267 + k * 14, 68, 2), Color("#394a61"))
			draw_rect(Rect2(x + 5, 325, 146, 5), Color("#4b5368"))
			if i % 3 == 1:
				draw_rect(Rect2(x + 122, 298, 19, 27), Color("#40505e"))
				draw_rect(Rect2(x + 119, 296, 25, 5), Color("#596774"))
		draw_rect(Rect2(0, 330, 2400, 20), Color("#4b4c62"))
		for i in range(60):
			draw_rect(Rect2(i * 40, 333, 1, 15), Color("#303648"))
		draw_rect(Rect2(0, 348, 2400, 4), Color("#8b8691"))
		draw_rect(Rect2(0, 352, 2400, 188), Color("#171d2c"))
		for y in range(352, 540, 4):
			var shade := float(y - 352) / 188.0
			draw_rect(Rect2(0, y, 2400, 4), Color("#242e43").lerp(Color("#111522"), shade))
		# Wet reflections broken into short horizontal marks, no shader dependency.
		for i in range(15):
			var cx := float(i * 160 + 80)
			var c: Color = neon[i % neon.size()]
			for j in range(34):
				var y := float(rng.randi_range(356, 522))
				var w := float(rng.randi_range(8, 50))
				var x := cx + rng.randf_range(-45.0, 45.0) - w * 0.5
				draw_rect(Rect2(x, y, w, rng.randi_range(1, 3)), Color(c, rng.randf_range(0.05, 0.19)))
		for i in range(220):
			var x := float(rng.randi_range(0, 2395))
			var y := float(rng.randi_range(354, 538))
			draw_rect(Rect2(x, y, rng.randi_range(2, 9), 1), Color("#3b4557"))
		for i in range(24):
			draw_rect(Rect2(i * 100 + 12, 484, 42, 3), Color("#716b6b"))
		draw_rect(Rect2(0, 530, 2400, 10), Color("#101624"))

static func layer_offset(camera_x: float, factor: float) -> float:
	return roundf(clampf(camera_x - 480.0, 0.0, 1440.0) * (1.0 - factor))

func _ready() -> void:
	z_index = -20
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	for i in range(FACTORS.size()):
		var skyline := Skyline.new()
		skyline.band = i
		add_child(skyline)
		layers.append(skyline)
	var street := Street.new()
	add_child(street)

func update_parallax(camera_x: float) -> void:
	for i in range(layers.size()):
		layers[i].position.x = layer_offset(camera_x, FACTORS[i])

func _process(_delta: float) -> void:
	if is_instance_valid(camera):
		update_parallax(camera.get_screen_center_position().x)

func _draw() -> void:
	for y in range(0, 330, 6):
		var t := float(y) / 330.0
		draw_rect(Rect2(0, y, WIDTH, 6), Color("#10172f").lerp(Color("#3a294b"), t))
	draw_rect(Rect2(0, 330, WIDTH, 210), Color("#171d2c"))
