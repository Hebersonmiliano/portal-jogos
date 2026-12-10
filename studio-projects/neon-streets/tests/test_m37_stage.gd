extends SceneTree

const City = preload("res://scripts/art/night_city.gd")
const Lab = preload("res://scenes/combat_lab.tscn")
var checks := 0
var failures := 0

func _initialize() -> void:
	call_deferred("_run")

func check(value: bool, label: String) -> void:
	checks += 1
	if value:
		print("PASS: " + label)
	else:
		failures += 1
		push_error("FAIL: " + label)

func _run() -> void:
	var roofs := City.MIDGROUND.get_image()
	check(roofs.get_size() == Vector2i(1200, 90), "midground fits the skyline strip")
	check(roofs.get_pixel(500, 8).a == 0.0 and roofs.get_pixel(500, 43).a == 1.0,
		"rooftop alpha reveals sky around its water tank silhouette")
	var aperture := City.APERTURE.get_image()
	check(aperture.get_pixel(500, 43).r == 1.0 and aperture.get_pixel(650, 43).r == 0.0,
		"fixed street masks artwork outside the skyline openings")

	check(City.midground_shift(0.0) == 0.0 and City.midground_shift(3000.0) == 26.0,
		"midground translation is bounded at both camera extremes")
	check(City.skyline_shift(1920.0) > City.midground_shift(1920.0),
		"distant skyline and midground travel at distinct rates")
	var whole_texels := true
	for camera_x in range(480, 1921, 17):
		var distant := City.skyline_shift(float(camera_x))
		var middle := City.midground_shift(float(camera_x))
		whole_texels = whole_texels and fposmod(distant, City.SOURCE_PIXEL) == 0.0
		whole_texels = whole_texels and fposmod(middle, City.SOURCE_PIXEL) == 0.0
	check(whole_texels, "both planes move only in whole source texels")

	var lab = Lab.instantiate()
	root.add_child(lab)
	await process_frame
	var city = lab.city
	var material: ShaderMaterial = city.depth_material
	check(material.get_shader_parameter("midground") == City.MIDGROUND,
		"midground art is bound to the arena's active shader")
	city.update_parallax(1520.0)
	var sky_uniform := float(material.get_shader_parameter("sky_shift"))
	var middle_uniform := float(material.get_shader_parameter("midground_shift"))
	check(middle_uniform > 0.0 and middle_uniform < sky_uniform,
		"runtime camera updates both shader offsets")
	check(city.get_child(3).position == Vector2.ZERO and lab.fighter.position.y == 430.0,
		"depth updates keep the fixed street and starting floor position")

	city.set_reduced(true)
	check(material.get_shader_parameter("reduced") == true
		and float(material.get_shader_parameter("midground_shift")) == middle_uniform,
		"reduced effects preserve the parallax alignment")
	lab.queue_free()
	await process_frame
	print("M3.7 stage composition: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
