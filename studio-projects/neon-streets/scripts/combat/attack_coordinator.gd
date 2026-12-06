extends RefCounted
# Shared reservation pool: only a bounded number of enemies may wind up.
var capacity: int
var holders: Dictionary = {}

func _init(max_attackers: int = 2) -> void:
	capacity = maxi(1, max_attackers)

func try_acquire(actor_id: int) -> bool:
	if holders.has(actor_id):
		return true
	if holders.size() >= capacity:
		return false
	holders[actor_id] = true
	return true

func release(actor_id: int) -> void:
	holders.erase(actor_id)

func count() -> int:
	return holders.size()
