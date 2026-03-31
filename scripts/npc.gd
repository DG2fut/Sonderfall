## NPC — Base class for all interactable characters.
## Extend this for specific NPCs (Jolynn, Gio, Ayden, Johan).
class_name NPC
extends CharacterBody2D

@export var npc_id: String = ""
@export var display_name: String = ""
@export var dialogue_file: String = ""
@export var dialogue_start_node: String = "start"
@export var interaction_prompt: String = "[E] Talk"
@export var can_interact: bool = true

@onready var sprite: AnimatedSprite2D = $AnimatedSprite2D
@onready var collision: CollisionShape2D = $CollisionShape2D

var _dialogue_system: DialogueSystem = null
var _is_talking: bool = false

func _ready() -> void:
	add_to_group("npcs")

	# Find dialogue system in the scene
	await get_tree().process_frame
	_dialogue_system = _find_dialogue_system()

	EventBus.dialogue_ended.connect(_on_dialogue_ended)

## Called when the player presses interact near this NPC
func interact() -> void:
	if not can_interact or _is_talking:
		return

	_is_talking = true
	_face_player()

	# Determine which dialogue file and node to use based on story state
	var resolved_file: String = _resolve_dialogue_file()
	var resolved_node: String = _resolve_start_node()

	if _dialogue_system and resolved_file != "":
		_dialogue_system.start_dialogue(resolved_file, resolved_node)
	else:
		push_warning("NPC '%s': No dialogue system or file" % npc_id)
		_is_talking = false

func get_interaction_prompt() -> String:
	return interaction_prompt

## Override in subclasses to change dialogue based on story state
func _resolve_dialogue_file() -> String:
	return dialogue_file

## Override in subclasses to change start node based on flags
func _resolve_start_node() -> String:
	return dialogue_start_node

func _face_player() -> void:
	var player: Node2D = get_tree().get_first_node_in_group("player")
	if player:
		var dir: Vector2 = (player.global_position - global_position).normalized()
		var dir_name: String
		if abs(dir.x) > abs(dir.y):
			dir_name = "right" if dir.x > 0 else "left"
		else:
			dir_name = "down" if dir.y > 0 else "up"

		if sprite and sprite.sprite_frames:
			var anim: String = "idle_%s" % dir_name
			if sprite.sprite_frames.has_animation(anim):
				sprite.play(anim)

func _on_dialogue_ended() -> void:
	_is_talking = false

func _find_dialogue_system() -> DialogueSystem:
	var systems: Array[Node] = get_tree().get_nodes_in_group("dialogue_system")
	if systems.size() > 0:
		return systems[0] as DialogueSystem

	# Search current scene
	var root: Node = get_tree().current_scene
	if root:
		return _recursive_find(root, "DialogueSystem") as DialogueSystem
	return null

func _recursive_find(node: Node, type_name: String) -> Node:
	if node.get_class() == type_name or node.get_script() != null:
		var script: Script = node.get_script()
		if script and script.get_global_name() == type_name:
			return node
	# Check by node name as fallback
	if node.name == "DialogueSystem":
		return node
	for child: Node in node.get_children():
		var result: Node = _recursive_find(child, type_name)
		if result:
			return result
	return null
