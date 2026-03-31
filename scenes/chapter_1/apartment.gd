## Apartment — Chapter 1 transitional scene. Brief reflection before heading to Gio's.
extends Control

@onready var dialogue_system: DialogueSystem = $DialogueSystem

func _ready() -> void:
	dialogue_system.add_to_group("dialogue_system")
	AudioManager.play_music("apartment")

	SceneManager.cut_to_black()
	await get_tree().create_timer(0.3).timeout
	await SceneManager.fade_from_black(0.6)
	await get_tree().create_timer(0.5).timeout

	# Start apartment scene dialogue
	dialogue_system.start_dialogue(
		"res://resources/dialogue/ch1_apartment_objects.json",
		"start"
	)
	dialogue_system.dialogue_completed.connect(_on_dialogue_complete, CONNECT_ONE_SHOT)

func _on_dialogue_complete() -> void:
	SaveManager.auto_save()
	await get_tree().create_timer(1.0).timeout
	SceneManager.change_scene("res://scenes/chapter_1/gio_apartment.tscn")
