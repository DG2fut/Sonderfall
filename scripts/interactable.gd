## Interactable — Reusable Area2D for objects the player can examine.
## Triggers dialogue from a specified JSON file and node.
class_name Interactable
extends Area2D

@export var interaction_text: String = "[E] Examine"
@export var dialogue_file: String = ""
@export var dialogue_node: String = "start"
@export var one_shot: bool = false  # If true, can only be interacted with once

var _has_interacted: bool = false
var _dialogue_system: DialogueSystem = null

func _ready() -> void:
	add_to_group("interactables")
	collision_layer = 4  # interaction_zones layer
	collision_mask = 0

	await get_tree().process_frame
	_dialogue_system = _find_dialogue_system()

func interact() -> void:
	if one_shot and _has_interacted:
		return

	_has_interacted = true

	if _dialogue_system and dialogue_file != "":
		_dialogue_system.start_dialogue(dialogue_file, dialogue_node)
	else:
		push_warning("Interactable: No dialogue system or file set")

func get_interaction_prompt() -> String:
	return interaction_text

func _find_dialogue_system() -> DialogueSystem:
	var systems: Array[Node] = get_tree().get_nodes_in_group("dialogue_system")
	if systems.size() > 0:
		return systems[0] as DialogueSystem

	var root: Node = get_tree().current_scene
	if root:
		return _find_recursive(root) as DialogueSystem
	return null

func _find_recursive(node: Node) -> Node:
	if node.name == "DialogueSystem":
		return node
	for child: Node in node.get_children():
		var result: Node = _find_recursive(child)
		if result:
			return result
	return null
