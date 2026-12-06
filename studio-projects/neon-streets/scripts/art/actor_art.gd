extends RefCounted
# Imported SVG atlases rasterized by Godot, nearest filtering at 1:1 logical size.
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

static func paint(actor: Node2D, texture: Texture2D, frame: int, facing: float, elevation: float, flash: bool = false) -> void:
	actor.draw_set_transform(Vector2.ZERO, 0.0, Vector2(1, 0.28))
	actor.draw_circle(Vector2.ZERO, 23, Color(0, 0, 0, 0.46))
	actor.draw_set_transform(Vector2(0, -roundf(elevation)), 0.0, Vector2(facing, 1))
	actor.draw_texture_rect_region(texture, Rect2(-PIVOT, Vector2(CELL, CELL)), region(frame), Color(1.25, 1.12, 1.12) if flash else Color.WHITE)
	actor.draw_set_transform(Vector2.ZERO)
