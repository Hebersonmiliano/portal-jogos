extends "res://scripts/arena.gd"
const Fighter = preload("res://scripts/combat/fighter.gd")
const Enemy = preload("res://scripts/combat/enemy.gd")
const ImpactFX = preload("res://scripts/combat/impact_fx.gd")
const Coordinator = preload("res://scripts/combat/attack_coordinator.gd")
var coordinator = Coordinator.new(2)
var score := 0
var remaining := 0
var fighter
var hud_line: Label
var impact_fx: Node2D

func _ready() -> void:
	super._ready()
	_bind("attack", [KEY_J], JOY_BUTTON_X)
	_bind("kick", [KEY_U], JOY_BUTTON_B)
	_bind("grab", [KEY_E], JOY_BUTTON_RIGHT_SHOULDER)
	_bind("restart_lab", [KEY_R], JOY_BUTTON_START)
	var actors := player.get_parent()
	var spawn := player.position
	var shape := player.get_child(0).duplicate()
	actors.remove_child(player)
	player.queue_free()
	fighter = Fighter.new()
	fighter.position = spawn
	fighter.add_child(shape)
	actors.add_child(fighter)
	player = fighter
	impact_fx = ImpactFX.new()
	impact_fx.z_index = 10
	add_child(impact_fx)
	fighter.impact.connect(impact_fx.burst)
	for point in [Vector2(370, 430), Vector2(530, 395), Vector2(670, 475)]:
		var enemy := Enemy.new()
		enemy.position = point
		enemy.target = fighter
		enemy.coordinator = coordinator
		enemy.defeated.connect(_enemy_defeated)
		actors.add_child(enemy)
		remaining += 1
	var header := status.get_parent().get_child(0) as Label
	header.text = "PORTAL PIXEL STUDIO  /  M2 — LABORATÓRIO DE COMBATE"
	status.text = "WASD/setas: mover | K/A: salto | J/X: soco | U/B: chute | E/RB: agarrar/arremessar | R/Start: reiniciar"
	var hud := status.get_parent()
	hud_line = Label.new()
	hud_line.position = Vector2(20, 64)
	hud_line.add_theme_font_size_override("font_size", 18)
	hud.add_child(hud_line)

func _enemy_defeated() -> void:
	score += 100
	remaining -= 1

func _process(delta: float) -> void:
	super._process(delta)
	if not is_instance_valid(fighter):
		return
	hud_line.text = "HP %d/100   |   PONTOS %06d   |   INIMIGOS %d" % [fighter.health.current, score, remaining]
	if fighter.health.current <= 0:
		hud_line.text += "   DERROTA — R para tentar novamente"
	elif remaining == 0:
		hud_line.text += "   ARENA LIMPA — R para repetir"
	if Input.is_action_just_pressed("restart_lab"):
		get_tree().reload_current_scene()
