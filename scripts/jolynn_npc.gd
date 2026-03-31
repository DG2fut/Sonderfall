## Jolynn — Chapter 1 NPC. Sharp-tongued, fiercely loyal, masks vulnerability with sarcasm.
## Changes dialogue based on story progression flags.
class_name JolynnNPC
extends NPC

func _ready() -> void:
	super._ready()
	npc_id = "jolynn"
	display_name = "Jolynn"
	interaction_prompt = "[E] Jolynn"

func _resolve_dialogue_file() -> String:
	# Route to different dialogue files based on chapter progress
	if GameManager.has_flag("ch1_aftermath_complete"):
		return "res://resources/dialogue/ch1_aftermath.json"
	elif GameManager.has_flag("ch1_movie_night_complete"):
		return "res://resources/dialogue/ch1_aftermath.json"
	elif GameManager.has_flag("ch1_coffee_scene_complete"):
		return "res://resources/dialogue/ch1_coffee_shop.json"
	else:
		return "res://resources/dialogue/ch1_coffee_shop.json"

func _resolve_start_node() -> String:
	if GameManager.has_flag("ch1_aftermath_complete"):
		# Different start based on relationship
		if GameManager.check_relationship("jolynn", "trust", 25):
			return "aftermath_warm"
		else:
			return "aftermath_cold"
	return "start"
