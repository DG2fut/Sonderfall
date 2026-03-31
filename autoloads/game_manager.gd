## GameManager — Core game state, story flags, relationships, phase management.
## The brain of Sonderfall. Tracks everything the player never sees.
class_name GameManagerClass
extends Node

# --- Enums ---
enum GamePhase {
	NONE,
	EXPLORE,          # Player walking around
	FACE_SCENARIO,    # Entering a social conflict
	MAKE_CHOICE,      # Dialogue with choices
	SEE_CONSEQUENCE,  # Outcome plays out
	PERSPECTIVE_SHIFT,# Replay from other POV
	REFLECTION,       # Journal / narrator processing
}

enum Chapter {
	NONE,
	STONE_OCEAN_OF_TRUST,   # Ch1 - Jolynn friendship
	GOLDEN_WINDDOWN,        # Ch2 - Ayden workplace
	THE_WORLD_OVER_HEAVEN,  # Ch3 - Gio romance
	PHANTOM_BLOOD_PRESSURE, # Bonus - Johan
}

# --- State ---
var current_phase: GamePhase = GamePhase.NONE
var current_chapter: Chapter = Chapter.NONE
var story_flags: Dictionary = {}
var is_in_dialogue: bool = false
var is_paused: bool = false
var player_can_move: bool = true

# --- Player Name ---
var player_name: String = ""

# --- Relationship System (HIDDEN from player) ---
# Each character has 4 dimensions: trust, empathy, respect, closeness
# Range: -100 to +100
const DIMENSIONS: Array[String] = ["trust", "empathy", "respect", "closeness"]
const THRESHOLDS: Dictionary = {
	"hostile": -75,
	"cold": -25,
	"neutral": 0,
	"warm": 25,
	"close": 50,
	"devoted": 75,
}

var relationships: Dictionary = {
	"jolynn": {"trust": 30, "empathy": 20, "respect": 25, "closeness": 40},
	"gio": {"trust": 35, "empathy": 25, "respect": 30, "closeness": 45},
	"ayden": {"trust": 10, "empathy": 5, "respect": 15, "closeness": 5},
	"johan": {"trust": -20, "empathy": -10, "respect": 0, "closeness": -30},
}

# --- Dialogue History ---
var dialogue_history: Array[Dictionary] = []
var choices_made: Array[Dictionary] = []

# --- Display ---
const WINDOW_SCALES: Array[int] = [2, 3, 4]  # 960x540, 1440x810, 1920x1080

# --- Lifecycle ---
func _ready() -> void:
	EventBus.dialogue_choice_selected.connect(_on_choice_selected)
	EventBus.chapter_started.connect(_on_chapter_started)

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("toggle_fullscreen"):
		toggle_fullscreen()

func toggle_fullscreen() -> void:
	var mode: DisplayServer.WindowMode = DisplayServer.window_get_mode()
	if mode == DisplayServer.WINDOW_MODE_FULLSCREEN or mode == DisplayServer.WINDOW_MODE_EXCLUSIVE_FULLSCREEN:
		DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED)
		set_window_scale(4)
	else:
		DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN)

func set_window_scale(scale: int) -> void:
	if DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN:
		return
	var base_width: int = ProjectSettings.get_setting("display/window/size/viewport_width")
	var base_height: int = ProjectSettings.get_setting("display/window/size/viewport_height")
	DisplayServer.window_set_size(Vector2i(base_width * scale, base_height * scale))
	# Center window on screen
	var screen_size: Vector2i = DisplayServer.screen_get_size()
	var window_size: Vector2i = DisplayServer.window_get_size()
	DisplayServer.window_set_position((screen_size - window_size) / 2)

# --- Phase Management ---
func set_phase(phase: GamePhase) -> void:
	var old_phase: GamePhase = current_phase
	current_phase = phase

	match phase:
		GamePhase.EXPLORE:
			player_can_move = true
			is_in_dialogue = false
		GamePhase.FACE_SCENARIO, GamePhase.MAKE_CHOICE, \
		GamePhase.SEE_CONSEQUENCE, GamePhase.PERSPECTIVE_SHIFT, \
		GamePhase.REFLECTION:
			player_can_move = false
			is_in_dialogue = true
		_:
			player_can_move = true
			is_in_dialogue = false

	EventBus.scenario_phase_changed.emit(GamePhase.keys()[phase])

func get_phase_name() -> String:
	return GamePhase.keys()[current_phase]

# --- Story Flags ---
func set_flag(flag_name: String, value: Variant = true) -> void:
	story_flags[flag_name] = value
	EventBus.story_flag_set.emit(flag_name, value)

func get_flag(flag_name: String, default: Variant = false) -> Variant:
	return story_flags.get(flag_name, default)

func has_flag(flag_name: String) -> bool:
	return story_flags.has(flag_name)

func check_flag(flag_name: String, expected_value: Variant = true) -> bool:
	return story_flags.get(flag_name, null) == expected_value

# --- Relationship System ---
func modify_relationship(character_id: String, dimension: String, amount: int) -> void:
	if not relationships.has(character_id):
		push_warning("GameManager: Unknown character '%s'" % character_id)
		return
	if not dimension in DIMENSIONS:
		push_warning("GameManager: Unknown dimension '%s'" % dimension)
		return

	var old_value: int = relationships[character_id][dimension]
	var new_value: int = clampi(old_value + amount, -100, 100)
	relationships[character_id][dimension] = new_value

	EventBus.relationship_changed.emit(character_id, dimension, old_value, new_value)
	_check_threshold_crossing(character_id, dimension, old_value, new_value)

func get_relationship(character_id: String, dimension: String) -> int:
	if relationships.has(character_id) and relationships[character_id].has(dimension):
		return relationships[character_id][dimension]
	return 0

func get_threshold_label(character_id: String, dimension: String) -> String:
	var value: int = get_relationship(character_id, dimension)
	if value >= 75: return "devoted"
	elif value >= 50: return "close"
	elif value >= 25: return "warm"
	elif value >= -25: return "neutral"
	elif value >= -75: return "cold"
	else: return "hostile"

func check_relationship(character_id: String, dimension: String, min_value: int) -> bool:
	return get_relationship(character_id, dimension) >= min_value

func _check_threshold_crossing(char_id: String, dim: String, old_val: int, new_val: int) -> void:
	for threshold_name: String in THRESHOLDS:
		var threshold_val: int = THRESHOLDS[threshold_name]
		# Crossed upward
		if old_val < threshold_val and new_val >= threshold_val:
			EventBus.relationship_threshold_crossed.emit(char_id, dim, threshold_name, "up")
		# Crossed downward
		elif old_val >= threshold_val and new_val < threshold_val:
			EventBus.relationship_threshold_crossed.emit(char_id, dim, threshold_name, "down")

# --- Choice Tracking ---
func _on_choice_selected(choice_index: int, choice_data: Dictionary) -> void:
	choices_made.append({
		"chapter": Chapter.keys()[current_chapter],
		"phase": GamePhase.keys()[current_phase],
		"choice_index": choice_index,
		"choice_data": choice_data,
		"timestamp": Time.get_ticks_msec(),
	})

	# Apply relationship effects from choice
	if choice_data.has("relationship_effects"):
		for effect: Dictionary in choice_data["relationship_effects"]:
			modify_relationship(
				effect["character"],
				effect["dimension"],
				effect["amount"]
			)

	# Apply story flags from choice
	if choice_data.has("set_flags"):
		for flag_name: String in choice_data["set_flags"]:
			set_flag(flag_name, choice_data["set_flags"][flag_name])

func _on_chapter_started(chapter_id: String) -> void:
	match chapter_id:
		"chapter_1": current_chapter = Chapter.STONE_OCEAN_OF_TRUST
		"chapter_2": current_chapter = Chapter.GOLDEN_WINDDOWN
		"chapter_3": current_chapter = Chapter.THE_WORLD_OVER_HEAVEN
		"chapter_4": current_chapter = Chapter.PHANTOM_BLOOD_PRESSURE

# --- Save Data ---
func get_save_data() -> Dictionary:
	return {
		"current_phase": current_phase,
		"current_chapter": current_chapter,
		"story_flags": story_flags.duplicate(true),
		"relationships": relationships.duplicate(true),
		"choices_made": choices_made.duplicate(true),
		"dialogue_history": dialogue_history.duplicate(true),
		"player_name": player_name,
	}

func load_save_data(data: Dictionary) -> void:
	current_phase = data.get("current_phase", GamePhase.NONE)
	current_chapter = data.get("current_chapter", Chapter.NONE)
	story_flags = data.get("story_flags", {})
	relationships = data.get("relationships", relationships)
	choices_made = data.get("choices_made", [])
	dialogue_history = data.get("dialogue_history", [])
	player_name = data.get("player_name", "")

# --- Reset ---
func reset_all() -> void:
	current_phase = GamePhase.NONE
	current_chapter = Chapter.NONE
	story_flags.clear()
	choices_made.clear()
	dialogue_history.clear()
	player_name = ""
	relationships = {
		"jolynn": {"trust": 30, "empathy": 20, "respect": 25, "closeness": 40},
		"gio": {"trust": 35, "empathy": 25, "respect": 30, "closeness": 45},
		"ayden": {"trust": 10, "empathy": 5, "respect": 15, "closeness": 5},
		"johan": {"trust": -20, "empathy": -10, "respect": 0, "closeness": -30},
	}
