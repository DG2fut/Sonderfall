## ApartmentAftermath — Chapter 1, Act 3. Radio silence, then phone call.
extends Control

@onready var dialogue_system: DialogueSystem = $DialogueSystem

func _ready() -> void:
	dialogue_system.add_to_group("dialogue_system")
	AudioManager.play_music("melancholy")

	SceneManager.cut_to_black()
	await get_tree().create_timer(0.5).timeout
	await SceneManager.fade_from_black(0.8)
	await get_tree().create_timer(0.5).timeout

	dialogue_system.start_dialogue(
		"res://resources/dialogue/ch1_aftermath.json",
		"start"
	)
	dialogue_system.dialogue_completed.connect(_on_dialogue_complete, CONNECT_ONE_SHOT)

func _on_dialogue_complete() -> void:
	GameManager.set_flag("ch1_aftermath_complete", true)
	SaveManager.auto_save()
	await get_tree().create_timer(1.0).timeout
	SceneManager.change_scene("res://scenes/chapter_1/perspective_shift.tscn")
