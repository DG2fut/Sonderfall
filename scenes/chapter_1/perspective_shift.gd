## PerspectiveShift — Chapter 1 perspective shift. Jolynn's POV.
extends Control

@onready var dialogue_system: DialogueSystem = $DialogueSystem

func _ready() -> void:
	dialogue_system.add_to_group("dialogue_system")
	AudioManager.play_music("tense")

	SceneManager.cut_to_black()
	await get_tree().create_timer(1.0).timeout
	await SceneManager.fade_from_black(1.5)
	await get_tree().create_timer(0.5).timeout

	EventBus.perspective_shift_started.emit("jolynn")
	dialogue_system.start_dialogue(
		"res://resources/dialogue/ch1_perspective_shift.json",
		"start"
	)
	dialogue_system.dialogue_completed.connect(_on_dialogue_complete, CONNECT_ONE_SHOT)

func _on_dialogue_complete() -> void:
	EventBus.perspective_shift_ended.emit()
	SaveManager.auto_save()
	await get_tree().create_timer(2.0).timeout
	SceneManager.change_scene("res://scenes/chapter_1/reflection.tscn")
