extends RefCounted
const MAXIMUM := 100
const COST := 50
const HIT_REWARD := 8
var current := MAXIMUM

func spend() -> bool:
	if current < COST:
		return false
	current -= COST
	return true

func reward() -> void:
	current = mini(MAXIMUM, current + HIT_REWARD)
