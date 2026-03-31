# Sonderfall

**A procedural game for training empathy & conflict resolution using Godot Engine.**

* Dev Note: Chapter 1 has been released, Chapter 2 and further shall be added eventually * 

Every choice leaves a mark. You just can't see the scars until the perspective shifts.

---

## Quick Start

1. **Install Godot 4.3+** (standard build, not .NET)
2. Open this folder as a Godot project (Project → Import → select `project.godot`)
3. Press F5 to run

## Project Structure

```
sonderfall/
├── autoloads/          → 5 global singletons (GameManager, EventBus, etc.)
├── scenes/
│   ├── main_menu/      → Title screen
│   ├── chapter_1/      → Coffee shop, apartment, perspective shift, reflection
│   ├── ui/             → Pause menu, touch controls, HUD
│   └── transitions/    → Scene transition effects
├── resources/
│   ├── dialogue/       → JSON dialogue trees (the story lives here)
│   ├── characters/     → Character data resources
│   └── scenarios/      → Scenario metadata
├── scripts/            → Reusable scripts (player, NPC, dialogue system)
├── assets/             → Art, audio, fonts, shaders
└── project.godot       → Engine configuration
```

## Architecture

### Autoload Singletons (5)

| Singleton      | Responsibility                                     |
|----------------|---------------------------------------------------|
| EventBus       | Global signal hub — typed signals for everything   |
| GameManager    | Story flags, relationships, phase state machine    |
| SceneManager   | Scene transitions with fade effects                |
| SaveManager    | Persistence via store_var (PC + Android)            |
| AudioManager   | Music crossfading + SFX pooling                    |

### Core Systems

- **DialogueSystem** — Loads JSON dialogue files, manages typewriter text, branching choices, timed choices (silence = a choice), and narrator commentary
- **RelationshipManager** (inside GameManager) — Tracks 4 dimensions per character (trust, empathy, respect, closeness) on -100 to +100 scale. HIDDEN from player.
- **5-Stage Gameplay Loop** — Face Scenario → Make Choice → See Consequence → Perspective Shift → Reflection

### Dialogue JSON Format

```json
{
  "node_id": {
    "type": "dialogue|narrator|choice|end|scene_change",
    "speaker": "Jolyne",
    "text": "Dialogue text here",
    "next": "next_node_id",
    "choices": [
      {
        "text": "Choice text",
        "next": "target_node_id",
        "relationship_effects": [
          {"character": "jolyne", "dimension": "trust", "amount": 10}
        ],
        "set_flags": {"flag_name": true},
        "condition": {"type": "flag", "flag": "some_flag"},
        "timed": false,
        "is_silence": false
      }
    ]
  }
}
```

## Story — Chapter 1: "Stone Ocean of Trust"

**Characters:** Jolyne (best friend), Giorno (partner), Abbacchio (colleague)

Jolyne confides about seeing a therapist. You promise to keep it secret. The secret leaks through a chain of well-intentioned sharing. Jolyne confronts you. Then you see the entire story from her perspective — the rehearsals, the betrayal pattern from her mother, the four hours staring at the ceiling.

**Tone:** Dark humor, dry narrator, JoJo references. Think Disco Elysium meets Persona.

## Design Decisions

- **480×270 internal resolution** upscaled to display (pixel-perfect)
- **16×16 sprites** — tiny, expressive, RPG Maker classic feel
- **Hidden relationship system** — player never sees numbers
- **Cold open** — no title crawl, no tutorial, straight into the coffee shop
- **Fast typewriter** — quick but animated text display
- **Timed choices at key moments only** — silence is always an option
- **Vibrant-gritty palette** — saturated colors with dark undertones

## Targets

- PC (Windows, Linux, macOS)
- Android (minimum SDK 21, Compatibility renderer)

## Adding New Dialogue

1. Create a JSON file in `resources/dialogue/`
2. Follow the node format above
3. Reference it from an NPC script or scene script
4. Test by running the scene

## Adding New Characters

1. Create a character entry in `GameManager.relationships`
2. Add speaker color in `DialogueSystem.SPEAKER_COLORS`
3. Create an NPC script extending `npc.gd`
4. Write dialogue JSON files for their interactions

## License

This project is for educational purposes as part of the Sonderfall research project.
