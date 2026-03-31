## SceneManager — Scene transitions with fade-to-black effects.
## Usage: SceneManager.change_scene("res://scenes/chapter_1/coffee_shop.tscn")
class_name SceneManagerClass
extends CanvasLayer

var _color_rect: ColorRect
var _is_transitioning: bool = false
var _current_spawn_point: String = ""

const FADE_DURATION: float = 0.4

func _ready() -> void:
	layer = 128
	_color_rect = ColorRect.new()
	_color_rect.color = Color(0.08, 0.06, 0.1, 0.0)
	_color_rect.set_anchors_preset(Control.PRESET_FULL_RECT)
	_color_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_color_rect)
	
	EventBus.scene_transition_requested.connect(_on_transition_requested)

func _on_transition_requested(scene_path: String, spawn_point: String = "") -> void:
	change_scene(scene_path, spawn_point)

func change_scene(scene_path: String, spawn_point: String = "", fade_duration: float = FADE_DURATION) -> void:
	if _is_transitioning:
		return
	_is_transitioning = true
	_current_spawn_point = spawn_point
	_color_rect.mouse_filter = Control.MOUSE_FILTER_STOP
	
	# Transition SFX
	AudioManager.play_sfx("whoosh", -6.0)

	# Fade to black
	var fade_out := create_tween()
	fade_out.tween_property(_color_rect, "color:a", 1.0, fade_duration)
	await fade_out.finished
	
	# Change scene
	var error := get_tree().change_scene_to_file(scene_path)
	if error != OK:
		push_error("SceneManager: Failed to load scene '%s'" % scene_path)
		_is_transitioning = false
		_color_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
		return
	
	# Wait one frame for scene to initialize
	await get_tree().process_frame
	await get_tree().process_frame
	
	EventBus.scene_ready.emit()
	
	# Fade from black
	var fade_in := create_tween()
	fade_in.tween_property(_color_rect, "color:a", 0.0, fade_duration)
	await fade_in.finished
	
	_color_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_is_transitioning = false

func get_spawn_point() -> String:
	return _current_spawn_point

func is_transitioning() -> bool:
	return _is_transitioning

## Instant black screen (no fade) — used for cold opens
func cut_to_black() -> void:
	_color_rect.color.a = 1.0

## Fade from black only — used after cold open setup
func fade_from_black(duration: float = FADE_DURATION) -> void:
	var tween := create_tween()
	tween.tween_property(_color_rect, "color:a", 0.0, duration)
	await tween.finished

## Flash effect for dramatic moments
func flash_white(duration: float = 0.1) -> void:
	_color_rect.color = Color(1, 1, 1, 1)
	var tween := create_tween()
	tween.tween_property(_color_rect, "color:a", 0.0, duration)
	await tween.finished
	_color_rect.color = Color(0.08, 0.06, 0.1, 0.0)
