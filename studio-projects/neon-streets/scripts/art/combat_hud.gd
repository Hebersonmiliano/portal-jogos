extends Control
# Fixed logical layout, independent of the camera and of combat rules.
var hp := 100
var energy := 100
var points := 0
var enemies := 3
var result := ""
var options := ""

static func ratio(value: int, maximum: int = 100) -> float:
	return clampf(float(value) / float(maxi(1, maximum)), 0.0, 1.0)

func update_state(new_hp: int, new_energy: int, new_points: int, new_enemies: int, new_result: String, new_options: String) -> void:
	if hp == new_hp and energy == new_energy and points == new_points and enemies == new_enemies and result == new_result and options == new_options:
		return
	hp = new_hp
	energy = new_energy
	points = new_points
	enemies = new_enemies
	result = new_result
	options = new_options
	queue_redraw()

func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	queue_redraw()

func _bar(at: Vector2, caption: String, value: int, color: Color) -> void:
	var font := ThemeDB.fallback_font
	draw_string(font, at + Vector2(0, -4), "%s %d/100" % [caption, value], HORIZONTAL_ALIGNMENT_LEFT, -1, 13, Color("#e2e8f0"))
	draw_rect(Rect2(at, Vector2(240, 9)), Color("#323c53"))
	draw_rect(Rect2(at, Vector2(240.0 * ratio(value), 9)), color)

func _draw() -> void:
	var font := ThemeDB.fallback_font
	draw_rect(Rect2(12, 12, 936, 85), Color(0.035, 0.055, 0.10, 0.94))
	draw_rect(Rect2(12, 12, 4, 85), Color("#28b9ff"))
	draw_string(font, Vector2(26, 32), "NEON STREETS  /  PLAYTEST", HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color("#f1f5f9"))
	_bar(Vector2(26, 51), "VIDA", hp, Color("#65d7a0"))
	_bar(Vector2(26, 77), "ENERGIA", energy, Color("#28b9ff"))
	draw_string(font, Vector2(302, 46), "PONTOS %06d" % points, HORIZONTAL_ALIGNMENT_LEFT, -1, 21, Color("#ffb341"))
	draw_string(font, Vector2(302, 73), "ADVERSÁRIOS %02d" % enemies, HORIZONTAL_ALIGNMENT_LEFT, -1, 14, Color("#e2e8f0"))
	draw_string(font, Vector2(590, 45), "PORTAL PIXEL STUDIO", HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color("#67e8f9"))
	draw_string(font, Vector2(590, 72), options, HORIZONTAL_ALIGNMENT_LEFT, -1, 13, Color("#cbd5e1"))
	draw_rect(Rect2(12, 508, 936, 26), Color(0.035, 0.055, 0.10, 0.92))
	draw_string(font, Vector2(23, 525), "WASD mover  |  Shift/L3 correr  |  J soco  |  K salto  |  U chute  |  L especial  |  E agarrar  |  R reiniciar", HORIZONTAL_ALIGNMENT_LEFT, -1, 13, Color("#e2e8f0"))
	if not result.is_empty():
		draw_rect(Rect2(230, 200, 500, 76), Color(0.025, 0.04, 0.08, 0.95))
		draw_string(font, Vector2(240, 231), result, HORIZONTAL_ALIGNMENT_CENTER, 480, 24, Color("#ffb341"))
		draw_string(font, Vector2(240, 257), "R / Start — jogar novamente", HORIZONTAL_ALIGNMENT_CENTER, 480, 15, Color("#e2e8f0"))
