## TouchControls — Virtual joystick + interact button for mobile.
## Only visible on touch-enabled devices. Feeds into Input Map actions.
class_name TouchControls
extends CanvasLayer

@onready var joystick_outer: Control = $JoystickOuter
@onready var joystick_inner: Control = $JoystickOuter/JoystickInner
@onready var interact_btn: TouchScreenButton = $InteractButton
@onready var pause_btn: TouchScreenButton = $PauseButton

const JOYSTICK_RADIUS: float = 24.0
const DEAD_ZONE: float = 0.15

var _joystick_active: bool = false
var _joystick_center: Vector2 = Vector2.ZERO
var _touch_index: int = -1

func _ready() -> void:
	layer = 15
	
	# Only show on mobile / touchscreen
	if not DisplayServer.is_touchscreen_available():
		visible = false
		set_process(false)
		return
	
	_joystick_center = joystick_outer.get_rect().get_center()

func _input(event: InputEvent) -> void:
	if not visible:
		return
	
	if event is InputEventScreenTouch:
		_handle_touch(event)
	elif event is InputEventScreenDrag:
		_handle_drag(event)

func _handle_touch(event: InputEventScreenTouch) -> void:
	if event.pressed:
		# Check if touch is in joystick area
		var local_pos: Vector2 = joystick_outer.get_global_transform().affine_inverse() * event.position
		if local_pos.distance_to(_joystick_center) <= JOYSTICK_RADIUS * 2:
			_joystick_active = true
			_touch_index = event.index
			_update_joystick(event.position)
	else:
		if event.index == _touch_index:
			_joystick_active = false
			_touch_index = -1
			joystick_inner.position = Vector2.ZERO
			_release_all_directions()

func _handle_drag(event: InputEventScreenDrag) -> void:
	if event.index == _touch_index and _joystick_active:
		_update_joystick(event.position)

func _update_joystick(touch_pos: Vector2) -> void:
	var local_pos: Vector2 = joystick_outer.get_global_transform().affine_inverse() * touch_pos
	var offset: Vector2 = local_pos - _joystick_center
	
	if offset.length() > JOYSTICK_RADIUS:
		offset = offset.normalized() * JOYSTICK_RADIUS
	
	joystick_inner.position = offset
	
	var normalized: Vector2 = offset / JOYSTICK_RADIUS
	
	# Feed into Input Map
	_release_all_directions()
	
	if normalized.length() > DEAD_ZONE:
		if normalized.x > DEAD_ZONE:
			Input.action_press("move_right", normalized.x)
		elif normalized.x < -DEAD_ZONE:
			Input.action_press("move_left", -normalized.x)
		
		if normalized.y > DEAD_ZONE:
			Input.action_press("move_down", normalized.y)
		elif normalized.y < -DEAD_ZONE:
			Input.action_press("move_up", -normalized.y)

func _release_all_directions() -> void:
	Input.action_release("move_left")
	Input.action_release("move_right")
	Input.action_release("move_up")
	Input.action_release("move_down")
