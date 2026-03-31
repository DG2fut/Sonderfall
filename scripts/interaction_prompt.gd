## InteractionPrompt — Floating UI text shown when near interactable objects.
## Listens to EventBus signals to show/hide.
class_name InteractionPrompt
extends Control

@onready var label: Label = $PanelContainer/Label
@onready var panel: PanelContainer = $PanelContainer

var _tween: Tween

func _ready() -> void:
	visible = false
	modulate.a = 0.0
	
	EventBus.interaction_prompt_show.connect(_show)
	EventBus.interaction_prompt_hide.connect(_hide)
	EventBus.dialogue_started.connect(func(_id: String) -> void: _hide())

func _show(text: String) -> void:
	label.text = text
	visible = true
	
	if _tween and _tween.is_valid():
		_tween.kill()
	_tween = create_tween()
	_tween.tween_property(self, "modulate:a", 1.0, 0.15)

func _hide() -> void:
	if _tween and _tween.is_valid():
		_tween.kill()
	_tween = create_tween()
	_tween.tween_property(self, "modulate:a", 0.0, 0.1)
	_tween.tween_callback(func() -> void: visible = false)
