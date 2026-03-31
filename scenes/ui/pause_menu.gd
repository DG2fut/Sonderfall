## PauseMenu — Overlay that pauses the game tree.
## Accessible via Escape key. Handles save, resume, and quit.
class_name PauseMenu
extends Control

@onready var resume_btn: Button = $PanelContainer/VBoxContainer/ResumeButton
@onready var save_btn: Button = $PanelContainer/VBoxContainer/SaveButton
@onready var settings_btn: Button = $PanelContainer/VBoxContainer/SettingsButton
@onready var main_menu_btn: Button = $PanelContainer/VBoxContainer/MainMenuButton
@onready var quit_btn: Button = $PanelContainer/VBoxContainer/QuitButton
@onready var save_confirm: Label = $PanelContainer/SaveConfirm

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	visible = false
	
	if OS.get_name() == "Android":
		quit_btn.visible = false
	
	resume_btn.pressed.connect(_resume)
	save_btn.pressed.connect(_save)
	settings_btn.pressed.connect(_settings)
	main_menu_btn.pressed.connect(_main_menu)
	quit_btn.pressed.connect(_quit)

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("pause"):
		if visible:
			_resume()
		elif not GameManager.is_in_dialogue:
			_pause()
		get_viewport().set_input_as_handled()

func _pause() -> void:
	visible = true
	get_tree().paused = true
	GameManager.is_paused = true
	resume_btn.grab_focus()
	save_confirm.visible = false
	EventBus.game_paused.emit()

func _resume() -> void:
	visible = false
	get_tree().paused = false
	GameManager.is_paused = false
	EventBus.game_resumed.emit()

func _save() -> void:
	var success: bool = SaveManager.save_game(1)
	save_confirm.text = "Saved." if success else "Save failed."
	save_confirm.visible = true
	
	# Hide confirm after 2 seconds
	var tween := create_tween()
	tween.set_pause_mode(Tween.TWEEN_PAUSE_PROCESS)
	tween.tween_interval(2.0)
	tween.tween_callback(func() -> void: save_confirm.visible = false)

func _settings() -> void:
	# TODO: Settings overlay
	pass

func _main_menu() -> void:
	SaveManager.auto_save()
	get_tree().paused = false
	GameManager.is_paused = false
	SceneManager.change_scene("res://scenes/main_menu/main_menu.tscn")

func _quit() -> void:
	SaveManager.auto_save()
	get_tree().quit()
