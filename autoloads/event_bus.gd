## EventBus — Global signal hub for cross-system communication.
## Access from anywhere: EventBus.signal_name.emit(args)
class_name EventBusClass
extends Node

# --- Dialogue Signals ---
signal dialogue_started(dialogue_id: String)
signal dialogue_line_shown(speaker: String, text: String)
signal dialogue_choice_presented(choices: Array)
signal dialogue_choice_selected(choice_index: int, choice_data: Dictionary)
signal dialogue_ended()
signal dialogue_advance_requested()

# --- Relationship Signals (hidden from player, used internally) ---
signal relationship_changed(character_id: String, dimension: String, old_value: int, new_value: int)
signal relationship_threshold_crossed(character_id: String, dimension: String, threshold: String, direction: String)

# --- Story Signals ---
signal story_flag_set(flag_name: String, value: Variant)
signal chapter_started(chapter_id: String)
signal chapter_completed(chapter_id: String)
signal scenario_phase_changed(phase: String)
signal perspective_shift_started(character_id: String)
signal perspective_shift_ended()

# --- Scene Signals ---
signal scene_transition_requested(scene_path: String, spawn_point: String)
signal scene_ready()

# --- Game Flow ---
signal game_started()
signal game_paused()
signal game_resumed()
signal save_requested(slot: int)
signal load_requested(slot: int)

# --- UI Signals ---
signal narrator_comment(text: String, mood: String)
signal interaction_prompt_show(text: String)
signal interaction_prompt_hide()
signal timed_choice_started(duration: float)
signal timed_choice_expired()

# --- Audio Signals ---
signal play_music(track_name: String, fade_duration: float)
signal play_sfx(sfx_name: String)
signal stop_music(fade_duration: float)
