extends RefCounted
# Imported SVG atlases rasterized by Godot, nearest filtering at 1:1 logical size.
const City = preload("res://scripts/art/night_city.gd")
const WALK_ATLAS = preload("res://assets/characters/walk-m36.png")
const MOTION_ATLAS = preload("res://assets/characters/motion-m37.png")
const RUN_FIRST := 62
const RUN_LAST := 69
const HERO_ATTACK_ROWS := [12, 24, 28, 32]
const GUARD_POSES := [8, 10, 11, 9]
const BRAWLER_GUARD_POSES := [16, 17, 18, 19]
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

# Eight distinct poses per actor, distance-driven phase; independent of combat ticks.
static func gait_advance(phase: float, displacement: Vector2, cycle_length: float) -> float:
	var travel := Vector2(displacement.x, displacement.y / 0.6).length()
	return fposmod(phase + travel / maxf(1.0, cycle_length), 1.0)

static func gait_frame(phase: float) -> int:
	return 4 + clampi(floori(fposmod(phase, 1.0) * 8.0), 0, 7)

static func walk_region(frame: int, enemy: bool) -> Rect2:
	return production_region(clampi(frame - 4, 0, 7) + (8 if enemy else 0))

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

# Visual-only subpixel-free motion. Down/getup and hits retain the original pivot.
static func pose_offset(frame: int) -> Vector2:
	if frame >= 0 and frame < 4:
		return Vector2(0, [0.0, -1.0, -2.0, -1.0][frame])
	if frame >= 4 and frame <= 11:
		return Vector2(0, [0.0, -2.0, -3.0, -1.0, 0.0, -2.0, -3.0, -1.0][frame - 4])
	return Vector2.ZERO

static func pose_scale(frame: int) -> Vector2:
	if frame >= 0 and frame < 4:
		return Vector2(1.0, [1.0, 1.008, 1.016, 1.008][frame])
	return Vector2.ONE

# The intermediate pose IDs come from attack_detailed. The active interval
# holds the extended pose; damage and hitstop still come from the fighter.
static func motion_cell(frame: int, enemy: bool) -> int:
	if frame >= 0 and frame < 4:
		return BRAWLER_GUARD_POSES[frame] if enemy else GUARD_POSES[frame]
	if not enemy and frame >= RUN_FIRST and frame <= RUN_LAST:
		return frame - RUN_FIRST
	var first_id := 44 if frame >= 44 else 15
	if frame < first_id or frame >= first_id + 18:
		return -1
	var index := floori(float(frame - first_id) / 3.0)
	if (enemy and index != 0) or index >= HERO_ATTACK_ROWS.size():
		return -1
	var base: int = 20 if enemy else HERO_ATTACK_ROWS[index]
	var phase := (frame - first_id) % 3
	match phase:
		0:
			return base + int(first_id == 44)
		1:
			return base + 2
		_:
			return base + 3 if first_id == 15 else base

static func motion_region(cell: int) -> Rect2:
	return Rect2((cell % 4) * RASTER_CELL, floori(float(cell) / 4.0) * RASTER_CELL, RASTER_CELL, RASTER_CELL)

static func paint(actor: Node2D, texture: Texture2D, frame: int, facing: float, elevation: float, flash: bool = false) -> void:
	# Shadow stays attached to the physics plane, shrinking with height.
	var shadow_scale := clampf(1.0 - elevation / 250.0, 0.55, 1.0)
	actor.draw_set_transform(Vector2.ZERO, 0.0, Vector2(shadow_scale, 0.28 * shadow_scale))
	actor.draw_circle(Vector2.ZERO, 26, Color(0.015, 0.02, 0.035, 0.58))
	actor.draw_circle(Vector2.ZERO, 17, Color(0.005, 0.01, 0.02, 0.28))
	var enemy := texture == BRAWLER
	var motion := motion_cell(frame, enemy)
	var tint := City.light_tint(actor.global_position.x)
	if flash:
		tint *= Color(1.25, 1.12, 1.12)
	actor.draw_set_transform(Vector2(0, -roundf(elevation)), 0.0, Vector2(facing, 1.0))
	var dest := Rect2(-PIVOT, Vector2(CELL, CELL))
	if motion >= 0:
		# The new atlas carries its own dark edge, so it needs one sprite draw.
		actor.draw_texture_rect_region(MOTION_ATLAS, dest, motion_region(motion), tint)
	else:
		var walking := frame >= 4 and frame <= 11
		var atlas: Texture2D = WALK_ATLAS if walking else PRODUCTION
		var src := walk_region(frame, enemy) if walking else production_region(production_frame(frame, enemy))
		for offset in [Vector2(-2, 0), Vector2(2, 0), Vector2(0, -2), Vector2(0, 2)]:
			actor.draw_texture_rect_region(atlas, Rect2(dest.position + offset, dest.size), src, Color(0.14, 0.13, 0.20, 0.82))
		actor.draw_texture_rect_region(atlas, dest, src, tint)
	actor.draw_set_transform(Vector2.ZERO)
