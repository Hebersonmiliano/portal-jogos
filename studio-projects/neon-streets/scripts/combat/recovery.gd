extends RefCounted
# All durations are fixed physics ticks; no wall-clock dependency.
const DOWN_TICKS := 30
const GETUP_TICKS := 18
const SAFE_TICKS := 24
var down := 0
var getup := 0
var safe := 0

func start() -> void:
	down = DOWN_TICKS
	getup = GETUP_TICKS
	safe = SAFE_TICKS

func locked() -> bool:
	return down > 0 or getup > 0

func protected() -> bool:
	return locked() or safe > 0

func advance() -> void:
	if down > 0:
		down -= 1
	elif getup > 0:
		getup -= 1
	elif safe > 0:
		safe -= 1
