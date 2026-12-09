"""Shared palette for every generated SVG.

The colours were sampled from the profile picture (a yellow-orange industrial
robot sitting in a sunlit forest) and then adjusted for text contrast. See
DESIGN.md for the sampled values.
"""

# The robot keeps the same paint in both themes.
ROBOT = {
    "armor_hi": "#EDBE4A",   # sunlit edge of the yellow armour
    "armor": "#D9A329",      # industrial robot yellow
    "armor_mid": "#C08A26",
    "armor_lo": "#9A6518",   # burnt orange in shadow (sampled #986111)
    "armor_line": "#5E3B0E", # panel lines and outline
    "joint": "#2C2B23",      # dark metal joints
    "joint_hi": "#4A473B",
    "joint_lo": "#1B1A15",
    "visor": "#141813",
    "eye": "#D8F2C2",        # soft green-white eye light
    "eye_glow": "#B9E08F",
    "led_amber": "#F2BF4C",
    "led_moss": "#9DB45E",
    "scuff": "#F6DA8A",
    "chip": "#7A4E14",
    "petal": "#E6B3BF",      # the flower (sampled #E0B7B8)
    "petal_lo": "#C98E9E",
    "stem": "#6F8A3A",
}

THEMES = {
    "dark": {
        "bg": "#141B17",       # dark charcoal (sampled #181E19)
        "bg_low": "#18221B",
        "panel": "#1E2820",
        "forest": "#26352A",   # forest green
        "trunk": "#1B241D",
        "trunk_edge": "#2A3829",
        "ground": "#202C1E",
        "ground_hi": "#344A2B",
        "moss": "#7E8C47",     # moss green (sampled #7E8E40)
        "fern": "#5F7536",
        "fern_hi": "#8FA052",
        "fg_fern": "#2A3A22",
        "fg_fern_hi": "#34482A",
        "sun": "#E8D08A",      # sun haze (sampled #E3D08C)
        "sun_op": "0.26",
        "ray_op": "0.07",
        "gold": "#D9A329",
        "text": "#EEE7CC",     # warm ivory
        "muted": "#AEB194",
        "label": "#A3B266",
        "grid": "#A3B266",
        "grid_minor": "0.045",
        "grid_major": "0.09",
        "trace": "#3A4A33",
        "shadow": "#000000",
        "shadow_op": "0.45",
        "mote": "#F2D58A",
        "chip_bg": "#1E2820",
        "chip_edge": "#3A4A33",
    },
    "light": {
        "bg": "#F2EDDA",       # warm ivory paper
        "bg_low": "#ECE6CF",
        "panel": "#FBF8EC",
        "forest": "#D9DDBF",
        "trunk": "#DEDCC2",
        "trunk_edge": "#CFCFB0",
        "ground": "#D3D7B3",
        "ground_hi": "#B9C28E",
        "moss": "#5C6D34",
        "fern": "#7E9446",
        "fern_hi": "#9DB15C",
        "fg_fern": "#8EA25A",
        "fg_fern_hi": "#A3B46C",
        "sun": "#E9C36A",
        "sun_op": "0.30",
        "ray_op": "0.10",
        "gold": "#8A5A12",     # darker gold for text contrast on ivory
        "text": "#1D2519",
        "muted": "#4E5942",
        "label": "#56693A",
        "grid": "#3D5230",
        "grid_minor": "0.06",
        "grid_major": "0.11",
        "trace": "#C4C4A0",
        "shadow": "#3D3A20",
        "shadow_op": "0.18",
        "mote": "#C99A35",
        "chip_bg": "#FBF8EC",
        "chip_edge": "#C9C6A6",
    },
}

SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', 'Cascadia Mono', Consolas, 'Liberation Mono', monospace"
EASE = "0.45 0 0.55 1"


def splines(n: int) -> str:
    return ";".join([EASE] * n)
