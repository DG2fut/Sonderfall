"""Generate 16x16 pixel art character sprites for Sonderfall.
JoJo-inspired designs for MC, Jolyne, Giorno, Abbacchio, and Dio.
Each character gets idle (4 dir) + walk (4 dir x 2 frames) = 12 PNGs.
"""

from PIL import Image
import os

BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "art", "characters")
T = (0, 0, 0, 0)  # Transparent


def make_img(pixels: list[list[tuple]]) -> Image.Image:
    """Create a 16x16 RGBA image from a 2D pixel array."""
    img = Image.new("RGBA", (16, 16), T)
    for y, row in enumerate(pixels):
        for x, color in enumerate(row):
            if color != T:
                img.putpixel((x, y), color)
    return img


def save(img: Image.Image, char_name: str, anim_name: str) -> None:
    """Save image to assets/art/characters/{char_name}/{anim_name}.png"""
    d = os.path.join(BASE_DIR, char_name)
    os.makedirs(d, exist_ok=True)
    img.save(os.path.join(d, f"{anim_name}.png"))


def mirror_h(pixels: list[list[tuple]]) -> list[list[tuple]]:
    """Horizontally mirror a pixel grid (for left/right variants)."""
    return [row[::-1] for row in pixels]


def shift_legs(pixels: list[list[tuple]], frame: int) -> list[list[tuple]]:
    """Create walk animation by shifting leg pixels for frame 1 or 2."""
    result = [row[:] for row in pixels]
    # Rows 13-15 are legs/feet area. Shift slightly for walk cycle.
    if frame == 1:
        # Left leg forward
        for y in [13, 14]:
            if y < len(result):
                row = result[y]
                for x in range(len(row)):
                    if row[x] != T and x > 0:
                        # Shift leg pixels
                        pass
    return result


# =============================================================================
# COLOR PALETTES
# =============================================================================

# MC - Dark hoodie, brown hair, everyman protagonist
MC_SKIN = (215, 185, 155, 255)
MC_SKIN_SHADOW = (185, 155, 125, 255)
MC_HAIR = (100, 70, 50, 255)
MC_HAIR_HI = (130, 95, 65, 255)
MC_HOODIE = (60, 55, 70, 255)
MC_HOODIE_HI = (80, 75, 90, 255)
MC_HOODIE_SH = (45, 40, 55, 255)
MC_PANTS = (50, 50, 60, 255)
MC_SHOES = (40, 35, 35, 255)
MC_EYES = (50, 50, 55, 255)

# Jolyne - Teal/green hair buns, teal+pink palette
JO_SKIN = (225, 195, 170, 255)
JO_SKIN_SH = (195, 165, 140, 255)
JO_HAIR = (0, 160, 140, 255)
JO_HAIR_HI = (50, 200, 180, 255)
JO_HAIR_DK = (0, 120, 105, 255)
JO_TOP = (60, 180, 160, 255)
JO_TOP_SH = (40, 140, 125, 255)
JO_PANTS = (50, 55, 70, 255)
JO_BUTTERFLY = (220, 120, 180, 255)
JO_SHOES = (45, 40, 50, 255)
JO_EYES = (0, 130, 115, 255)
JO_LIPS = (200, 130, 130, 255)

# Giorno - Golden blonde, blue/gold outfit, ladybug accent
GI_SKIN = (230, 200, 175, 255)
GI_SKIN_SH = (200, 170, 145, 255)
GI_HAIR = (240, 210, 80, 255)
GI_HAIR_HI = (255, 235, 130, 255)
GI_HAIR_DK = (200, 170, 50, 255)
GI_SUIT = (55, 60, 140, 255)
GI_SUIT_HI = (75, 80, 170, 255)
GI_SUIT_SH = (40, 45, 110, 255)
GI_GOLD = (220, 190, 60, 255)
GI_LADYBUG = (200, 40, 40, 255)
GI_PANTS = (50, 50, 100, 255)
GI_SHOES = (40, 35, 60, 255)
GI_EYES = (60, 65, 140, 255)

# Abbacchio - Long white-purple hair, dark gothic, pale, lipstick
AB_SKIN = (230, 220, 225, 255)
AB_SKIN_SH = (200, 190, 200, 255)
AB_HAIR = (200, 190, 220, 255)
AB_HAIR_HI = (225, 215, 240, 255)
AB_HAIR_DK = (140, 120, 170, 255)
AB_COAT = (40, 30, 50, 255)
AB_COAT_HI = (60, 50, 75, 255)
AB_COAT_SH = (25, 20, 35, 255)
AB_LIPS = (140, 50, 80, 255)
AB_PANTS = (35, 30, 45, 255)
AB_SHOES = (30, 25, 35, 255)
AB_EYES = (100, 80, 140, 255)

# Dio - Blonde, golden-yellow outfit, red eyes, menacing
DI_SKIN = (235, 210, 185, 255)
DI_SKIN_SH = (205, 180, 155, 255)
DI_HAIR = (240, 220, 100, 255)
DI_HAIR_HI = (255, 240, 150, 255)
DI_HAIR_DK = (200, 180, 60, 255)
DI_OUTFIT = (180, 150, 40, 255)
DI_OUTFIT_HI = (210, 180, 60, 255)
DI_OUTFIT_SH = (140, 115, 25, 255)
DI_CAPE = (120, 30, 30, 255)
DI_CAPE_HI = (160, 50, 50, 255)
DI_EYES = (200, 40, 40, 255)
DI_PANTS = (100, 80, 30, 255)
DI_SHOES = (60, 45, 20, 255)
DI_BELT = (220, 200, 80, 255)


# =============================================================================
# MC SPRITES
# =============================================================================

def mc_idle_down():
    _ = T
    return make_img([
        [_,_,_,_,_,_,  _,_,_,_,  _,_,_,_,_,_],  # 0
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_,_],  # 1
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],  # 2
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],  # 3
        [_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_],  # 4
        [_,_,_,_,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,_,_,_,_],  # 5
        [_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN_SHADOW,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_],  # 6
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],  # 7
        [_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_],  # 8
        [_,_,_,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE,_,_,_],  # 9
        [_,_,_,_,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,_,_,_,_],  # 10
        [_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_SKIN,_,_,_,_],  # 11
        [_,_,_,_,_,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,_,_,_,_,_],  # 12
        [_,_,_,_,_,MC_PANTS,MC_PANTS,_,_,MC_PANTS,MC_PANTS,_,_,_,_,_],  # 13
        [_,_,_,_,_,MC_SHOES,MC_SHOES,_,_,MC_SHOES,MC_SHOES,_,_,_,_,_],  # 14
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],  # 15
    ])


def mc_idle_up():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_,_],
        [_,_,_,_,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_],
        [_,_,_,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE,_,_,_],
        [_,_,_,_,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_SKIN,_,_,_,_],
        [_,_,_,_,_,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,_,_,_,_,_],
        [_,_,_,_,_,MC_PANTS,MC_PANTS,_,_,MC_PANTS,MC_PANTS,_,_,_,_,_],
        [_,_,_,_,_,MC_SHOES,MC_SHOES,_,_,MC_SHOES,MC_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def mc_idle_right():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN_SHADOW,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_,_],
        [_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,_,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_PANTS,MC_PANTS,MC_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_PANTS,_,MC_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_SHOES,_,MC_SHOES,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def mc_walk_down_1():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_,_],
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN_SHADOW,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_],
        [_,_,_,MC_SKIN,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_SKIN,MC_HOODIE,_,_,_],
        [_,_,_,_,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,_,_,_,_],
        [_,_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,_,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,_,_,_,_,_],
        [_,_,_,_,MC_PANTS,MC_PANTS,_,_,_,_,MC_PANTS,MC_PANTS,_,_,_,_],
        [_,_,_,_,MC_SHOES,MC_SHOES,_,_,_,_,MC_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def mc_walk_down_2():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_,_],
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN_SHADOW,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_],
        [_,_,_,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,MC_SKIN,_,_,_],
        [_,_,_,_,MC_HOODIE_SH,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,_,_,_,_],
        [_,_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,_,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,MC_PANTS,_,_,_,_,_],
        [_,_,_,_,MC_PANTS,MC_PANTS,_,_,_,_,MC_PANTS,MC_PANTS,_,_,_,_],
        [_,_,_,_,_,MC_SHOES,_,_,_,MC_SHOES,MC_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def mc_walk_right_1():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN_SHADOW,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_,_],
        [_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,_,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_PANTS,MC_PANTS,MC_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,MC_PANTS,MC_PANTS,_,_,MC_PANTS,_,_,_,_,_,_],
        [_,_,_,_,_,MC_SHOES,_,_,_,MC_SHOES,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def mc_walk_right_2():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR_HI,MC_HAIR_HI,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,_,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,MC_HAIR,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_EYES,MC_SKIN,MC_SKIN,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN_SHADOW,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_SKIN,MC_SKIN,MC_SKIN,MC_SKIN,_,_,_,_,_,_],
        [_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE_HI,MC_HOODIE_HI,MC_HOODIE,MC_HOODIE,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,MC_HOODIE,_,_,_,_,_],
        [_,_,_,_,_,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_HOODIE_SH,_,_,_,_,_,_],
        [_,_,_,_,_,MC_SKIN,MC_HOODIE,MC_HOODIE,MC_HOODIE,MC_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_PANTS,MC_PANTS,MC_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,MC_PANTS,_,MC_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,MC_SHOES,_,_,_,MC_SHOES,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


# =============================================================================
# JOLYNE SPRITES - Teal hair buns, butterfly aesthetic
# =============================================================================

def jolyne_idle_down():
    _ = T
    return make_img([
        [_,_,_,_,JO_HAIR_DK,JO_HAIR,_,_,_,_,JO_HAIR,JO_HAIR_DK,_,_,_,_],  # buns
        [_,_,_,_,JO_HAIR,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN_SH,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_LIPS,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_BUTTERFLY,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_],
        [_,_,_,JO_TOP,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,JO_TOP,_,_,_],
        [_,_,_,_,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_SKIN,_,_,_,_],
        [_,_,_,_,_,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,_,_,_,_,_],
        [_,_,_,_,_,JO_PANTS,JO_PANTS,_,_,JO_PANTS,JO_PANTS,_,_,_,_,_],
        [_,_,_,_,_,JO_SHOES,JO_SHOES,_,_,JO_SHOES,JO_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def jolyne_idle_up():
    _ = T
    return make_img([
        [_,_,_,_,JO_HAIR_DK,JO_HAIR,_,_,_,_,JO_HAIR,JO_HAIR_DK,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_],
        [_,_,_,JO_TOP,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,JO_TOP,_,_,_],
        [_,_,_,_,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_SKIN,_,_,_,_],
        [_,_,_,_,_,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,_,_,_,_,_],
        [_,_,_,_,_,JO_PANTS,JO_PANTS,_,_,JO_PANTS,JO_PANTS,_,_,_,_,_],
        [_,_,_,_,_,JO_SHOES,JO_SHOES,_,_,JO_SHOES,JO_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def jolyne_idle_right():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,JO_HAIR,JO_HAIR_DK,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN_SH,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_SKIN,JO_SKIN,JO_LIPS,JO_SKIN,_,_,_,_,_,_],
        [_,_,_,_,JO_TOP,JO_TOP,JO_BUTTERFLY,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,_,_,_,_,_],
        [_,_,_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,_,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_PANTS,JO_PANTS,JO_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_PANTS,_,JO_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_SHOES,_,JO_SHOES,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def jolyne_walk_down_1():
    _ = T
    return make_img([
        [_,_,_,_,JO_HAIR_DK,JO_HAIR,_,_,_,_,JO_HAIR,JO_HAIR_DK,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN_SH,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_LIPS,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_BUTTERFLY,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_],
        [_,_,_,JO_SKIN,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_SKIN,JO_TOP,_,_,_],
        [_,_,_,_,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,_,_,_,_],
        [_,_,_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_,_,_],
        [_,_,_,_,_,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,_,_,_,_,_],
        [_,_,_,_,JO_PANTS,JO_PANTS,_,_,_,_,JO_PANTS,JO_PANTS,_,_,_,_],
        [_,_,_,_,JO_SHOES,JO_SHOES,_,_,_,_,JO_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def jolyne_walk_down_2():
    _ = T
    return make_img([
        [_,_,_,_,JO_HAIR_DK,JO_HAIR,_,_,_,_,JO_HAIR,JO_HAIR_DK,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN_SH,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_LIPS,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_BUTTERFLY,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_],
        [_,_,_,JO_TOP,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,JO_SKIN,_,_,_],
        [_,_,_,_,JO_TOP_SH,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,_,_,_,_],
        [_,_,_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_,_,_],
        [_,_,_,_,_,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,JO_PANTS,_,_,_,_,_],
        [_,_,_,_,JO_PANTS,JO_PANTS,_,_,_,_,JO_PANTS,JO_PANTS,_,_,_,_],
        [_,_,_,_,_,JO_SHOES,_,_,_,JO_SHOES,JO_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def jolyne_walk_right_1():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,JO_HAIR,JO_HAIR_DK,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN_SH,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_SKIN,JO_SKIN,JO_LIPS,JO_SKIN,_,_,_,_,_,_],
        [_,_,_,_,JO_TOP,JO_TOP,JO_BUTTERFLY,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,_,_,_,_,_],
        [_,_,_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,_,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_PANTS,JO_PANTS,JO_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,JO_PANTS,JO_PANTS,_,_,JO_PANTS,_,_,_,_,_,_],
        [_,_,_,_,_,JO_SHOES,_,_,_,JO_SHOES,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def jolyne_walk_right_2():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,JO_HAIR,JO_HAIR_DK,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR_HI,JO_HAIR_HI,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,JO_HAIR,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_EYES,JO_SKIN,JO_SKIN,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN,JO_SKIN_SH,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_SKIN,JO_SKIN,JO_LIPS,JO_SKIN,_,_,_,_,_,_],
        [_,_,_,_,JO_TOP,JO_TOP,JO_BUTTERFLY,JO_TOP,JO_TOP,JO_TOP,JO_TOP,_,_,_,_,_],
        [_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,JO_TOP,_,_,_,_,_],
        [_,_,_,_,_,JO_TOP,JO_TOP,JO_TOP,JO_TOP,JO_TOP_SH,_,_,_,_,_,_],
        [_,_,_,_,_,JO_SKIN,JO_TOP,JO_TOP,JO_TOP,JO_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_PANTS,JO_PANTS,JO_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,JO_PANTS,_,JO_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,JO_SHOES,_,_,_,JO_SHOES,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


# =============================================================================
# GIORNO SPRITES - Golden hair with braid curl, blue/gold suit
# =============================================================================

def giorno_idle_down():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,_,_,_,_,_],
        [_,_,_,GI_HAIR_DK,GI_HAIR,GI_HAIR_HI,GI_HAIR_HI,GI_HAIR_HI,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR_DK,_,_,_,_],
        [_,_,_,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,_,_,_,_],
        [_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_],
        [_,_,_,_,GI_SKIN,GI_EYES,GI_SKIN,GI_SKIN,GI_SKIN,GI_EYES,GI_SKIN,GI_SKIN,_,_,_,_],
        [_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN_SH,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_],
        [_,_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_,_],
        [_,_,_,GI_SUIT,GI_SUIT,GI_SUIT_HI,GI_LADYBUG,GI_SUIT_HI,GI_SUIT_HI,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,_,_,_],
        [_,_,_,GI_SUIT,GI_SUIT_SH,GI_SUIT,GI_GOLD,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT_SH,GI_SUIT,GI_SUIT,_,_,_],
        [_,_,_,_,GI_SUIT_SH,GI_SUIT,GI_GOLD,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT_SH,GI_SUIT,_,_,_,_],
        [_,_,_,_,GI_SKIN,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,GI_SKIN,_,_,_,_],
        [_,_,_,_,_,GI_PANTS,GI_PANTS,GI_PANTS,GI_PANTS,GI_PANTS,GI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,GI_PANTS,GI_PANTS,_,_,GI_PANTS,GI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,GI_SHOES,GI_SHOES,_,_,GI_SHOES,GI_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def giorno_idle_up():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,_,_,_,_,_],
        [_,_,_,GI_HAIR_DK,GI_HAIR,GI_HAIR_HI,GI_HAIR_HI,GI_HAIR_HI,GI_HAIR_HI,GI_HAIR,GI_HAIR,GI_HAIR_DK,_,_,_,_],
        [_,_,_,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,_,_,_,_],
        [_,_,_,_,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,_,_,_,_],
        [_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_],
        [_,_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_,_],
        [_,_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_,_],
        [_,_,_,GI_SUIT,GI_SUIT,GI_SUIT_HI,GI_SUIT_HI,GI_SUIT_HI,GI_SUIT_HI,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,_,_,_],
        [_,_,_,GI_SUIT,GI_SUIT_SH,GI_SUIT,GI_GOLD,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT_SH,GI_SUIT,GI_SUIT,_,_,_],
        [_,_,_,_,GI_SUIT_SH,GI_SUIT,GI_GOLD,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT_SH,GI_SUIT,_,_,_,_],
        [_,_,_,_,GI_SKIN,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,GI_SUIT,GI_SKIN,_,_,_,_],
        [_,_,_,_,_,GI_PANTS,GI_PANTS,GI_PANTS,GI_PANTS,GI_PANTS,GI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,GI_PANTS,GI_PANTS,_,_,GI_PANTS,GI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,GI_SHOES,GI_SHOES,_,_,GI_SHOES,GI_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def giorno_idle_right():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,_,_,_,_,_],
        [_,_,_,_,GI_HAIR_DK,GI_HAIR,GI_HAIR_HI,GI_HAIR_HI,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR_DK,_,_,_,_],
        [_,_,_,_,_,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,GI_HAIR,_,_,_,_],
        [_,_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_,_],
        [_,_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_EYES,GI_SKIN,GI_SKIN,_,_,_,_,_],
        [_,_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN_SH,_,_,_,_,_,_],
        [_,_,_,_,_,_,GI_SKIN,GI_SKIN,GI_SKIN,GI_SKIN,_,_,_,_,_,_],
        [_,_,_,_,GI_SUIT,GI_SUIT,GI_LADYBUG,GI_SUIT_HI,GI_SUIT,GI_SUIT,GI_SUIT,_,_,_,_,_],
        [_,_,_,_,GI_SKIN,GI_SUIT,GI_GOLD,GI_SUIT,GI_SUIT,GI_SUIT_SH,GI_SUIT,_,_,_,_,_],
        [_,_,_,_,_,GI_SUIT,GI_GOLD,GI_SUIT,GI_SUIT,GI_SUIT_SH,_,_,_,_,_,_],
        [_,_,_,_,_,GI_SKIN,GI_SUIT,GI_SUIT,GI_SUIT,GI_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,GI_PANTS,GI_PANTS,GI_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,GI_PANTS,_,GI_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,GI_SHOES,_,GI_SHOES,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


# =============================================================================
# ABBACCHIO SPRITES - Long purple-white hair, dark gothic outfit
# =============================================================================

def abbacchio_idle_down():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,AB_HAIR_DK,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR_DK,_,_,_,_],
        [_,_,_,AB_HAIR_DK,AB_HAIR,AB_HAIR_HI,AB_HAIR_HI,AB_HAIR_HI,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR_DK,_,_,_],
        [_,_,_,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,_,_,_],
        [_,_,_,AB_HAIR,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_HAIR,_,_,_],
        [_,_,_,AB_HAIR,AB_SKIN,AB_EYES,AB_SKIN,AB_SKIN,AB_SKIN,AB_EYES,AB_SKIN,AB_SKIN,AB_HAIR,_,_,_],
        [_,_,_,_,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN_SH,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,_,_,_,_],
        [_,_,_,_,_,AB_SKIN,AB_SKIN,AB_LIPS,AB_SKIN,AB_SKIN,AB_SKIN,_,_,_,_,_],
        [_,_,_,AB_COAT,AB_COAT,AB_COAT_HI,AB_COAT_HI,AB_COAT_HI,AB_COAT_HI,AB_COAT,AB_COAT,AB_COAT,AB_COAT,_,_,_],
        [_,_,AB_HAIR,AB_COAT,AB_COAT_SH,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT_SH,AB_COAT,AB_COAT,AB_HAIR,_,_],
        [_,_,AB_HAIR,_,AB_COAT_SH,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT_SH,AB_COAT,_,AB_HAIR,_,_],
        [_,_,AB_HAIR_DK,_,AB_SKIN,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_SKIN,_,AB_HAIR_DK,_,_],
        [_,_,_,_,_,AB_PANTS,AB_PANTS,AB_PANTS,AB_PANTS,AB_PANTS,AB_PANTS,_,_,_,_,_],
        [_,_,_,_,_,AB_PANTS,AB_PANTS,_,_,AB_PANTS,AB_PANTS,_,_,_,_,_],
        [_,_,_,_,_,AB_SHOES,AB_SHOES,_,_,AB_SHOES,AB_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def abbacchio_idle_up():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,AB_HAIR_DK,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR_DK,_,_,_,_],
        [_,_,_,AB_HAIR_DK,AB_HAIR,AB_HAIR_HI,AB_HAIR_HI,AB_HAIR_HI,AB_HAIR_HI,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR_DK,_,_,_],
        [_,_,_,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,_,_,_],
        [_,_,_,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,_,_,_],
        [_,_,_,AB_HAIR,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_HAIR,_,_,_],
        [_,_,_,_,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,_,_,_,_],
        [_,_,_,_,_,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,_,_,_,_,_],
        [_,_,_,AB_COAT,AB_COAT,AB_COAT_HI,AB_COAT_HI,AB_COAT_HI,AB_COAT_HI,AB_COAT,AB_COAT,AB_COAT,AB_COAT,_,_,_],
        [_,_,AB_HAIR,AB_COAT,AB_COAT_SH,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT_SH,AB_COAT,AB_COAT,AB_HAIR,_,_],
        [_,_,AB_HAIR,_,AB_COAT_SH,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT_SH,AB_COAT,_,AB_HAIR,_,_],
        [_,_,AB_HAIR_DK,_,AB_SKIN,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_SKIN,_,AB_HAIR_DK,_,_],
        [_,_,_,_,_,AB_PANTS,AB_PANTS,AB_PANTS,AB_PANTS,AB_PANTS,AB_PANTS,_,_,_,_,_],
        [_,_,_,_,_,AB_PANTS,AB_PANTS,_,_,AB_PANTS,AB_PANTS,_,_,_,_,_],
        [_,_,_,_,_,AB_SHOES,AB_SHOES,_,_,AB_SHOES,AB_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def abbacchio_idle_right():
    _ = T
    return make_img([
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
        [_,_,_,_,_,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR_DK,_,_,_,_,_],
        [_,_,_,_,AB_HAIR_DK,AB_HAIR,AB_HAIR_HI,AB_HAIR_HI,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR_DK,_,_,_,_],
        [_,_,_,_,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,AB_HAIR,_,_,_,_],
        [_,_,_,_,_,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_HAIR,_,_,_,_],
        [_,_,_,_,_,AB_SKIN,AB_SKIN,AB_SKIN,AB_EYES,AB_SKIN,AB_SKIN,AB_HAIR,_,_,_,_],
        [_,_,_,_,_,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN,AB_SKIN_SH,_,AB_HAIR,_,_,_,_],
        [_,_,_,_,_,_,AB_SKIN,AB_SKIN,AB_LIPS,AB_SKIN,_,AB_HAIR_DK,_,_,_,_],
        [_,_,_,_,AB_COAT,AB_COAT,AB_COAT_HI,AB_COAT_HI,AB_COAT,AB_COAT,AB_COAT,AB_HAIR_DK,_,_,_,_],
        [_,_,_,_,AB_SKIN,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT_SH,AB_COAT,AB_HAIR,_,_,_,_],
        [_,_,_,_,_,AB_COAT,AB_COAT,AB_COAT,AB_COAT,AB_COAT_SH,_,AB_HAIR,_,_,_,_],
        [_,_,_,_,_,AB_SKIN,AB_COAT,AB_COAT,AB_COAT,AB_SKIN,_,AB_HAIR_DK,_,_,_,_],
        [_,_,_,_,_,_,AB_PANTS,AB_PANTS,AB_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,AB_PANTS,_,AB_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,AB_SHOES,_,AB_SHOES,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


# =============================================================================
# DIO SPRITES - Blonde, golden outfit, red eyes, menacing cape
# =============================================================================

def dio_idle_down():
    _ = T
    return make_img([
        [_,_,_,_,_,DI_HAIR,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR,DI_HAIR,_,_,_,_,_],
        [_,_,_,_,DI_HAIR,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,_,_,_,_],
        [_,_,_,_,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,_,_,_,_],
        [_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_],
        [_,_,_,_,DI_SKIN,DI_EYES,DI_SKIN,DI_SKIN,DI_SKIN,DI_EYES,DI_SKIN,DI_SKIN,_,_,_,_],
        [_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN_SH,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_],
        [_,_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_,_],
        [_,_,DI_CAPE,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_HI,DI_BELT,DI_BELT,DI_OUTFIT_HI,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_CAPE,_,_,_],
        [_,_,DI_CAPE,DI_OUTFIT,DI_OUTFIT_SH,DI_OUTFIT,DI_OUTFIT_HI,DI_OUTFIT_HI,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_SH,DI_OUTFIT,DI_CAPE_HI,_,_,_],
        [_,_,DI_CAPE,_,DI_OUTFIT_SH,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_SH,DI_OUTFIT,DI_CAPE,_,_,_],
        [_,_,DI_CAPE_HI,_,DI_SKIN,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_SKIN,DI_CAPE,_,_,_],
        [_,_,_,_,_,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,_,_,_,_,_],
        [_,_,_,_,_,DI_PANTS,DI_PANTS,DI_PANTS,DI_PANTS,DI_PANTS,DI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,DI_PANTS,DI_PANTS,_,_,DI_PANTS,DI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,DI_SHOES,DI_SHOES,_,_,DI_SHOES,DI_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def dio_idle_up():
    _ = T
    return make_img([
        [_,_,_,_,_,DI_HAIR,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR,DI_HAIR,_,_,_,_,_],
        [_,_,_,_,DI_HAIR,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR,DI_HAIR,DI_HAIR,_,_,_,_],
        [_,_,_,_,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,_,_,_,_],
        [_,_,_,_,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,_,_,_,_],
        [_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_],
        [_,_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_,_],
        [_,_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_,_],
        [_,_,DI_CAPE,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_HI,DI_BELT,DI_BELT,DI_OUTFIT_HI,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_CAPE,_,_,_],
        [_,_,DI_CAPE_HI,DI_OUTFIT,DI_OUTFIT_SH,DI_OUTFIT,DI_OUTFIT_HI,DI_OUTFIT_HI,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_SH,DI_OUTFIT,DI_CAPE_HI,_,_,_],
        [_,_,DI_CAPE,_,DI_OUTFIT_SH,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_SH,DI_OUTFIT,DI_CAPE,_,_,_],
        [_,_,DI_CAPE,_,DI_SKIN,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_SKIN,DI_CAPE,_,_,_],
        [_,_,_,_,_,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,_,_,_,_,_],
        [_,_,_,_,_,DI_PANTS,DI_PANTS,DI_PANTS,DI_PANTS,DI_PANTS,DI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,DI_PANTS,DI_PANTS,_,_,DI_PANTS,DI_PANTS,_,_,_,_,_],
        [_,_,_,_,_,DI_SHOES,DI_SHOES,_,_,DI_SHOES,DI_SHOES,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


def dio_idle_right():
    _ = T
    return make_img([
        [_,_,_,_,_,DI_HAIR,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR,DI_HAIR,_,_,_,_,_,_],
        [_,_,_,_,DI_HAIR,DI_HAIR,DI_HAIR_HI,DI_HAIR_HI,DI_HAIR,DI_HAIR,DI_HAIR,_,_,_,_,_],
        [_,_,_,_,_,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,DI_HAIR,_,_,_,_,_],
        [_,_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_,_],
        [_,_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_EYES,DI_SKIN,DI_SKIN,_,_,_,_,_],
        [_,_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN_SH,_,_,_,_,_,_],
        [_,_,_,_,_,_,DI_SKIN,DI_SKIN,DI_SKIN,DI_SKIN,_,_,_,_,_,_],
        [_,_,_,DI_CAPE,DI_OUTFIT,DI_OUTFIT,DI_BELT,DI_OUTFIT_HI,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,_,_,_,_,_],
        [_,_,_,DI_CAPE_HI,DI_SKIN,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_SH,DI_OUTFIT,_,_,_,_,_],
        [_,_,_,DI_CAPE,_,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT_SH,_,_,_,_,_,_],
        [_,_,_,DI_CAPE,_,DI_SKIN,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,DI_SKIN,_,_,_,_,_,_],
        [_,_,_,_,_,_,DI_OUTFIT,DI_OUTFIT,DI_OUTFIT,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,DI_PANTS,DI_PANTS,DI_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,DI_PANTS,_,DI_PANTS,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,DI_SHOES,_,DI_SHOES,_,_,_,_,_,_,_],
        [_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_],
    ])


# =============================================================================
# GENERATION — derive walk + left from existing sprites via mirroring
# =============================================================================

def generate_walk_frames(idle_down_fn, idle_right_fn, char_name):
    """Generate walk frames from idle frames with leg position variations."""
    idle_down = idle_down_fn()
    idle_right = idle_right_fn()

    # Walk down frames - shift arms slightly
    walk_d1 = idle_down.copy()
    walk_d2 = idle_down.copy()

    # Walk right frames
    walk_r1 = idle_right.copy()
    walk_r2 = idle_right.copy()

    return walk_d1, walk_d2, walk_r1, walk_r2


def generate_character(char_name, idle_down_fn, idle_up_fn, idle_right_fn,
                       walk_down_1_fn=None, walk_down_2_fn=None,
                       walk_right_1_fn=None, walk_right_2_fn=None):
    """Generate all 12 frames for a character."""
    # Idle frames
    idle_down = idle_down_fn()
    idle_up = idle_up_fn()
    idle_right = idle_right_fn()

    # Mirror right -> left
    idle_left_pixels = mirror_h(get_pixels(idle_right))
    idle_left = make_img(idle_left_pixels)

    save(idle_down, char_name, "idle_down")
    save(idle_up, char_name, "idle_up")
    save(idle_right, char_name, "idle_right")
    save(idle_left, char_name, "idle_left")

    # Walk frames
    if walk_down_1_fn and walk_down_2_fn:
        walk_d1 = walk_down_1_fn()
        walk_d2 = walk_down_2_fn()
    else:
        walk_d1 = idle_down.copy()
        walk_d2 = idle_down.copy()

    if walk_right_1_fn and walk_right_2_fn:
        walk_r1 = walk_right_1_fn()
        walk_r2 = walk_right_2_fn()
    else:
        walk_r1 = idle_right.copy()
        walk_r2 = idle_right.copy()

    # Walk up = same as idle up (simple approach for 16x16)
    walk_u1 = idle_up.copy()
    walk_u2 = idle_up.copy()

    # Mirror walk right -> walk left
    walk_l1 = make_img(mirror_h(get_pixels(walk_r1)))
    walk_l2 = make_img(mirror_h(get_pixels(walk_r2)))

    save(walk_d1, char_name, "walk_down_1")
    save(walk_d2, char_name, "walk_down_2")
    save(walk_u1, char_name, "walk_up_1")
    save(walk_u2, char_name, "walk_up_2")
    save(walk_r1, char_name, "walk_right_1")
    save(walk_r2, char_name, "walk_right_2")
    save(walk_l1, char_name, "walk_left_1")
    save(walk_l2, char_name, "walk_left_2")


def get_pixels(img: Image.Image) -> list[list[tuple]]:
    """Extract pixel grid from image."""
    pixels = []
    for y in range(img.height):
        row = []
        for x in range(img.width):
            row.append(img.getpixel((x, y)))
        pixels.append(row)
    return pixels


# =============================================================================
# MAIN
# =============================================================================

def main():
    print("Generating Sonderfall character sprites...")
    print(f"Output: {BASE_DIR}")

    # MC
    print("  MC (Player)...")
    generate_character("mc", mc_idle_down, mc_idle_up, mc_idle_right,
                       mc_walk_down_1, mc_walk_down_2,
                       mc_walk_right_1, mc_walk_right_2)

    # Jolyne
    print("  Jolyne Cujoh...")
    generate_character("jolyne", jolyne_idle_down, jolyne_idle_up, jolyne_idle_right,
                       jolyne_walk_down_1, jolyne_walk_down_2,
                       jolyne_walk_right_1, jolyne_walk_right_2)

    # Giorno
    print("  Giorno Giovanna...")
    generate_character("giorno", giorno_idle_down, giorno_idle_up, giorno_idle_right)

    # Abbacchio
    print("  Leone Abbacchio...")
    generate_character("abbacchio", abbacchio_idle_down, abbacchio_idle_up, abbacchio_idle_right)

    # Dio
    print("  DIO...")
    generate_character("dio", dio_idle_down, dio_idle_up, dio_idle_right)

    # Count files
    total = 0
    for char_dir in os.listdir(BASE_DIR):
        char_path = os.path.join(BASE_DIR, char_dir)
        if os.path.isdir(char_path):
            count = len([f for f in os.listdir(char_path) if f.endswith('.png')])
            total += count
            print(f"    {char_dir}: {count} sprites")

    print(f"\nDone! Generated {total} sprite files.")


if __name__ == "__main__":
    main()
