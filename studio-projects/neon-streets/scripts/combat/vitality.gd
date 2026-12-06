extends RefCounted
signal changed(current: int, maximum: int)
signal defeated
var maximum: int
var current: int

func _init(hp: int = 100) -> void:
	maximum = maxi(1, hp)
	current = maximum

func apply_damage(amount: int) -> bool:
	if current <= 0 or amount <= 0:
		return false
	current = maxi(0, current - amount)
	changed.emit(current, maximum)
	if current == 0:
		defeated.emit()
	return true
