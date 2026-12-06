extends Node
# Feedback is isolated from gameplay and has a bounded audio voice budget.
const SAMPLE_RATE := 22050
const VOICE_LIMIT := 4
const SHAKE_LIFE := 0.15
const MAX_SHAKE := 6.0
var reduced := false
var muted := false
var shake_remaining := 0.0
var shake_strength := 0.0
var camera: Camera2D
var effects
var voices: Array[AudioStreamPlayer] = []
var light_sound: AudioStreamWAV
var heavy_sound: AudioStreamWAV

static func make_sound(heavy: bool) -> AudioStreamWAV:
	var duration := 0.15 if heavy else 0.09
	var count := int(SAMPLE_RATE * duration)
	var data := PackedByteArray()
	data.resize(count * 2)
	for i in range(count):
		var t := float(i) / SAMPLE_RATE
		var envelope := (1.0 - t / duration) * exp(-t * 20.0)
		var freq := 92.0 if heavy else 160.0
		var wave := sin(TAU * (freq * t - 100.0 * t * t)) * 0.65 + sin(TAU * 850.0 * t) * 0.22
		data.encode_s16(i * 2, int(clampf(wave * envelope, -1.0, 1.0) * 16000.0))
	var stream := AudioStreamWAV.new()
	stream.format = AudioStreamWAV.FORMAT_16_BITS
	stream.mix_rate = SAMPLE_RATE
	stream.stereo = false
	stream.data = data
	return stream

func _ready() -> void:
	light_sound = make_sound(false)
	heavy_sound = make_sound(true)
	for i in range(VOICE_LIMIT):
		var voice := AudioStreamPlayer.new()
		voice.volume_db = -8.0
		add_child(voice)
		voices.append(voice)

func _exit_tree() -> void:
	for voice in voices:
		if is_instance_valid(voice):
			voice.stop()
			voice.stream = null
	voices.clear()
	light_sound = null
	heavy_sound = null

func set_reduced(value: bool) -> void:
	reduced = value
	if is_instance_valid(effects):
		effects.enabled = not value
		if value:
			effects.bursts.clear()
			effects.queue_redraw()
	if value:
		shake_remaining = 0.0
		shake_strength = 0.0
		if is_instance_valid(camera):
			camera.offset = Vector2.ZERO

func set_muted(value: bool) -> void:
	muted = value
	if muted:
		for voice in voices:
			voice.stop()

func on_impact(_point: Vector2, _direction: float, heavy: bool) -> void:
	if not reduced:
		shake_remaining = SHAKE_LIFE
		shake_strength = maxf(shake_strength, MAX_SHAKE if heavy else 2.5)
	if muted:
		return
	for voice in voices:
		if not voice.playing:
			voice.stream = heavy_sound if heavy else light_sound
			# Dummy audio backend cannot validate playback; avoid orphan voices in headless tests.
			if DisplayServer.get_name() != "headless":
				voice.play()
			break

func step_shake(delta: float, center_x: float) -> float:
	shake_remaining = maxf(0.0, shake_remaining - delta)
	if reduced or shake_remaining <= 0.0:
		shake_strength = 0.0
		return 0.0
	var decay := shake_remaining / SHAKE_LIFE
	var offset_x := sin(shake_remaining * 210.0) * shake_strength * decay
	# Do not expose blank space beyond the 960px viewport and 2400px arena.
	return clampf(offset_x, minf(0.0, 480.0 - center_x), maxf(0.0, 1920.0 - center_x))

func _process(delta: float) -> void:
	if is_instance_valid(camera):
		var center_x := camera.get_screen_center_position().x - camera.offset.x
		camera.offset = Vector2(step_shake(delta, center_x), 0.0)
