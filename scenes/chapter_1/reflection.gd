## Reflection — Chapter 1 closing. Narrator processes what happened.
extends Control

@onready var dialogue_system: DialogueSystem = $DialogueSystem

func _ready() -> void:
	dialogue_system.add_to_group("dialogue_system")
	AudioManager.play_music("melancholy")

	SceneManager.cut_to_black()
	await get_tree().create_timer(1.0).timeout
	await SceneManager.fade_from_black(1.5)
	await get_tree().create_timer(0.5).timeout

	dialogue_system.start_dialogue(
		"res://resources/dialogue/ch1_reflection.json",
		"start"
	)
	dialogue_system.dialogue_completed.connect(_on_dialogue_complete, CONNECT_ONE_SHOT)

func _on_dialogue_complete() -> void:
	GameManager.set_flag("ch1_complete", true)
	EventBus.chapter_completed.emit("chapter_1")
	SaveManager.auto_save()
	AudioManager.stop_music(2.0)
	await get_tree().create_timer(3.0).timeout
	SceneManager.change_scene("res://scenes/main_menu/main_menu.tscn")
