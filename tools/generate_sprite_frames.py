"""Generate Godot 4 SpriteFrames .tres files for each character.
Each SpriteFrames contains 8 animations: idle/walk x 4 directions.
"""

import os
import hashlib

BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "art", "characters")

CHARACTERS = ["mc", "jolyne", "giorno", "abbacchio", "dio"]

ANIMATIONS = {
    "idle_down":  {"fps": 1, "loop": True,  "frames": ["idle_down.png"]},
    "idle_up":    {"fps": 1, "loop": True,  "frames": ["idle_up.png"]},
    "idle_left":  {"fps": 1, "loop": True,  "frames": ["idle_left.png"]},
    "idle_right": {"fps": 1, "loop": True,  "frames": ["idle_right.png"]},
    "walk_down":  {"fps": 6, "loop": True,  "frames": ["walk_down_1.png", "walk_down_2.png"]},
    "walk_up":    {"fps": 6, "loop": True,  "frames": ["walk_up_1.png", "walk_up_2.png"]},
    "walk_left":  {"fps": 6, "loop": True,  "frames": ["walk_left_1.png", "walk_left_2.png"]},
    "walk_right": {"fps": 6, "loop": True,  "frames": ["walk_right_1.png", "walk_right_2.png"]},
}


def make_uid(name: str) -> str:
    """Generate a deterministic UID from name."""
    h = hashlib.md5(name.encode()).hexdigest()[:12]
    return f"uid://{h}"


def generate_tres(char_name: str) -> str:
    """Generate Godot 4 SpriteFrames .tres content."""
    res_path = f"res://assets/art/characters/{char_name}"

    # Collect all unique texture files
    all_textures = []
    for anim_name, anim_data in ANIMATIONS.items():
        for frame_file in anim_data["frames"]:
            path = f"{res_path}/{frame_file}"
            if path not in all_textures:
                all_textures.append(path)

    # Build ext_resource entries
    ext_resources = []
    tex_id_map = {}
    for i, tex_path in enumerate(all_textures, 1):
        uid = make_uid(f"{char_name}_{os.path.basename(tex_path)}")
        ext_resources.append(
            f'[ext_resource type="Texture2D" {uid} path="{tex_path}" id="{i}_tex"]'
        )
        tex_id_map[tex_path] = f"{i}_tex"

    load_steps = len(all_textures) + 1  # textures + the SpriteFrames resource itself

    # Build animation data
    anim_entries = []
    for anim_name, anim_data in ANIMATIONS.items():
        frames_array = []
        for frame_file in anim_data["frames"]:
            tex_path = f"{res_path}/{frame_file}"
            tex_id = tex_id_map[tex_path]
            frames_array.append(f'{{"duration": 1.0, "texture": ExtResource("{tex_id}")}}')

        loop_str = "true" if anim_data["loop"] else "false"
        entry = f"""{{"frames": [{", ".join(frames_array)}], "loop": {loop_str}, "name": &"{anim_name}", "speed": {float(anim_data["fps"])}}}"""
        anim_entries.append(entry)

    # Assemble .tres file
    lines = [
        f"[gd_resource type=\"SpriteFrames\" load_steps={load_steps} format=3]",
        "",
    ]

    for ext_res in ext_resources:
        lines.append(ext_res)

    lines.append("")
    lines.append('[resource]')

    animations_str = "animations = [" + ", ".join(anim_entries) + "]"
    lines.append(animations_str)

    return "\n".join(lines) + "\n"


def main():
    print("Generating SpriteFrames .tres resources...")

    for char_name in CHARACTERS:
        tres_content = generate_tres(char_name)
        output_path = os.path.join(BASE_DIR, char_name, f"{char_name}_frames.tres")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(tres_content)
        print(f"  {char_name}_frames.tres")

    print("Done!")


if __name__ == "__main__":
    main()
