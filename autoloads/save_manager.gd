## SaveManager — Persistence using store_var/get_var.
## Works identically on PC and Android (user:// is sandboxed on both).
class_name SaveManagerClass
extends Node

const SAVE_VERSION: int = 1
const MAX_SLOTS: int = 5  # Slot 0 = autosave, 1-4 = manual
const SETTINGS_PATH: String = "user://settings.cfg"

var settings: ConfigFile = ConfigFile.new()

func _ready() -> void:
	_load_settings()
	EventBus.save_requested.connect(save_game)
	EventBus.load_requested.connect(load_game)

# --- Save ---
func save_game(slot: int = 0) -> bool:
	var save_data: Dictionary = {
		"save_version": SAVE_VERSION,
		"timestamp": Time.get_datetime_string_from_system(),
		"game_data": GameManager.get_save_data(),
		"current_scene": _get_current_scene_path(),
	}
	
	var path: String = _get_save_path(slot)
	var file := FileAccess.open(path, FileAccess.WRITE)
	if file == null:
		push_error("SaveManager: Cannot write to '%s' — %s" % [path, FileAccess.get_open_error()])
		return false
	
	file.store_var(save_data)
	file.close()
	return true

# --- Load ---
func load_game(slot: int = 0) -> bool:
	var path: String = _get_save_path(slot)
	if not FileAccess.file_exists(path):
		push_warning("SaveManager: No save file at slot %d" % slot)
		return false
	
	var file := FileAccess.open(path, FileAccess.READ)
	if file == null:
		push_error("SaveManager: Cannot read '%s'" % path)
		return false
	
	var save_data: Variant = file.get_var()
	file.close()
	
	if save_data is not Dictionary:
		push_error("SaveManager: Corrupted save data at slot %d" % slot)
		return false
	
	# Version migration (future-proofing)
	var version: int = save_data.get("save_version", 0)
	if version < SAVE_VERSION:
		save_data = _migrate_save(save_data, version)
	
	GameManager.load_save_data(save_data.get("game_data", {}))
	
	var scene_path: String = save_data.get("current_scene", "")
	if scene_path != "":
		SceneManager.change_scene(scene_path)
	
	return true

# --- Auto-save ---
func auto_save() -> void:
	save_game(0)

# --- Save Info (for UI without full load) ---
func get_save_info(slot: int) -> Dictionary:
	var path: String = _get_save_path(slot)
	if not FileAccess.file_exists(path):
		return {}
	
	var file := FileAccess.open(path, FileAccess.READ)
	if file == null:
		return {}
	
	var data: Variant = file.get_var()
	file.close()
	
	if data is not Dictionary:
		return {}
	
	return {
		"exists": true,
		"timestamp": data.get("timestamp", "Unknown"),
		"chapter": data.get("game_data", {}).get("current_chapter", 0),
	}

func has_save(slot: int) -> bool:
	return FileAccess.file_exists(_get_save_path(slot))

func has_any_save() -> bool:
	for i: int in range(MAX_SLOTS):
		if has_save(i):
			return true
	return false

# --- Delete ---
func delete_save(slot: int) -> void:
	var path: String = _get_save_path(slot)
	if FileAccess.file_exists(path):
		DirAccess.remove_absolute(path)

# --- Settings ---
func save_setting(section: String, key: String, value: Variant) -> void:
	settings.set_value(section, key, value)
	settings.save(SETTINGS_PATH)

func get_setting(section: String, key: String, default: Variant = null) -> Variant:
	return settings.get_value(section, key, default)

func _load_settings() -> void:
	if FileAccess.file_exists(SETTINGS_PATH):
		settings.load(SETTINGS_PATH)

# --- Helpers ---
func _get_save_path(slot: int) -> String:
	return "user://sonderfall_save_%d.dat" % slot

func _get_current_scene_path() -> String:
	var current: Node = get_tree().current_scene
	if current and current.scene_file_path:
		return current.scene_file_path
	return ""

func _migrate_save(data: Dictionary, from_version: int) -> Dictionary:
	# Future: add migration steps as save format evolves
	# if from_version < 2: data = _migrate_v1_to_v2(data)
	data["save_version"] = SAVE_VERSION
	return data

# --- Android lifecycle ---
func _notification(what: int) -> void:
	match what:
		NOTIFICATION_APPLICATION_PAUSED:
			auto_save()
		NOTIFICATION_WM_CLOSE_REQUEST:
			auto_save()
