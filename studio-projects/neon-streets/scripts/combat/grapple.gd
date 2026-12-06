extends RefCounted
# Bounded hold; reference is weak so a defeated or removed target cannot leak.
const REACH := 42.0
const DEPTH := 12.0
const HOLD_TICKS := 90
const THROW_DAMAGE := 28
var target_ref: WeakRef
var remaining := 0

static func eligible(offset: Vector2, facing: float, height: float) -> bool:
	return height <= 0.0 and offset.x * facing >= 0.0 and absf(offset.x) <= REACH and absf(offset.y) <= DEPTH

func target():
	if target_ref == null:
		return null
	return target_ref.get_ref()

func begin(actor: Node) -> bool:
	if target() != null or not is_instance_valid(actor):
		return false
	target_ref = weakref(actor)
	remaining = HOLD_TICKS
	return true

func release() -> void:
	target_ref = null
	remaining = 0

func advance() -> bool:
	if target() == null:
		release()
		return false
	remaining -= 1
	return remaining > 0
