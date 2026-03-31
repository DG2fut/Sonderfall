## AudioManager — Music crossfading + SFX pooling.
## Usage: AudioManager.play_music("coffee_shop") / AudioManager.play_sfx("click")
class_name AudioManagerClass
extends Node

const MUSIC_PATH: String = "res://assets/audio/music/"
const SFX_PATH: String = "res://assets/audio/sfx/"
const SFX_POOL_SIZE: int = 8

var _music_a: AudioStreamPlayer
var _music_b: AudioStreamPlayer
var _active_music: AudioStreamPlayer
var _sfx_pool: Array[AudioStreamPlayer] = []
var _sfx_index: int = 0
var _current_track: String = ""
var _music_tween: Tween

func _ready() -> void:
	# Music players
	_music_a = AudioStreamPlayer.new()
	_music_a.bus = "Music"
	_music_a.volume_db = 0.0
	add_child(_music_a)
	
	_music_b = AudioStreamPlayer.new()
	_music_b.bus = "Music"
	_music_b.volume_db = -80.0
	add_child(_music_b)
	
	_active_music = _music_a
	
	# SFX pool
	for i: int in range(SFX_POOL_SIZE):
		var player := AudioStreamPlayer.new()
		player.bus = "SFX"
		add_child(player)
		_sfx_pool.append(player)
	
	# Connect to EventBus
	EventBus.play_music.connect(_on_play_music)
	EventBus.play_sfx.connect(_on_play_sfx)
	EventBus.stop_music.connect(_on_stop_music)

func _on_play_music(track_name: String, fade_duration: float = 1.5) -> void:
	play_music(track_name, fade_duration)

func _on_play_sfx(sfx_name: String) -> void:
	play_sfx(sfx_name)

func _on_stop_music(fade_duration: float = 1.0) -> void:
	stop_music(fade_duration)

## Play a music track with crossfade. If same track, does nothing.
func play_music(track_name: String, fade_duration: float = 1.5) -> void:
	if track_name == _current_track:
		return
	
	var path: String = MUSIC_PATH + track_name + ".ogg"
	if not ResourceLoader.exists(path):
		# Try .mp3 fallback
		path = MUSIC_PATH + track_name + ".mp3"
		if not ResourceLoader.exists(path):
			push_warning("AudioManager: Track '%s' not found" % track_name)
			return
	
	var stream: AudioStream = load(path)
	_current_track = track_name
	
	var old_player: AudioStreamPlayer = _active_music
	var new_player: AudioStreamPlayer = _music_b if _active_music == _music_a else _music_a
	
	new_player.stream = stream
	new_player.volume_db = -80.0
	new_player.play()
	
	if _music_tween and _music_tween.is_valid():
		_music_tween.kill()
	
	_music_tween = create_tween().set_parallel(true)
	_music_tween.tween_property(old_player, "volume_db", -80.0, fade_duration)
	_music_tween.tween_property(new_player, "volume_db", 0.0, fade_duration)
	_music_tween.chain().tween_callback(old_player.stop)
	
	_active_music = new_player

## Stop music with fade
func stop_music(fade_duration: float = 1.0) -> void:
	if _music_tween and _music_tween.is_valid():
		_music_tween.kill()
	
	_music_tween = create_tween()
	_music_tween.tween_property(_active_music, "volume_db", -80.0, fade_duration)
	_music_tween.tween_callback(_active_music.stop)
	_current_track = ""

## Play a one-shot SFX from the pool
func play_sfx(sfx_name: String, volume_db: float = 0.0) -> void:
	var path: String = SFX_PATH + sfx_name + ".wav"
	if not ResourceLoader.exists(path):
		path = SFX_PATH + sfx_name + ".ogg"
		if not ResourceLoader.exists(path):
			push_warning("AudioManager: SFX '%s' not found" % sfx_name)
			return
	
	var stream: AudioStream = load(path)
	var player: AudioStreamPlayer = _sfx_pool[_sfx_index]
	player.stream = stream
	player.volume_db = volume_db
	player.play()
	_sfx_index = (_sfx_index + 1) % SFX_POOL_SIZE

## Set volume for a bus (0.0 to 1.0)
func set_bus_volume(bus_name: String, linear: float) -> void:
	var bus_idx: int = AudioServer.get_bus_index(bus_name)
	if bus_idx >= 0:
		AudioServer.set_bus_volume_db(bus_idx, linear_to_db(clampf(linear, 0.0, 1.0)))

## Get volume for a bus (returns 0.0 to 1.0)
func get_bus_volume(bus_name: String) -> float:
	var bus_idx: int = AudioServer.get_bus_index(bus_name)
	if bus_idx >= 0:
		return db_to_linear(AudioServer.get_bus_volume_db(bus_idx))
	return 1.0
