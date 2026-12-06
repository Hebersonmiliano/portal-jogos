extends Node2D
# Original procedural art; fixed seed and cached CanvasItem draw commands.
# No changes to combat collision, spawn coordinates or camera limits.
const CITY_TEXTURE = preload("res://assets/stages/neon-street-m34.png")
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
		# Single authored strip, no seams or repeated storefronts.
		draw_texture_rect(CITY_TEXTURE, Rect2(0, 0, WIDTH, HEIGHT), false)

static func layer_offset(camera_x: float, factor: float) -> float:
	return roundf(clampf(camera_x - 480.0, 0.0, 1440.0) * (1.0 - factor))

func _ready() -> void:
	z_index = -20
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	for i in range(FACTORS.size()):
		var skyline := Skyline.new()
		skyline.band = i
		skyline.hide() # Raster strip is opaque; retain old geometry for future separated layers.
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
