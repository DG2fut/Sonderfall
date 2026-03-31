## SceneTransitionTrigger — Place in scenes as Area2D to trigger scene changes.
## Player walks into the area → transition fires.
class_name SceneTransitionTrigger
extends Area2D

@export var target_scene: String = ""
@export var spawn_point: String = "default"
@export var required_flag: String = ""  # Must have this flag to transition
@export var show_prompt: bool = true
@export var prompt_text: String = "Enter"
@export var auto_trigger: bool = false  # Trigger on enter vs require interact

var _player_inside: bool = false

func _ready() -> void:
	body_entered.connect(_on_body_entered)
	body_exited.connect(_on_body_exited)

func _on_body_entered(body: Node2D) -> void:
	if not body.is_in_group("player"):
		return
	
	_player_inside = true
	
	if required_flag != "" and not GameManager.has_flag(required_flag):
		return
	
	if auto_trigger:
		_trigger_transition()
	elif show_prompt:
		EventBus.interaction_prompt_show.emit("[E] %s" % prompt_text)

func _on_body_exited(body: Node2D) -> void:
	if not body.is_in_group("player"):
		return
	_player_inside = false
	EventBus.interaction_prompt_hide.emit()

func _unhandled_input(event: InputEvent) -> void:
	if not _player_inside or auto_trigger:
		return
	if event.is_action_pressed("interact"):
		if required_flag != "" and not GameManager.has_flag(required_flag):
			return
		_trigger_transition()

func _trigger_transition() -> void:
	EventBus.interaction_prompt_hide.emit()
	EventBus.scene_transition_requested.emit(target_scene, spawn_point)
