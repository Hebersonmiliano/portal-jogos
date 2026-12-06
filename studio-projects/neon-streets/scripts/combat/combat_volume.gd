extends RefCounted
# Logical belt-scroller volumes: ground rectangle plus vertical interval.
# These are independent of sprites and engine collision frame timing.
const BODY_HALF := Vector2(8.0, 5.0)
const BODY_HEIGHT := 24.0

static func overlaps(offset: Vector2, facing: float, reach: float, depth: float, altitude: float, half_size: Vector2 = Vector2.ZERO, vertical_extent: float = 0.0) -> bool:
	var forward := offset.x * facing
	# Reject bodies wholly behind the attacker; inclusive edges.
	return forward + half_size.x >= 0.0 and forward - half_size.x <= reach and absf(offset.y) <= depth + half_size.y and absf(altitude) <= 24.0 + vertical_extent

static func attack_rect(origin: Vector2, facing: float, reach: float, depth: float) -> Rect2:
	return Rect2(origin + Vector2(-reach if facing < 0.0 else 0.0, -depth), Vector2(reach, depth * 2.0))

static func hurt_rect(origin: Vector2) -> Rect2:
	return Rect2(origin - BODY_HALF, BODY_HALF * 2.0)
