## MainMenu — VN-style title screen.
extends Control

@onready var new_game_btn: Button = $VBoxContainer/NewGameButton
@onready var continue_btn: Button = $VBoxContainer/ContinueButton
@onready var settings_btn: Button = $VBoxContainer/SettingsButton
@onready var quit_btn: Button = $VBoxContainer/QuitButton
@onready var title_label: Label = $TitleLabel
@onready var subtitle_label: Label = $SubtitleLabel
@onready var version_label: Label = $VersionLabel

func _ready() -> void:
	AudioManager.play_music("main_theme")

	# Hide quit on Android
	if OS.get_name() == "Android":
		quit_btn.visible = false

	# Hide continue if no save
	continue_btn.visible = SaveManager.has_any_save()

	# Connect buttons
	new_game_btn.pressed.connect(_on_new_game)
	continue_btn.pressed.connect(_on_continue)
	settings_btn.pressed.connect(_on_settings)
	quit_btn.pressed.connect(_on_quit)

	# Style title
	title_label.add_theme_font_size_override("font_size", 72)
	title_label.add_theme_color_override("font_color", Color(0.85, 0.75, 0.95))
	subtitle_label.add_theme_font_size_override("font_size", 20)
	subtitle_label.add_theme_color_override("font_color", Color(0.5, 0.45, 0.6))

	# Style buttons
	for btn: Button in [new_game_btn, continue_btn, settings_btn, quit_btn]:
		btn.add_theme_font_size_override("font_size", 26)
		_style_menu_button(btn)

	# Version label
	version_label.text = "v0.2.0"
	version_label.add_theme_font_size_override("font_size", 16)
	version_label.add_theme_color_override("font_color", Color(0.3, 0.3, 0.35))

	# Focus first available button
	new_game_btn.grab_focus()

	# Fade in
	modulate.a = 0.0
	var tween := create_tween()
	tween.tween_property(self, "modulate:a", 1.0, 1.2)

func _style_menu_button(btn: Button) -> void:
	var normal_style := StyleBoxFlat.new()
	normal_style.bg_color = Color(0.1, 0.08, 0.15, 0.7)
	normal_style.border_color = Color(0.3, 0.25, 0.4, 0.5)
	normal_style.set_border_width_all(1)
	normal_style.set_corner_radius_all(6)
	normal_style.set_content_margin_all(12)
	btn.add_theme_stylebox_override("normal", normal_style)

	var hover_style := StyleBoxFlat.new()
	hover_style.bg_color = Color(0.15, 0.12, 0.25, 0.9)
	hover_style.border_color = Color(0.5, 0.4, 0.7, 0.8)
	hover_style.set_border_width_all(2)
	hover_style.set_corner_radius_all(6)
	hover_style.set_content_margin_all(12)
	btn.add_theme_stylebox_override("hover", hover_style)
	btn.add_theme_stylebox_override("focus", hover_style.duplicate())

	var pressed_style := StyleBoxFlat.new()
	pressed_style.bg_color = Color(0.08, 0.06, 0.12, 0.9)
	pressed_style.border_color = Color(0.4, 0.3, 0.5, 0.6)
	pressed_style.set_border_width_all(1)
	pressed_style.set_corner_radius_all(6)
	pressed_style.set_content_margin_all(12)
	btn.add_theme_stylebox_override("pressed", pressed_style)

	btn.add_theme_color_override("font_color", Color(0.8, 0.75, 0.9))
	btn.add_theme_color_override("font_hover_color", Color(1.0, 0.95, 1.0))
	btn.add_theme_color_override("font_focus_color", Color(0.95, 0.85, 1.0))

func _on_new_game() -> void:
	GameManager.reset_all()
	EventBus.game_started.emit()
	SceneManager.change_scene("res://scenes/name_input/name_input.tscn")

func _on_continue() -> void:
	SaveManager.load_game(0)

func _on_settings() -> void:
	pass  # TODO: Settings menu

func _on_quit() -> void:
	get_tree().quit()
