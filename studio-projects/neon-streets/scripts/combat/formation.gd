extends RefCounted
const Motion = preload("res://scripts/movement.gd")
# Three approach lanes alternate sides and depth. Only steer toward these
# waypoints before entering the close-combat range; no teleportation.
static func approach_point(player_position: Vector2, slot: int) -> Vector2:
	var side := 1.0 if slot % 2 == 0 else -1.0
	var depth := float((slot % 3) - 1) * 12.0
	var preferred := player_position + Vector2(side * 40.0, depth)
	if preferred.x < Motion.WALK_MIN.x or preferred.x > Motion.WALK_MAX.x:
		preferred.x = player_position.x - side * 40.0
	return Motion.constrain(preferred)

static func approach_velocity(origin: Vector2, destination: Vector2) -> Vector2:
	var offset := destination - origin
	var direction := Vector2(signf(offset.x) if absf(offset.x) > 3.0 else 0.0, signf(offset.y) if absf(offset.y) > 3.0 else 0.0)
	return direction.limit_length() * Vector2(72, 54)
