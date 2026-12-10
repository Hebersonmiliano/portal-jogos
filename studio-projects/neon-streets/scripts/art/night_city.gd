extends Node2D
# Independent skyline and rooftops composited behind the fixed street.
# A masked aperture avoids moving storefronts, lamps, sidewalk or collision coordinates.
const CITY_TEXTURE = preload("res://assets/stages/neon-street-m34.png")
const SKYLINE = preload("res://assets/stages/skyline-m36.png")
const MIDGROUND = preload("res://assets/stages/midground-m37.png")
const APERTURE = preload("res://assets/stages/aperture-m36.png")
const WIDTH := 2400.0
const HEIGHT := 540.0
const CAMERA_WEST := 480.0
const CAMERA_EAST := 1920.0
const SOURCE_PIXEL := 2.0
const SKY_TRAVEL := 48.0
const MIDGROUND_TRAVEL := 26.0
const LAMP_X := [90.0, 520.0, 1320.0, 2290.0]
const FACTORS := [0.15, 0.35, 0.65]
const DEPTH_SHADER = preload("res://scripts/art/city_depth.gdshader")
var layers: Array[Node2D] = []
var camera: Camera2D
var depth_material: ShaderMaterial
var reduced := false
var last_camera_x := -1.0
var last_depth_shift := Vector2(-1.0, -1.0)

class DepthBand extends Node2D:
	var band := 0
	# Layer coordinates retained as inspectable parallax anchors.

class Street extends Node2D:
	func _draw() -> void:
		draw_texture_rect(CITY_TEXTURE, Rect2(0, 0, WIDTH, HEIGHT), false)

static func layer_offset(camera_x: float, factor: float) -> float:
	return roundf(clampf(camera_x - CAMERA_WEST, 0.0, CAMERA_EAST - CAMERA_WEST) * (1.0 - factor))

static func skyline_shift(camera_x: float) -> float:
	return _depth_shift(camera_x, SKY_TRAVEL)

static func midground_shift(camera_x: float) -> float:
	return _depth_shift(camera_x, MIDGROUND_TRAVEL)

static func _depth_shift(camera_x: float, travel: float) -> float:
	# The panorama is displayed at 2x. Sample both depth planes in whole texels.
	var progress := clampf(inverse_lerp(CAMERA_WEST, CAMERA_EAST, camera_x), 0.0, 1.0)
	return roundf(progress * travel / SOURCE_PIXEL) * SOURCE_PIXEL

static func light_tint(world_x: float) -> Color:
	# Approximate the fixed practical lamps in the original street composition.
	var warm := 0.0
	for lamp in LAMP_X:
		warm = maxf(warm, 1.0 - absf(world_x - lamp) / 170.0)
	return Color(0.92, 0.96, 1.08).lerp(Color(1.12, 1.03, 0.88), warm * 0.8)

func _ready() -> void:
	z_index = -20
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	for i in range(FACTORS.size()):
		var band := DepthBand.new()
		band.band = i
		add_child(band)
		layers.append(band)
	var street := Street.new()
	depth_material = ShaderMaterial.new()
	depth_material.shader = DEPTH_SHADER
	depth_material.set_shader_parameter("skyline", SKYLINE)
	depth_material.set_shader_parameter("midground", MIDGROUND)
	depth_material.set_shader_parameter("aperture", APERTURE)
	street.material = depth_material
	add_child(street)
	update_parallax(CAMERA_WEST)

func set_reduced(value: bool) -> void:
	reduced = value
	if depth_material != null:
		depth_material.set_shader_parameter("reduced", value)

func update_parallax(camera_x: float) -> void:
	var snapped := roundf(clampf(camera_x, CAMERA_WEST, CAMERA_EAST))
	if snapped == last_camera_x:
		return
	last_camera_x = snapped
	for i in range(layers.size()):
		layers[i].position.x = layer_offset(snapped, FACTORS[i])
	if depth_material == null:
		return
	var shift := Vector2(skyline_shift(snapped), midground_shift(snapped)) / WIDTH
	if shift.x != last_depth_shift.x:
		depth_material.set_shader_parameter("sky_shift", shift.x)
	if shift.y != last_depth_shift.y:
		depth_material.set_shader_parameter("midground_shift", shift.y)
	last_depth_shift = shift

func _process(_delta: float) -> void:
	if is_instance_valid(camera):
		update_parallax(camera.get_screen_center_position().x)
