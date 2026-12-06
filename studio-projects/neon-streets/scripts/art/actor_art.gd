extends RefCounted
# Imported SVG atlases rasterized by Godot, nearest filtering at 1:1 logical size.
const PRODUCTION = preload("res://assets/characters/raster-m34.png")
const RASTER = preload("res://assets/characters/raster-preview.png")
const RASTER_CELL := 96
const HERO = preload("res://assets/characters/hero.svg")
const BRAWLER = preload("res://assets/characters/brawler.svg")
const CELL := 192
const COLS := 8
const COUNT := 62
const PIVOT := Vector2(96, 168)

static func region(frame: int) -> Rect2:
	var f := clampi(frame, 0, COUNT - 1)
	return Rect2((f % COLS) * CELL, floori(float(f) / COLS) * CELL, CELL, CELL)

static func idle(ticks: int) -> int:
	return posmod(floori(float(ticks) / 10.0), 4)

static func walk(ticks: int) -> int:
	return 4 + posmod(floori(float(ticks) / 5.0), 8)

static func attack(index: int, tick: int, startup: int, active: int) -> int:
	var phase := 0 if tick < startup else (1 if tick < startup + active else 2)
	return 15 + clampi(index, 0, 5) * 3 + phase

# Preserve keyframe IDs, insert a pose within each phase without moving damage ticks.
static func attack_detailed(index: int, tick: int, startup: int, active: int, recovery: int) -> int:
	var base := 44 + clampi(index, 0, 5) * 3
	if tick < startup:
		return base if tick >= maxi(1, floori(float(startup) / 2.0)) else attack(index, tick, startup, active)
	if tick < startup + active:
		return base + 1 if tick >= startup + maxi(1, floori(float(active) / 2.0)) else attack(index, tick, startup, active)
	return base + 2 if tick >= startup + active + maxi(1, floori(float(recovery) / 2.0)) else attack(index, tick, startup, active)

static func getup(remaining: int) -> int:
	return 40 + clampi(floori(float(18 - remaining) / 6.0), 0, 2)

# Raster key poses are a staged visual revision. Keep legacy poses for unsupported actions.
static func raster_frame(frame: int, enemy: bool) -> int:
	var row := 4 if enemy else 0
	if frame >= 0 and frame < 4:
		return row
	if frame >= 4 and frame <= 11:
		return row + (1 if frame % 4 >= 1 and frame % 4 <= 2 else 0)
	if enemy and (frame == 37 or frame == 38):
		return 7
	if frame >= 15 and frame <= 32:
		var attack_index := floori(float(frame - 15) / 3.0)
		var phase := (frame - 15) % 3
		if enemy and attack_index == 0:
			return 6 if phase == 1 else 4
		if not enemy and attack_index <= 4:
			return (2 if attack_index <= 2 else 3) if phase == 1 else 0
	if frame >= 44 and frame <= 61:
		var attack_index := floori(float(frame - 44) / 3.0)
		var phase := (frame - 44) % 3
		if enemy and attack_index == 0:
			return 6 if phase == 1 else 4
		if not enemy and attack_index <= 4:
			return (2 if attack_index <= 2 else 3) if phase == 1 else 0
	return -1

static func raster_region(frame: int) -> Rect2:
	var f := clampi(frame, 0, 7)
	return Rect2((f % 4) * RASTER_CELL, floori(float(f) / 4.0) * RASTER_CELL, RASTER_CELL, RASTER_CELL)

# M3.4: complete state coverage using 16 raster key poses, not 16 full animations.
static func production_frame(frame: int, enemy: bool) -> int:
	var f := clampi(frame, 0, COUNT - 1)
	if f < 4:
		return 4 if enemy else 0
	if f <= 11:
		if enemy:
			return 12 if f % 4 >= 2 else 5
		return 1 if f % 4 >= 1 and f % 4 <= 2 else 0
	if f <= 14:
		return 13 if enemy else 8
	if f == 33:
		return 7 if enemy else 2
	if f >= 34 and f <= 36:
		return 13 if enemy else (2 if f < 36 else 0)
	if f == 37 or f == 38:
		return (7 if f == 37 else 13) if enemy else 9
	if f == 39:
		return 14 if enemy else 10
	if f >= 40 and f <= 42:
		return (15 if f < 42 else 4) if enemy else (11 if f < 42 else 0)
	if f == 43:
		return 13 if enemy else 8
	var attack_index := floori(float(f - 15) / 3.0) if f < 33 else floori(float(f - 44) / 3.0)
	var phase := (f - 15) % 3 if f < 33 else (f - 44) % 3
	if enemy:
		return 6 if phase == 1 else 4
	if attack_index == 4:
		return 3 if phase == 1 else 8
	if phase == 1:
		return 3 if attack_index == 3 else 2
	return 0

static func production_region(frame: int) -> Rect2:
	var f := clampi(frame, 0, 15)
	return Rect2((f % 4) * RASTER_CELL, floori(float(f) / 4.0) * RASTER_CELL, RASTER_CELL, RASTER_CELL)

static func paint(actor: Node2D, texture: Texture2D, frame: int, facing: float, elevation: float, flash: bool = false) -> void:
	actor.draw_set_transform(Vector2.ZERO, 0.0, Vector2(1, 0.28))
	actor.draw_circle(Vector2.ZERO, 23, Color(0, 0, 0, 0.46))
	actor.draw_set_transform(Vector2(0, -roundf(elevation)), 0.0, Vector2(facing, 1))
	var tint := Color(1.25, 1.12, 1.12) if flash else Color.WHITE
	var raster := production_frame(frame, texture == BRAWLER)
	actor.draw_texture_rect_region(PRODUCTION, Rect2(-PIVOT, Vector2(CELL, CELL)), production_region(raster), tint)
	actor.draw_set_transform(Vector2.ZERO)
