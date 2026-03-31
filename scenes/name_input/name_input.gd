## NameInput — VN-style name entry before Chapter 1.
extends Control

@onready var narrator_label: RichTextLabel = $NarratorPanel/MarginContainer/NarratorLabel
@onready var name_input: LineEdit = $CenterContainer/VBoxContainer/NameInput
@onready var submit_btn: Button = $CenterContainer/VBoxContainer/SubmitButton
@onready var narrator_panel: PanelContainer = $NarratorPanel

const RESERVED_NAMES: PackedStringArray = ["jolynn", "gio", "ayden", "johan"]
const MAX_NAME_LENGTH: int = 20

func _ready() -> void:
	# Style the narrator label
	narrator_label.add_theme_font_size_override("normal_font_size", 26)
	narrator_label.add_theme_font_size_override("italics_font_size", 26)

	# Style the narrator panel background
	var panel_style := StyleBoxFlat.new()
	panel_style.bg_color = Color(0.05, 0.03, 0.08, 0.90)
	panel_style.border_color = Color(0.3, 0.25, 0.4, 0.5)
	panel_style.set_border_width_all(1)
	panel_style.set_corner_radius_all(10)
	panel_style.set_content_margin_all(0)
	narrator_panel.add_theme_stylebox_override("panel", panel_style)

	# Style the input field
	name_input.add_theme_font_size_override("font_size", 24)
	submit_btn.add_theme_font_size_override("font_size", 22)

	# Style submit button
	var normal_style := StyleBoxFlat.new()
	normal_style.bg_color = Color(0.12, 0.10, 0.18, 0.85)
	normal_style.border_color = Color(0.3, 0.25, 0.4, 0.6)
	normal_style.set_border_width_all(1)
	normal_style.set_corner_radius_all(6)
	normal_style.set_content_margin_all(12)
	submit_btn.add_theme_stylebox_override("normal", normal_style)

	var hover_style := StyleBoxFlat.new()
	hover_style.bg_color = Color(0.18, 0.14, 0.28, 0.95)
	hover_style.border_color = Color(0.5, 0.4, 0.7, 0.9)
	hover_style.set_border_width_all(2)
	hover_style.set_corner_radius_all(6)
	hover_style.set_content_margin_all(12)
	submit_btn.add_theme_stylebox_override("hover", hover_style)
	submit_btn.add_theme_stylebox_override("focus", hover_style.duplicate())

	# Dark screen with fade in
	SceneManager.cut_to_black()
	await get_tree().create_timer(0.3).timeout
	await SceneManager.fade_from_black(1.0)

	# Show narrator prompt
	_show_narrator("Before we start. What's your name?")
	await get_tree().create_timer(1.5).timeout

	# Show input field
	name_input.visible = true
	name_input.max_length = 30
	name_input.grab_focus()

	submit_btn.pressed.connect(_on_submit)
	name_input.text_submitted.connect(func(_text: String) -> void: _on_submit())

func _on_submit() -> void:
	var entered: String = name_input.text.strip_edges()

	# Empty name
	if entered == "":
		_show_narrator("...okay. Mysterious. I'll just call you \"hey you\" until you figure it out.")
		name_input.text = ""
		name_input.grab_focus()
		return

	# Reserved character names
	if entered.to_lower() in RESERVED_NAMES:
		_show_narrator("That's... someone else's name. You'll meet them soon. Try again.")
		name_input.text = ""
		name_input.grab_focus()
		return

	# Single letter
	if entered.length() == 1:
		_show_narrator("One letter. Bold choice.")
		await get_tree().create_timer(1.5).timeout

	# Very long name
	elif entered.length() > MAX_NAME_LENGTH:
		_show_narrator("Your parents must've really hated birthday cakes.")
		await get_tree().create_timer(1.5).timeout

	# Valid name — store and proceed
	GameManager.player_name = entered

	_show_narrator("%s. Got it. Don't worry, nobody's gonna spell it right anyway." % entered)
	name_input.visible = false
	submit_btn.visible = false

	await get_tree().create_timer(2.5).timeout

	# Transition to Chapter 1
	EventBus.chapter_started.emit("chapter_1")
	SceneManager.change_scene("res://scenes/chapter_1/coffee_shop.tscn")

func _show_narrator(text: String) -> void:
	narrator_panel.visible = true
	narrator_label.text = "[i]%s[/i]" % text
