## Player — 16x16 top-down character with interaction detection.
## Freeze during dialogue, interact with NPCs via Area2D overlap.
class_name Player
extends CharacterBody2D

@export var speed: float = 80.0  # Slower for a narrative game — deliberate movement

@onready var sprite: AnimatedSprite2D = $AnimatedSprite2D
@onready var interaction_area: Area2D = $InteractionArea
@onready var interaction_raycast: RayCast2D = $InteractionRaycast

var _current_interactable: Node = null
var _facing_direction: Vector2 = Vector2.DOWN
var _is_frozen: bool = false

func _ready() -> void:
	interaction_area.body_entered.connect(_on_interaction_body_entered)
	interaction_area.body_exited.connect(_on_interaction_body_exited)
	
	EventBus.dialogue_started.connect(func(_id: String) -> void: freeze())
	EventBus.dialogue_ended.connect(func() -> void: unfreeze())
	EventBus.scenario_phase_changed.connect(_on_phase_changed)

func _physics_process(_delta: float) -> void:
	if _is_frozen or not GameManager.player_can_move:
		velocity = Vector2.ZERO
		_update_animation("idle")
		return
	
	# Get input
	var direction: Vector2 = Input.get_vector("move_left", "move_right", "move_up", "move_down")
	
	if direction.length() > 0:
		direction = direction.normalized()
		velocity = direction * speed
		_facing_direction = direction
		_update_raycast_direction()
		_update_animation("walk")
	else:
		velocity = velocity.move_toward(Vector2.ZERO, speed * 0.5)
		_update_animation("idle")
	
	move_and_slide()

func _unhandled_input(event: InputEvent) -> void:
	if _is_frozen or not GameManager.player_can_move:
		return
	
	if event.is_action_pressed("interact"):
		_try_interact()

# --- Interaction ---

func _try_interact() -> void:
	if _current_interactable and _current_interactable.has_method("interact"):
		_current_interactable.interact()
		return
	
	# Fallback: check raycast
	if interaction_raycast.is_colliding():
		var collider: Object = interaction_raycast.get_collider()
		if collider is Node and collider.has_method("interact"):
			collider.interact()

func _on_interaction_body_entered(body: Node2D) -> void:
	if body.has_method("interact"):
		_current_interactable = body
		EventBus.interaction_prompt_show.emit(_get_prompt_text(body))

func _on_interaction_body_exited(body: Node2D) -> void:
	if body == _current_interactable:
		_current_interactable = null
		EventBus.interaction_prompt_hide.emit()

func _get_prompt_text(body: Node) -> String:
	if body.has_method("get_interaction_prompt"):
		return body.get_interaction_prompt()
	return "[E] Talk"

# --- Freeze/Unfreeze ---

func freeze() -> void:
	_is_frozen = true
	velocity = Vector2.ZERO
	_update_animation("idle")

func unfreeze() -> void:
	_is_frozen = false

# --- Animation ---

func _update_animation(state: String) -> void:
	if not sprite:
		return
	
	var dir_name: String = _get_direction_name()
	var anim_name: String = "%s_%s" % [state, dir_name]
	
	# Fallback if animation doesn't exist
	if sprite.sprite_frames and sprite.sprite_frames.has_animation(anim_name):
		if sprite.animation != anim_name:
			sprite.play(anim_name)
	elif sprite.sprite_frames and sprite.sprite_frames.has_animation(state):
		if sprite.animation != state:
			sprite.play(state)

func _get_direction_name() -> String:
	if abs(_facing_direction.x) > abs(_facing_direction.y):
		return "right" if _facing_direction.x > 0 else "left"
	else:
		return "down" if _facing_direction.y > 0 else "up"

func _update_raycast_direction() -> void:
	if interaction_raycast:
		interaction_raycast.target_position = _facing_direction * 12.0

func _on_phase_changed(phase: String) -> void:
	match phase:
		"EXPLORE":
			unfreeze()
		_:
			freeze()
