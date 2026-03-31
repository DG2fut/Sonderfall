## DialogueSystem — VN-style dialogue engine with portraits.
## Loads JSON dialogue files, manages flow, typewriter, choices, character portraits.
class_name DialogueSystem
extends Control

signal dialogue_completed()
signal choice_made(choice_index: int, choice_data: Dictionary)

# --- Nodes (must match scene tree) ---
@onready var panel: PanelContainer = $DialoguePanel
@onready var speaker_label: Label = $DialoguePanel/MarginContainer/VBoxContainer/SpeakerLabel
@onready var text_label: RichTextLabel = $DialoguePanel/MarginContainer/VBoxContainer/TextLabel
@onready var continue_indicator: Control = $DialoguePanel/ContinueIndicator
@onready var choices_container: VBoxContainer = $ChoicesContainer
@onready var narrator_panel: PanelContainer = $NarratorPanel
@onready var narrator_label: RichTextLabel = $NarratorPanel/MarginContainer/NarratorLabel
@onready var timer_bar: ProgressBar = $ChoicesContainer/TimerBar
@onready var portrait_left: TextureRect = $PortraitLeft
@onready var portrait_right: TextureRect = $PortraitRight

# --- Config ---
@export var typewriter_speed: float = 0.025  # Slightly slower for VN pacing
@export var narrator_color: Color = Color(0.6, 0.5, 0.7, 1.0)

# --- State ---
var _dialogue_data: Dictionary = {}
var _current_node_id: String = ""
var _current_node: Dictionary = {}
var _is_typing: bool = false
var _is_waiting_for_input: bool = false
var _is_showing_choices: bool = false
var _tween: Tween
var _timer_tween: Tween
var _pulse_tween: Tween
var _timed_choice_active: bool = false
var _choice_timeout_seconds: float = 12.0
var _misspelled_name_cache: String = ""
var _last_npc_speaker: String = ""

# --- Colors per character ---
const SPEAKER_COLORS: Dictionary = {
	"jolynn": Color(0.4, 0.85, 0.6),
	"gio": Color(0.95, 0.85, 0.3),
	"ayden": Color(0.55, 0.4, 0.75),
	"johan": Color(0.95, 0.3, 0.3),
	"narrator": Color(0.6, 0.5, 0.7),
	"you": Color(0.85, 0.85, 0.85),
	"???": Color(0.5, 0.5, 0.5),
	"shopkeeper": Color(0.75, 0.65, 0.4),
	"coworker": Color(0.65, 0.65, 0.65),
	"aunt": Color(0.65, 0.5, 0.5),
}

# --- Portrait spritesheets (64x64 sheets, 16x16 frames) ---
const PORTRAIT_SHEETS: Dictionary = {
	"jolynn": "res://assets/art/sprites/jolynn_spritesheet.png",
	"gio": "res://assets/art/sprites/gio_spritesheet.png",
	"ayden": "res://assets/art/sprites/ayden_spritesheet.png",
	"johan": "res://assets/art/sprites/johan_spritesheet.png",
	"shopkeeper": "res://assets/art/sprites/shopkeeper_spritesheet.png",
	"coworker": "res://assets/art/sprites/coworker_spritesheet.png",
	"aunt": "res://assets/art/sprites/aunt_spritesheet.png",
}
const PLAYER_SHEET: String = "res://assets/art/sprites/player_spritesheet.png"
const PORTRAIT_FRAME_SIZE: int = 16
var _portrait_cache: Dictionary = {}

func _ready() -> void:
	panel.visible = false
	choices_container.visible = false
	narrator_panel.visible = false
	portrait_left.visible = false
	portrait_right.visible = false
	if timer_bar:
		timer_bar.visible = false

	# Apply VN-scale font sizes
	speaker_label.add_theme_font_size_override("font_size", 30)
	speaker_label.add_theme_color_override("font_color", Color.WHITE)
	text_label.add_theme_font_size_override("normal_font_size", 24)
	text_label.add_theme_font_size_override("bold_font_size", 24)
	text_label.add_theme_font_size_override("italics_font_size", 24)
	text_label.add_theme_color_override("default_color", Color(0.88, 0.86, 0.92))
	narrator_label.add_theme_font_size_override("normal_font_size", 26)
	narrator_label.add_theme_font_size_override("italics_font_size", 26)
	narrator_label.add_theme_font_size_override("bold_font_size", 26)

	# Add a separator line between speaker name and text
	_add_speaker_separator()

	# Style the continue indicator arrow
	var arrow_label: Label = continue_indicator.get_node("Arrow")
	if arrow_label:
		arrow_label.add_theme_font_size_override("font_size", 22)
		arrow_label.add_theme_color_override("font_color", Color(0.7, 0.6, 0.85))

	# Style the dialogue panel background
	var panel_style := StyleBoxFlat.new()
	panel_style.bg_color = Color(0.06, 0.04, 0.10, 0.92)
	panel_style.border_color = Color(0.25, 0.2, 0.35, 0.6)
	panel_style.set_border_width_all(2)
	panel_style.set_corner_radius_all(8)
	panel_style.set_content_margin_all(0)
	panel.add_theme_stylebox_override("panel", panel_style)

	# Style the narrator panel background
	var narrator_style := StyleBoxFlat.new()
	narrator_style.bg_color = Color(0.05, 0.03, 0.08, 0.90)
	narrator_style.border_color = Color(0.3, 0.25, 0.4, 0.5)
	narrator_style.set_border_width_all(1)
	narrator_style.set_corner_radius_all(10)
	narrator_style.set_content_margin_all(0)
	narrator_panel.add_theme_stylebox_override("panel", narrator_style)

	# Style the timer bar
	if timer_bar:
		var timer_bg := StyleBoxFlat.new()
		timer_bg.bg_color = Color(0.15, 0.12, 0.2, 0.6)
		timer_bg.set_corner_radius_all(3)
		timer_bar.add_theme_stylebox_override("background", timer_bg)
		var timer_fill := StyleBoxFlat.new()
		timer_fill.bg_color = Color(0.7, 0.4, 0.8, 0.9)
		timer_fill.set_corner_radius_all(3)
		timer_bar.add_theme_stylebox_override("fill", timer_fill)

	EventBus.dialogue_advance_requested.connect(_on_advance_requested)

func _unhandled_input(event: InputEvent) -> void:
	if not panel.visible:
		return

	if event.is_action_pressed("advance_dialogue"):
		if _is_typing:
			_skip_typewriter()
		elif _is_waiting_for_input and not _is_showing_choices:
			_advance()
		get_viewport().set_input_as_handled()

# --- Public API ---

## Load a dialogue JSON file and start from a given node
func start_dialogue(file_path: String, start_node: String = "start") -> void:
	var file := FileAccess.open(file_path, FileAccess.READ)
	if file == null:
		push_error("DialogueSystem: Cannot open '%s'" % file_path)
		return

	var json_text: String = file.get_as_text()
	file.close()

	var parsed: Variant = JSON.parse_string(json_text)
	if parsed == null or parsed is not Dictionary:
		push_error("DialogueSystem: Invalid JSON in '%s'" % file_path)
		return

	_dialogue_data = parsed
	_current_node_id = start_node
	_last_npc_speaker = ""

	# Generate misspelled name for this dialogue session
	_misspelled_name_cache = _misspell_name(GameManager.player_name)

	panel.visible = true
	GameManager.set_phase(GameManager.GamePhase.FACE_SCENARIO)
	EventBus.dialogue_started.emit(file_path)

	_process_node()

## Stop dialogue and clean up
func end_dialogue() -> void:
	panel.visible = false
	choices_container.visible = false
	narrator_panel.visible = false
	portrait_left.visible = false
	portrait_right.visible = false
	speaker_label.visible = true
	_is_typing = false
	_is_waiting_for_input = false
	_is_showing_choices = false
	_dialogue_data.clear()
	_stop_pulse()

	GameManager.set_phase(GameManager.GamePhase.EXPLORE)
	EventBus.dialogue_ended.emit()
	dialogue_completed.emit()

# --- Name Misspelling ---

## Generate a misspelled version of the player's name (for the coffee cup gag)
func _misspell_name(pname: String) -> String:
	if pname.length() < 2:
		return pname + "e"
	var chars: PackedStringArray = PackedStringArray()
	for c: String in pname:
		chars.append(c)
	# Swap two adjacent characters
	var i: int = randi_range(0, chars.size() - 2)
	var temp: String = chars[i]
	chars[i] = chars[i + 1]
	chars[i + 1] = temp
	return "".join(chars)

# --- Portrait Management ---

func _get_portrait_texture(speaker_key: String) -> Texture2D:
	if _portrait_cache.has(speaker_key):
		return _portrait_cache[speaker_key]

	var sheet_path: String = ""
	if speaker_key == "you" or speaker_key == "[name]":
		sheet_path = PLAYER_SHEET
	elif PORTRAIT_SHEETS.has(speaker_key):
		sheet_path = PORTRAIT_SHEETS[speaker_key]
	else:
		return null

	var base_tex: Texture2D = load(sheet_path)
	if base_tex == null:
		return null

	var atlas := AtlasTexture.new()
	atlas.atlas = base_tex
	# Use first frame (top-left 16x16) as the portrait
	atlas.region = Rect2(0, 0, PORTRAIT_FRAME_SIZE, PORTRAIT_FRAME_SIZE)
	_portrait_cache[speaker_key] = atlas
	return atlas

func _update_portraits(speaker: String) -> void:
	var speaker_key: String = speaker.to_lower().replace("[name]", "you")
	var is_player: bool = speaker_key == "you" or speaker == "[NAME]"
	var is_narrator: bool = speaker_key == "narrator" or speaker == ""

	if is_narrator:
		_dim_portrait(portrait_left)
		_dim_portrait(portrait_right)
		return

	# Player portrait always on the right
	var player_tex: Texture2D = _get_portrait_texture("you")
	if player_tex:
		portrait_right.texture = player_tex
		portrait_right.visible = true

	# Track the current NPC speaker for the left portrait
	if not is_player and PORTRAIT_SHEETS.has(speaker_key):
		_last_npc_speaker = speaker_key

	# NPC portrait on the left
	if _last_npc_speaker != "":
		var npc_tex: Texture2D = _get_portrait_texture(_last_npc_speaker)
		if npc_tex:
			portrait_left.texture = npc_tex
			portrait_left.visible = true

	# Highlight the active speaker, dim the other
	if is_player:
		_highlight_portrait(portrait_right)
		_dim_portrait(portrait_left)
	else:
		_highlight_portrait(portrait_left)
		_dim_portrait(portrait_right)

func _highlight_portrait(tex_rect: TextureRect) -> void:
	if not tex_rect.visible:
		return
	var tw := create_tween()
	tw.tween_property(tex_rect, "modulate", Color(1, 1, 1, 1), 0.2)

func _dim_portrait(tex_rect: TextureRect) -> void:
	if not tex_rect.visible:
		return
	var tw := create_tween()
	tw.tween_property(tex_rect, "modulate", Color(0.4, 0.4, 0.5, 0.5), 0.2)

func _hide_portraits() -> void:
	portrait_left.visible = false
	portrait_right.visible = false

# --- Speaker Separator ---

var _separator: ColorRect

func _add_speaker_separator() -> void:
	# A thin colored line below the speaker name for a polished VN look
	var vbox: VBoxContainer = speaker_label.get_parent()
	_separator = ColorRect.new()
	_separator.custom_minimum_size = Vector2(0, 2)
	_separator.color = Color(0.4, 0.3, 0.6, 0.5)
	_separator.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	# Insert after speaker_label (index 1)
	vbox.add_child(_separator)
	vbox.move_child(_separator, 1)

func _update_separator_color(speaker_color: Color) -> void:
	if _separator:
		_separator.color = Color(speaker_color.r, speaker_color.g, speaker_color.b, 0.4)

# --- Continue Indicator Pulse ---

func _start_pulse() -> void:
	_stop_pulse()
	continue_indicator.modulate.a = 1.0
	_pulse_tween = create_tween().set_loops()
	_pulse_tween.tween_property(continue_indicator, "modulate:a", 0.3, 0.6)
	_pulse_tween.tween_property(continue_indicator, "modulate:a", 1.0, 0.6)

func _stop_pulse() -> void:
	if _pulse_tween and _pulse_tween.is_valid():
		_pulse_tween.kill()
	continue_indicator.modulate.a = 1.0

# --- Internal Flow ---

func _process_node() -> void:
	if not _dialogue_data.has(_current_node_id):
		end_dialogue()
		return

	_current_node = _dialogue_data[_current_node_id]

	# Check conditions
	if _current_node.has("condition"):
		if not _evaluate_condition(_current_node["condition"]):
			_current_node_id = _current_node.get("condition_fail", _current_node.get("next", ""))
			if _current_node_id == "":
				end_dialogue()
			else:
				_process_node()
			return

	# Set story flags if specified
	if _current_node.has("set_flags"):
		for flag_name: String in _current_node["set_flags"]:
			GameManager.set_flag(flag_name, _current_node["set_flags"][flag_name])

	# Apply relationship effects (non-choice, automatic)
	if _current_node.has("relationship_effects"):
		for effect: Dictionary in _current_node["relationship_effects"]:
			GameManager.modify_relationship(effect["character"], effect["dimension"], effect["amount"])

	# Change phase if specified
	if _current_node.has("phase"):
		match _current_node["phase"]:
			"face_scenario": GameManager.set_phase(GameManager.GamePhase.FACE_SCENARIO)
			"make_choice": GameManager.set_phase(GameManager.GamePhase.MAKE_CHOICE)
			"see_consequence": GameManager.set_phase(GameManager.GamePhase.SEE_CONSEQUENCE)
			"perspective_shift": GameManager.set_phase(GameManager.GamePhase.PERSPECTIVE_SHIFT)
			"reflection": GameManager.set_phase(GameManager.GamePhase.REFLECTION)

	# Handle node type
	var node_type: String = _current_node.get("type", "dialogue")

	match node_type:
		"dialogue":
			_show_dialogue_line()
		"narrator":
			_show_narrator_line()
		"choice":
			_show_choices()
		"end":
			end_dialogue()
		"scene_change":
			var scene_path: String = _current_node.get("scene", "")
			end_dialogue()
			if scene_path != "":
				EventBus.scene_transition_requested.emit(scene_path, _current_node.get("spawn", ""))

func _show_dialogue_line() -> void:
	var speaker: String = _current_node.get("speaker", "")
	var text: String = _current_node.get("text", "")

	# Process text variables
	text = _process_text(text)

	# Handle [NAME] as speaker — replace with player name
	var display_speaker: String = speaker
	if speaker == "[NAME]":
		display_speaker = GameManager.player_name.to_upper() if GameManager.player_name != "" else "YOU"

	speaker_label.text = display_speaker.to_upper()
	var color_key: String = speaker.to_lower().replace("[name]", "you")
	var speaker_color: Color = SPEAKER_COLORS.get(color_key, Color.WHITE)
	speaker_label.add_theme_color_override("font_color", speaker_color)
	_update_separator_color(speaker_color)
	if _separator:
		_separator.visible = true

	narrator_panel.visible = false
	panel.visible = true
	speaker_label.visible = true
	continue_indicator.visible = false
	_stop_pulse()

	# Update character portraits
	_update_portraits(speaker)

	_play_typewriter(text)

	EventBus.dialogue_line_shown.emit(speaker, text)
	GameManager.dialogue_history.append({"speaker": speaker, "text": text})

func _show_narrator_line() -> void:
	var text: String = _current_node.get("text", "")
	var mood: String = _current_node.get("mood", "dry")
	text = _process_text(text)

	# Narrator uses the same bottom dialogue panel (proper VN style)
	narrator_panel.visible = false
	panel.visible = true
	speaker_label.visible = false
	if _separator:
		_separator.visible = false
	continue_indicator.visible = false
	_stop_pulse()

	# Dim portraits during narration
	_update_portraits("")

	# Italic text in the main text label to distinguish from dialogue
	_play_typewriter("[i]%s[/i]" % text)

	EventBus.narrator_comment.emit(text, mood)
	GameManager.dialogue_history.append({"speaker": "NARRATOR", "text": text, "mood": mood})

func _show_choices() -> void:
	_is_showing_choices = true
	choices_container.visible = true

	# Clear old choices
	for child: Node in choices_container.get_children():
		if child is Button:
			child.queue_free()

	var choices: Array = _current_node.get("choices", [])
	var is_timed: bool = _current_node.get("timed", false)
	var valid_choices: Array = []

	# Filter by conditions
	for choice: Dictionary in choices:
		if choice.has("condition"):
			if not _evaluate_condition(choice["condition"]):
				continue
		valid_choices.append(choice)

	# Create styled choice buttons
	for i: int in range(valid_choices.size()):
		var choice: Dictionary = valid_choices[i]
		var btn := Button.new()
		var choice_text: String = _process_text(choice.get("text", "..."))
		btn.text = choice_text
		btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		btn.custom_minimum_size = Vector2(500, 44)

		# VN-style button appearance
		btn.add_theme_font_size_override("font_size", 22)
		btn.add_theme_color_override("font_color", Color(0.85, 0.85, 0.9))
		btn.add_theme_color_override("font_hover_color", Color(1.0, 1.0, 1.0))
		btn.add_theme_color_override("font_focus_color", Color(0.95, 0.8, 1.0))
		btn.add_theme_color_override("font_pressed_color", Color(0.7, 0.6, 0.8))

		# Style the button flat look
		var normal_style := StyleBoxFlat.new()
		normal_style.bg_color = Color(0.12, 0.10, 0.18, 0.85)
		normal_style.border_color = Color(0.3, 0.25, 0.4, 0.6)
		normal_style.set_border_width_all(1)
		normal_style.set_corner_radius_all(4)
		normal_style.set_content_margin_all(12)
		btn.add_theme_stylebox_override("normal", normal_style)

		var hover_style := StyleBoxFlat.new()
		hover_style.bg_color = Color(0.18, 0.14, 0.28, 0.95)
		hover_style.border_color = Color(0.5, 0.4, 0.7, 0.9)
		hover_style.set_border_width_all(2)
		hover_style.set_corner_radius_all(4)
		hover_style.set_content_margin_all(12)
		btn.add_theme_stylebox_override("hover", hover_style)

		var focus_style := hover_style.duplicate()
		btn.add_theme_stylebox_override("focus", focus_style)

		var pressed_style := StyleBoxFlat.new()
		pressed_style.bg_color = Color(0.1, 0.08, 0.16, 0.95)
		pressed_style.border_color = Color(0.4, 0.3, 0.6, 0.7)
		pressed_style.set_border_width_all(1)
		pressed_style.set_corner_radius_all(4)
		pressed_style.set_content_margin_all(12)
		btn.add_theme_stylebox_override("pressed", pressed_style)

		btn.pressed.connect(_on_choice_pressed.bind(i, choice))
		choices_container.add_child(btn)

		# Fade in animation
		btn.modulate.a = 0.0
		var tween := create_tween()
		tween.tween_property(btn, "modulate:a", 1.0, 0.2).set_delay(i * 0.1)

	# Focus first button
	await get_tree().process_frame
	var first_btn: Button = null
	for child: Node in choices_container.get_children():
		if child is Button:
			first_btn = child
			break
	if first_btn:
		first_btn.grab_focus()

	# Timed choice
	if is_timed:
		_start_timed_choice(_current_node.get("timeout", _choice_timeout_seconds))

	EventBus.dialogue_choice_presented.emit(valid_choices)

func _on_choice_pressed(index: int, choice_data: Dictionary) -> void:
	_is_showing_choices = false
	choices_container.visible = false
	_stop_timed_choice()
	AudioManager.play_sfx("click", -8.0)

	EventBus.dialogue_choice_selected.emit(index, choice_data)
	choice_made.emit(index, choice_data)

	# Navigate to next node
	_current_node_id = choice_data.get("next", "")
	if _current_node_id == "":
		end_dialogue()
	else:
		_process_node()

# --- Timed Choices ---

func _start_timed_choice(duration: float) -> void:
	_timed_choice_active = true
	if timer_bar:
		timer_bar.visible = true
		timer_bar.max_value = duration
		timer_bar.value = duration

		_timer_tween = create_tween()
		_timer_tween.tween_property(timer_bar, "value", 0.0, duration)
		_timer_tween.tween_callback(_on_timed_choice_expired)

	EventBus.timed_choice_started.emit(duration)

func _stop_timed_choice() -> void:
	_timed_choice_active = false
	if _timer_tween and _timer_tween.is_valid():
		_timer_tween.kill()
	if timer_bar:
		timer_bar.visible = false

func _on_timed_choice_expired() -> void:
	if not _timed_choice_active:
		return

	# Silence IS the choice — pick the "silence" option or last option
	var silence_choice: Dictionary = {}
	var choices: Array = _current_node.get("choices", [])
	for choice: Dictionary in choices:
		if choice.get("is_silence", false):
			silence_choice = choice
			break

	if silence_choice.is_empty() and choices.size() > 0:
		silence_choice = choices[choices.size() - 1]

	_is_showing_choices = false
	choices_container.visible = false
	_timed_choice_active = false
	if timer_bar:
		timer_bar.visible = false

	EventBus.timed_choice_expired.emit()

	_current_node_id = silence_choice.get("next", "")
	if _current_node_id == "":
		end_dialogue()
	else:
		_process_node()

# --- Typewriter ---

func _play_typewriter(text: String) -> void:
	_is_typing = true
	_is_waiting_for_input = false

	text_label.text = text
	text_label.visible_ratio = 0.0

	# Subtle blip when new text appears
	AudioManager.play_sfx("text_blip", -10.0)

	if _tween and _tween.is_valid():
		_tween.kill()

	var duration: float = text.length() * typewriter_speed
	_tween = create_tween()
	_tween.tween_property(text_label, "visible_ratio", 1.0, duration)
	await _tween.finished

	_is_typing = false
	_is_waiting_for_input = true
	if not _current_node.has("choices"):
		continue_indicator.visible = true
		_start_pulse()

func _skip_typewriter() -> void:
	if _tween and _tween.is_valid():
		_tween.kill()
	text_label.visible_ratio = 1.0
	_is_typing = false
	_is_waiting_for_input = true
	if not _current_node.has("choices"):
		continue_indicator.visible = true
		_start_pulse()

# --- Advance ---

func _advance() -> void:
	_is_waiting_for_input = false
	continue_indicator.visible = false
	_stop_pulse()
	AudioManager.play_sfx("click", -12.0)

	var next_id: String = _current_node.get("next", "")

	# If this node has choices, don't auto-advance
	if _current_node.has("choices"):
		_show_choices()
		return

	if next_id == "" or next_id == "end":
		end_dialogue()
		return

	_current_node_id = next_id
	_process_node()

func _on_advance_requested() -> void:
	if _is_typing:
		_skip_typewriter()
	elif _is_waiting_for_input and not _is_showing_choices:
		_advance()

# --- Condition Evaluation ---

func _evaluate_condition(condition: Dictionary) -> bool:
	var type: String = condition.get("type", "flag")

	match type:
		"flag":
			var flag: String = condition.get("flag", "")
			var expected: Variant = condition.get("value", true)
			return GameManager.check_flag(flag, expected)
		"relationship":
			var char_id: String = condition.get("character", "")
			var dimension: String = condition.get("dimension", "trust")
			var min_val: int = condition.get("min_value", 0)
			return GameManager.check_relationship(char_id, dimension, min_val)
		"not_flag":
			var flag: String = condition.get("flag", "")
			return not GameManager.has_flag(flag)
		"flag_any":
			# Returns true if ANY of the listed flags are set
			var flags: Array = condition.get("flags", [])
			for f: String in flags:
				if GameManager.has_flag(f):
					return true
			return false
		"flag_all":
			# Returns true if ALL of the listed flags are set
			var flags: Array = condition.get("flags", [])
			for f: String in flags:
				if not GameManager.has_flag(f):
					return false
			return true
		_:
			return true

# --- Text Processing ---

func _process_text(text: String) -> String:
	# Replace player name
	if "[NAME]" in text:
		text = text.replace("[NAME]", GameManager.player_name if GameManager.player_name != "" else "you")

	# Replace misspelled name (coffee cup gag)
	if "[MISSPELLED_NAME]" in text:
		text = text.replace("[MISSPELLED_NAME]", _misspelled_name_cache if _misspelled_name_cache != "" else "???")

	# Replace relationship-aware text markers
	if "{" in text:
		for char_id: String in GameManager.relationships:
			var threshold: String = GameManager.get_threshold_label(char_id, "trust")
			text = text.replace("{%s_trust}" % char_id, threshold)
			text = text.replace("{%s_closeness}" % char_id,
				GameManager.get_threshold_label(char_id, "closeness"))
	return text
