extends RefCounted
const SPEED := Vector2(150.0, 90.0)
const WALK_MIN := Vector2(40.0, 350.0)
const WALK_MAX := Vector2(2360.0, 505.0)
const JUMP_SPEED := 300.0
const GRAVITY := 850.0

static func planar_velocity(input: Vector2) -> Vector2:
	return input.limit_length(1.0) * SPEED

static func constrain(point: Vector2) -> Vector2:
	return point.clamp(WALK_MIN, WALK_MAX)

# Height is independent of the ground-plane position.
# Returns (height, vertical velocity); grounded state is exactly (0, 0).
static func step_jump(state: Vector2, delta: float) -> Vector2:
	if state.x <= 0.0 and state.y <= 0.0:
		return Vector2.ZERO
	var next_height := state.x + state.y * delta
	if next_height <= 0.0:
		return Vector2.ZERO
	return Vector2(next_height, state.y - GRAVITY * delta)
