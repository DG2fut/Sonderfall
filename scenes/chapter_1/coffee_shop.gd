## CoffeeShop — Chapter 1 opening. VN cold open with auto-dialogue.
extends Control

@onready var dialogue_system: DialogueSystem = $DialogueSystem

func _ready() -> void:
	dialogue_system.add_to_group("dialogue_system")
	AudioManager.play_music("coffee_shop")

	# Cold open
	SceneManager.cut_to_black()
	await get_tree().create_timer(0.5).timeout
	await SceneManager.fade_from_black(1.0)
	await get_tree().create_timer(0.8).timeout

	# Auto-start Chapter 1 dialogue
	if not GameManager.has_flag("ch1_coffee_scene_complete"):
		dialogue_system.start_dialogue(
			"res://resources/dialogue/ch1_coffee_shop.json",
			"start"
		)
		dialogue_system.dialogue_completed.connect(_on_dialogue_complete, CONNECT_ONE_SHOT)

func _on_dialogue_complete() -> void:
	SaveManager.auto_save()
	if GameManager.has_flag("ch1_coffee_scene_complete"):
		await get_tree().create_timer(1.0).timeout
		SceneManager.change_scene("res://scenes/chapter_1/apartment.tscn")
