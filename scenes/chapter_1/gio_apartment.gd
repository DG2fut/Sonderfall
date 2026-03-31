## GioApartment — Chapter 1, Act 2 Scene 2. Cooking with Gio.
extends Control

@onready var dialogue_system: DialogueSystem = $DialogueSystem

func _ready() -> void:
	dialogue_system.add_to_group("dialogue_system")
	AudioManager.play_music("coffee_shop")

	SceneManager.cut_to_black()
	await get_tree().create_timer(0.5).timeout
	await SceneManager.fade_from_black(0.8)
	await get_tree().create_timer(0.5).timeout

	dialogue_system.start_dialogue(
		"res://resources/dialogue/ch1_gio_apartment.json",
		"start"
	)
	dialogue_system.dialogue_completed.connect(_on_dialogue_complete, CONNECT_ONE_SHOT)

func _on_dialogue_complete() -> void:
	SaveManager.auto_save()
	await get_tree().create_timer(1.0).timeout
	SceneManager.change_scene("res://scenes/chapter_1/street.tscn")
