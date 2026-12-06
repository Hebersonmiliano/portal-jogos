extends "res://scripts/arena.gd"
const Fighter = preload("res://scripts/combat/fighter.gd")
const Enemy = preload("res://scripts/combat/enemy.gd")
const ImpactFX = preload("res://scripts/combat/impact_fx.gd")
const Coordinator = preload("res://scripts/combat/attack_coordinator.gd")
const Feedback = preload("res://scripts/combat/feedback.gd")
const CombatHUD = preload("res://scripts/art/combat_hud.gd")
var combat_hud: Control
var coordinator = Coordinator.new(2)
var score := 0
var remaining := 0
var fighter
var hud_line: Label
var impact_fx: Node2D
var feedback
var options_line: Label

func _ready() -> void:
	super._ready()
	_bind("attack", [KEY_J], JOY_BUTTON_X)
	_bind("kick", [KEY_U], JOY_BUTTON_B)
	_bind("special", [KEY_L], JOY_BUTTON_Y)
	_bind("grab", [KEY_E], JOY_BUTTON_RIGHT_SHOULDER)
	_bind("restart_lab", [KEY_R], JOY_BUTTON_START)
	_bind("reduce_fx", [KEY_F], JOY_BUTTON_LEFT_SHOULDER)
	if not InputMap.has_action("mute_fx"):
		InputMap.add_action("mute_fx")
		var key := InputEventKey.new()
		key.physical_keycode = KEY_M
		InputMap.action_add_event("mute_fx", key)
	var actors := player.get_parent()
	var spawn := player.position
	var shape := player.get_child(0).duplicate()
	player.free()
	fighter = Fighter.new()
	fighter.position = spawn
	fighter.add_child(shape)
	actors.add_child(fighter)
	player = fighter
	impact_fx = ImpactFX.new()
	impact_fx.z_index = 10
	add_child(impact_fx)
	feedback = Feedback.new()
	feedback.camera = stage_camera
	feedback.effects = impact_fx
	add_child(feedback)
	fighter.impact.connect(impact_fx.burst)
	fighter.impact.connect(feedback.on_impact)
	var slot := 0
	for point in [Vector2(370, 430), Vector2(530, 395), Vector2(670, 475)]:
		var enemy := Enemy.new()
		enemy.position = point
		enemy.target = fighter
		enemy.coordinator = coordinator
		enemy.formation_slot = slot
		slot += 1
		enemy.impact.connect(impact_fx.burst)
		enemy.impact.connect(feedback.on_impact)
		enemy.defeated.connect(_enemy_defeated)
		actors.add_child(enemy)
		remaining += 1
	var header := status.get_parent().get_child(0) as Label
	header.text = "PORTAL PIXEL STUDIO  /  M2 — LABORATÓRIO DE COMBATE"
	status.text = "WASD/setas: mover | K/A: salto | J/X: soco | U/B: chute | L/Y: especial | E/RB: agarrar | R/Start: reiniciar"
	var hud := status.get_parent()
	hud_line = Label.new()
	hud_line.position = Vector2(20, 64)
	hud_line.add_theme_font_size_override("font_size", 18)
	hud.add_child(hud_line)
	options_line = Label.new()
	options_line.position = Vector2(20, 90)
	hud.add_child(options_line)
	_update_feedback_label()
	header.hide()
	status.hide()
	hud_line.hide()
	options_line.hide()
	combat_hud = CombatHUD.new()
	combat_hud.size = Vector2(960, 540)
	hud.add_child(combat_hud)
	_refresh_combat_hud()

func _refresh_combat_hud() -> void:
	var outcome := "DERROTA" if fighter.health.current <= 0 else ("ARENA LIMPA" if remaining == 0 else "")
	combat_hud.update_state(fighter.health.current, fighter.energy.current, score, remaining, outcome, options_line.text)

func _update_feedback_label() -> void:
	options_line.text = "F/LB: efeitos %s | M: áudio %s" % ["reduzidos" if feedback.reduced else "normais", "mudo" if feedback.muted else "ativo"]

func _enemy_defeated() -> void:
	score += 100
	remaining -= 1

func _process(delta: float) -> void:
	super._process(delta)
	if not is_instance_valid(fighter):
		return
	hud_line.text = "HP %d/100   |   ENERGIA %d/100   |   PONTOS %06d   |   INIMIGOS %d" % [fighter.health.current, fighter.energy.current, score, remaining]
	if fighter.health.current <= 0:
		hud_line.text += "   DERROTA — R para tentar novamente"
	elif remaining == 0:
		hud_line.text += "   ARENA LIMPA — R para repetir"
	if Input.is_action_just_pressed("reduce_fx"):
		feedback.set_reduced(not feedback.reduced)
		city.set_reduced(feedback.reduced)
		_update_feedback_label()
	if Input.is_action_just_pressed("mute_fx"):
		feedback.set_muted(not feedback.muted)
		_update_feedback_label()
	_refresh_combat_hud()
	if Input.is_action_just_pressed("restart_lab"):
		get_tree().reload_current_scene()
