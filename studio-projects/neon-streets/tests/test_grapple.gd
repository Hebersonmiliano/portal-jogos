extends SceneTree
const Grapple = preload("res://scripts/combat/grapple.gd")
var checks := 0
var failures := 0
func check(value: bool, message: String) -> void:
	checks += 1
	if not value:
		failures += 1
		push_error("FAIL: " + message)
	else:
		print("PASS: " + message)

func _initialize() -> void:
	check(Grapple.eligible(Vector2(42, 12), 1, 0), "grab inclusive range")
	check(Grapple.eligible(Vector2(-42, 12), -1, 0), "grab mirrored")
	check(not Grapple.eligible(Vector2(-1, 0), 1, 0), "grab behind rejected")
	check(not Grapple.eligible(Vector2(43, 0), 1, 0), "grab range rejected")
	check(not Grapple.eligible(Vector2(20, 13), 1, 0), "grab depth rejected")
	check(not Grapple.eligible(Vector2(20, 0), 1, 1), "airborne grab rejected")
	var hold = Grapple.new()
	var actor := Node.new()
	check(hold.begin(actor) and hold.target() == actor, "hold acquired")
	check(not hold.begin(actor), "duplicate hold rejected")
	for i in range(89):
		hold.advance()
	check(hold.remaining == 1 and not hold.advance(), "hold expires at 90 ticks")
	hold.release()
	check(hold.target() == null and hold.remaining == 0, "hold release")
	hold.begin(actor)
	actor.free()
	check(not hold.advance() and hold.target() == null, "freed target handled")
	print("M2 grapple: ", checks, " conditions; failures: ", failures)
	quit(1 if failures else 0)
