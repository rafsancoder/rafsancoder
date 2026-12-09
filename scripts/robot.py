"""R-01, the yellow industrial field robot, drawn by hand in SVG.

`robot()` returns the full animated mascot used in the hero banner, in a
local box of about 290 x 340 with the ground line at y = 330. `defs()` returns
the gradients and filters it needs. Animations are SMIL only.

One 16 s "story" loop drives the arm, head and eyes together:
  rest -> wave hello -> rest -> glance left -> lean towards the flower and
  touch it (the flower glows) -> rest.
Blinking, breathing, the antenna pulse and the visor scan run on their own,
shorter loops, so the robot never repeats in lockstep.
"""

from palette import ROBOT as R, splines

STORY = 16  # seconds


def defs(p: str = "r") -> str:
    return f"""
    <linearGradient id="{p}Armor" x1="0" y1="0" x2="0.35" y2="1">
      <stop offset="0" stop-color="{R['armor_hi']}"/>
      <stop offset="0.45" stop-color="{R['armor']}"/>
      <stop offset="1" stop-color="{R['armor_lo']}"/>
    </linearGradient>
    <linearGradient id="{p}ArmorSide" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{R['armor_lo']}"/>
      <stop offset="0.55" stop-color="{R['armor']}"/>
      <stop offset="1" stop-color="{R['armor_hi']}"/>
    </linearGradient>
    <linearGradient id="{p}Joint" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{R['joint_hi']}"/>
      <stop offset="1" stop-color="{R['joint_lo']}"/>
    </linearGradient>
    <radialGradient id="{p}Petal" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#F7DCE2"/>
      <stop offset="1" stop-color="{R['petal']}"/>
    </radialGradient>
    <radialGradient id="{p}Bloom" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#FFE9B0" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#FFE9B0" stop-opacity="0"/>
    </radialGradient>
    <pattern id="{p}Hazard" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="10" height="10" fill="{R['armor']}"/><rect width="5" height="10" fill="{R['joint']}"/>
    </pattern>
    <filter id="{p}Glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="{p}VisorClip">
      <path d="M72 93 Q74 77 94 75 H160 Q176 77 176 95 L174 117 Q172 128 160 128 H88 Q74 128 73 116 Z"/>
    </clipPath>"""


def _anim_rotate(cx: float, cy: float, times: list[float], angles: list[float], dur: float) -> str:
    vals = ";".join(f"{a} {cx} {cy}" for a in angles)
    kt = ";".join(f"{t:g}" for t in times)
    return (
        f'<animateTransform attributeName="transform" type="rotate" values="{vals}" keyTimes="{kt}" '
        f'dur="{dur}s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(len(times) - 1)}"/>'
    )


def _gripper(x: float, y: float) -> str:
    """Two-finger claw hanging from a forearm end at (x, y)."""
    j = R
    return (
        f'<rect x="{x - 7}" y="{y - 2}" width="14" height="7" rx="2.5" fill="url(#rJoint)"/>'
        f'<path d="M{x - 6} {y + 4} q-4 7 0 13 q3 1 4 -1 q-3 -5 0 -10 Z" fill="{j["joint"]}" stroke="{j["joint_lo"]}" stroke-width="1"/>'
        f'<path d="M{x + 6} {y + 4} q4 7 0 13 q-3 1 -4 -1 q3 -5 0 -10 Z" fill="{j["joint"]}" stroke="{j["joint_lo"]}" stroke-width="1"/>'
    )


def _arm(px: float, py: float, side: int) -> str:
    """Upper arm, elbow, forearm, gripper; side = -1 (left) or 1 (right)."""
    x = px - 11 if side < 0 else px - 9
    a = R
    return f"""
        <rect x="{x}" y="{py + 2}" width="20" height="42" rx="8" fill="url(#rArmorSide)" stroke="{a['armor_line']}" stroke-width="1.6"/>
        <path d="M{x + 4} {py + 10} v26" stroke="{a['scuff']}" stroke-width="1.4" stroke-linecap="round" opacity="0.55"/>
        <circle cx="{x + 10}" cy="{py + 48}" r="8" fill="url(#rJoint)" stroke="{a['joint_lo']}" stroke-width="1.2"/>
        <circle cx="{x + 10}" cy="{py + 48}" r="2.4" fill="{a['joint_hi']}"/>
        <rect x="{x + 1}" y="{py + 52}" width="18" height="34" rx="7" fill="url(#rArmorSide)" stroke="{a['armor_line']}" stroke-width="1.6"/>
        <rect x="{x + 1}" y="{py + 76}" width="18" height="5" fill="{a['armor_lo']}" opacity="0.8"/>
        {_gripper(x + 10, py + 88)}"""


def flower(x: float = 252, ground: float = 330) -> str:
    """Small plant with one pink flower; it sways and glows when touched."""
    t = STORY
    glow_kt = "0;0.57;0.62;0.74;0.82;1"
    return f"""
    <g>
      {_anim_rotate(x, ground, [0, 0.25, 0.5, 0.75, 1], [0, 2.5, 0, -2.5, 0], 7)}
      <path d="M{x} {ground} C{x - 4} {ground - 22} {x + 5} {ground - 40} {x - 4} {ground - 58}" fill="none" stroke="{R['stem']}" stroke-width="2.6" stroke-linecap="round"/>
      <path d="M{x - 1} {ground - 18} q14 -10 22 -4 q-10 10 -22 4 Z" fill="{R['stem']}"/>
      <path d="M{x + 1} {ground - 32} q-15 -9 -21 -1 q10 8 21 1 Z" fill="#809B45"/>
      <g transform="translate({x - 4} {ground - 60})">
        <circle r="22" fill="url(#rBloom)" opacity="0">
          <animate attributeName="opacity" values="0;0;0.95;0.7;0;0" keyTimes="{glow_kt}" dur="{t}s" repeatCount="indefinite"/>
        </circle>
        <g>
          {_anim_rotate(0, 0, [0, 0.57, 0.63, 0.74, 0.82, 1], [0, 0, -9, -5, 0, 0], t)}
          <ellipse cx="0" cy="-7" rx="4.6" ry="7.5" fill="url(#rPetal)" stroke="{R['petal_lo']}" stroke-width="0.8"/>
          <ellipse cx="0" cy="-7" rx="4.6" ry="7.5" fill="url(#rPetal)" stroke="{R['petal_lo']}" stroke-width="0.8" transform="rotate(72)"/>
          <ellipse cx="0" cy="-7" rx="4.6" ry="7.5" fill="url(#rPetal)" stroke="{R['petal_lo']}" stroke-width="0.8" transform="rotate(144)"/>
          <ellipse cx="0" cy="-7" rx="4.6" ry="7.5" fill="url(#rPetal)" stroke="{R['petal_lo']}" stroke-width="0.8" transform="rotate(216)"/>
          <ellipse cx="0" cy="-7" rx="4.6" ry="7.5" fill="url(#rPetal)" stroke="{R['petal_lo']}" stroke-width="0.8" transform="rotate(288)"/>
          <circle r="3.2" fill="{R['led_amber']}"/>
        </g>
      </g>
    </g>"""


def robot(shadow: str = "#000", shadow_op: str = "0.4") -> str:
    a = R
    t = STORY
    # right arm: wave three times, rest, then reach down to the flower
    arm_t = [0, 0.10, 0.14, 0.18, 0.22, 0.26, 0.30, 0.35, 0.50, 0.57, 0.74, 0.81, 1]
    arm_a = [0, 0, -148, -126, -148, -126, -148, 0, 0, -34, -34, 0, 0]
    head_t = [0, 0.12, 0.16, 0.30, 0.35, 0.50, 0.57, 0.74, 0.81, 1]
    head_a = [0, 0, -3, -3, 0, 0, 8, 8, 0, 0]
    eye_t = "0;0.38;0.41;0.46;0.49;0.53;0.57;0.74;0.79;1"
    eye_v = "0 0;0 0;-5 0;-5 0;0 0;0 0;5 3;5 3;0 0;0 0"
    blink_kt = "0;0.9;0.93;0.96;1"
    return f"""
    <!-- R-01 field unit -->
    <ellipse cx="124" cy="331" rx="98" ry="7" fill="{shadow}" opacity="{shadow_op}">
      <animate attributeName="rx" values="98;92;98" dur="4.5s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>
    </ellipse>

    <!-- drive: tracks and fender (does not move) -->
    <g>
      <rect x="38" y="288" width="168" height="40" rx="20" fill="url(#rJoint)" stroke="{a['joint_lo']}" stroke-width="1.5"/>
      <rect x="44" y="292" width="156" height="32" rx="16" fill="none" stroke="{a['joint_hi']}" stroke-width="2" stroke-dasharray="3 5"/>
      <g fill="{a['joint']}" stroke="{a['joint_hi']}" stroke-width="2">
        <circle cx="62" cy="308" r="12"/><circle cx="102" cy="308" r="10"/><circle cx="142" cy="308" r="10"/><circle cx="182" cy="308" r="12"/>
      </g>
      <g fill="{a['armor_lo']}"><circle cx="62" cy="308" r="3.5"/><circle cx="102" cy="308" r="3"/><circle cx="142" cy="308" r="3"/><circle cx="182" cy="308" r="3.5"/></g>
      <path d="M34 292 Q34 278 50 278 H194 Q210 278 210 292 V296 H34 Z" fill="url(#rArmor)" stroke="{a['armor_line']}" stroke-width="1.6"/>
      <rect x="150" y="282" width="44" height="10" rx="2" fill="url(#rHazard)" stroke="{a['armor_line']}" stroke-width="1"/>
      <path d="M50 283 H120" stroke="{a['scuff']}" stroke-width="1.5" stroke-linecap="round" opacity="0.6"/>
      <g fill="{a['armor_line']}"><circle cx="46" cy="289" r="1.8"/><circle cx="198" cy="289" r="1.8"/></g>
      <path d="M172 284 l6 -2 l3 4 l-5 3 Z" fill="{a['chip']}" opacity="0.55"/>
    </g>

    <!-- everything above the tracks breathes slightly -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;0 -2.5;0 0" dur="4.5s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>

      <!-- waist bellows -->
      <rect x="96" y="262" width="52" height="18" rx="5" fill="url(#rJoint)"/>
      <path d="M98 268 H146 M98 274 H146" stroke="{a['joint_lo']}" stroke-width="2"/>

      <!-- left arm (idle sway) -->
      <g>
        {_anim_rotate(58, 176, [0, 0.5, 1], [0, 3, 0], 4.5)}
        {_arm(58, 176, -1)}
      </g>

      <!-- torso shell -->
      <path d="M60 170 Q60 154 76 153 H168 Q184 154 184 170 L178 250 Q176 266 160 266 H84 Q68 266 66 250 Z" fill="url(#rArmor)" stroke="{a['armor_line']}" stroke-width="2"/>
      <path d="M70 160 Q72 157 80 157 H128" stroke="{a['scuff']}" stroke-width="1.8" stroke-linecap="round" opacity="0.7"/>
      <path d="M68 236 H176" stroke="{a['armor_line']}" stroke-width="1.2" opacity="0.6"/>
      <g fill="{a['armor_line']}"><circle cx="72" cy="166" r="2"/><circle cx="172" cy="166" r="2"/><circle cx="76" cy="254" r="2"/><circle cx="168" cy="254" r="2"/></g>
      <path d="M150 242 l7 -1 l2 5 l-6 2 Z" fill="{a['chip']}" opacity="0.5"/>
      <path d="M80 200 l4 3" stroke="{a['scuff']}" stroke-width="1.2" stroke-linecap="round" opacity="0.6"/>
      <g stroke="{a['armor_line']}" stroke-width="2.2" stroke-linecap="round" opacity="0.75">
        <path d="M100 244 H144"/><path d="M100 250 H144"/><path d="M100 256 H144"/>
      </g>
      <text x="80" y="231" font-family="ui-monospace, Consolas, monospace" font-size="8.5" font-weight="700" letter-spacing="1" fill="{a['armor_line']}" opacity="0.85">R-01</text>

      <!-- chest status panel -->
      <rect x="88" y="172" width="68" height="50" rx="8" fill="{a['visor']}" stroke="{a['armor_line']}" stroke-width="1.6"/>
      <circle cx="104" cy="187" r="4.2" fill="{a['led_amber']}" filter="url(#rGlow)">
        <animate attributeName="opacity" values="1;0.55;1" dur="5s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>
      </circle>
      <circle cx="122" cy="187" r="4.2" fill="{a['led_moss']}">
        <animate attributeName="fill" values="{a['led_moss']};{a['led_moss']};{a['led_amber']};{a['led_amber']};{a['led_moss']}" keyTimes="0;0.55;0.6;0.8;1" dur="{t}s" repeatCount="indefinite"/>
      </circle>
      <circle cx="140" cy="187" r="4.2" fill="{a['led_moss']}" opacity="0.35">
        <animate attributeName="opacity" values="0.35;0.35;1;0.35;0.35" keyTimes="0;0.3;0.5;0.7;1" dur="3.4s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(4)}"/>
      </circle>
      {_meter()}

      <!-- right arm: wave, then reach for the flower -->
      <g>
        {_anim_rotate(186, 176, arm_t, arm_a, t)}
        {_arm(186, 176, 1)}
      </g>

      <!-- shoulder joints over the arms -->
      <circle cx="58" cy="176" r="12" fill="url(#rJoint)" stroke="{a['joint_lo']}" stroke-width="1.5"/>
      <circle cx="186" cy="176" r="12" fill="url(#rJoint)" stroke="{a['joint_lo']}" stroke-width="1.5"/>
      <circle cx="58" cy="176" r="4" fill="{a['joint_hi']}"/><circle cx="186" cy="176" r="4" fill="{a['joint_hi']}"/>

      <!-- neck -->
      <rect x="110" y="136" width="24" height="20" rx="4" fill="url(#rJoint)"/>
      <path d="M113 142 H131 M113 148 H131" stroke="{a['joint_lo']}" stroke-width="1.6"/>
      <path d="M134 140 q12 4 10 16" fill="none" stroke="{a['joint']}" stroke-width="2.4" stroke-linecap="round"/>

      <!-- head -->
      <g>
        {_anim_rotate(122, 150, head_t, head_a, t)}

        <!-- antenna sensor -->
        <path d="M99 56 Q97 40 88 24" fill="none" stroke="#6E6853" stroke-width="2.6" stroke-linecap="round"/>
        <circle cx="88" cy="22" r="3.6" fill="{a['led_amber']}"/>
        <circle cx="88" cy="22" r="4" fill="none" stroke="{a['led_amber']}" stroke-width="1.5">
          <animate attributeName="r" values="4;4;15" keyTimes="0;0.4;1" dur="3.2s" repeatCount="indefinite"/>
          <animate attributeName="stroke-opacity" values="0;0.75;0" keyTimes="0;0.4;1" dur="3.2s" repeatCount="indefinite"/>
        </circle>

        <!-- helmet -->
        <path d="M56 102 Q56 54 122 50 Q186 52 188 100 L186 124 Q184 142 166 142 H78 Q60 142 58 126 Z" fill="url(#rArmor)" stroke="{a['armor_line']}" stroke-width="2"/>
        <path d="M70 78 Q84 60 116 57" fill="none" stroke="{a['scuff']}" stroke-width="2.2" stroke-linecap="round" opacity="0.75"/>
        <path d="M60 104 Q64 136 80 138" fill="none" stroke="{a['armor_lo']}" stroke-width="5" stroke-linecap="round" opacity="0.45"/>
        <g stroke="{a['armor_line']}" stroke-width="2" stroke-linecap="round" opacity="0.7">
          <path d="M150 60 l8 3"/><path d="M146 66 l10 3"/><path d="M143 72 l11 3"/>
        </g>
        <path d="M168 132 l6 -1 l1 5 l-6 1 Z" fill="{a['chip']}" opacity="0.5"/>

        <rect x="93" y="49" width="13" height="7" rx="2" fill="url(#rJoint)"/>
        <!-- side lens ("ear") -->
        <circle cx="60" cy="102" r="16" fill="url(#rJoint)" stroke="{a['armor_line']}" stroke-width="2"/>
        <circle cx="60" cy="102" r="8.5" fill="{a['joint_lo']}"/>
        <circle cx="60" cy="102" r="4.5" fill="none" stroke="{a['led_amber']}" stroke-width="1.6">
          <animate attributeName="stroke-opacity" values="0.35;0.95;0.35" dur="3.2s" repeatCount="indefinite"/>
        </circle>

        <!-- visor -->
        <path d="M72 93 Q74 77 94 75 H160 Q176 77 176 95 L174 117 Q172 128 160 128 H88 Q74 128 73 116 Z" fill="{a['visor']}" stroke="{a['armor_line']}" stroke-width="2"/>
        <g clip-path="url(#rVisorClip)">
          <rect x="60" y="72" width="8" height="60" fill="{a['eye']}" opacity="0">
            <animate attributeName="x" values="60;60;182;182" keyTimes="0;0.8;0.93;1" dur="9s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values="0;0;0.14;0" keyTimes="0;0.8;0.88;0.93" dur="9s" repeatCount="indefinite"/>
          </rect>
          <path d="M80 80 Q110 78 130 79" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.08"/>
        </g>

        <!-- eyes -->
        <g filter="url(#rGlow)">
          <animateTransform attributeName="transform" type="translate" values="{eye_v}" keyTimes="{eye_t}" dur="{t}s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(9)}"/>
          <rect x="102" y="92" width="15" height="19" rx="6.5" fill="{a['eye']}">
            <animate attributeName="height" values="19;19;2.5;19;19" keyTimes="{blink_kt}" dur="5.3s" repeatCount="indefinite"/>
            <animate attributeName="y" values="92;92;100.25;92;92" keyTimes="{blink_kt}" dur="5.3s" repeatCount="indefinite"/>
          </rect>
          <rect x="136" y="92" width="15" height="19" rx="6.5" fill="{a['eye']}">
            <animate attributeName="height" values="19;19;2.5;19;19" keyTimes="{blink_kt}" dur="5.3s" repeatCount="indefinite"/>
            <animate attributeName="y" values="92;92;100.25;92;92" keyTimes="{blink_kt}" dur="5.3s" repeatCount="indefinite"/>
          </rect>
        </g>
      </g>
    </g>"""


def _meter() -> str:
    """Five small bars under the LEDs that rise and fall like a signal meter."""
    bars = []
    heights = [(6, 12, 8), (10, 5, 12), (4, 11, 7), (9, 13, 5), (7, 4, 10)]
    for i, (h1, h2, h3) in enumerate(heights):
        x = 101 + i * 9.5
        base = 214
        vals_h = f"{h1};{h2};{h3};{h1}"
        vals_y = f"{base - h1};{base - h2};{base - h3};{base - h1}"
        bars.append(
            f'<rect x="{x}" y="{base - h1}" width="5" height="{h1}" rx="1.5" fill="{R["led_moss"]}" opacity="0.8">'
            f'<animate attributeName="height" values="{vals_h}" dur="{2.6 + i * 0.35:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(3)}"/>'
            f'<animate attributeName="y" values="{vals_y}" dur="{2.6 + i * 0.35:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(3)}"/>'
            f"</rect>"
        )
    return "\n      ".join(bars)


def mini_robot(fill_shadow: str = "#000") -> str:
    """A 34 x 30 static R-01 used by the activity rover (origin top-left)."""
    a = R
    return f"""
    <rect x="3" y="20" width="28" height="9" rx="4.5" fill="{a['joint']}"/>
    <circle cx="9" cy="24.5" r="2.4" fill="{a['joint_hi']}"/><circle cx="25" cy="24.5" r="2.4" fill="{a['joint_hi']}"/>
    <rect x="9" y="12" width="16" height="9" rx="3" fill="{a['armor']}" stroke="{a['armor_line']}" stroke-width="1"/>
    <circle cx="14" cy="16" r="1.4" fill="{a['led_amber']}"/><circle cx="19" cy="16" r="1.4" fill="{a['led_moss']}"/>
    <path d="M7 9 Q7 1 17 0.5 Q27 1 27 8 L26.5 11 Q26 13 23.5 13 H10.5 Q8 13 7.6 11 Z" fill="{a['armor']}" stroke="{a['armor_line']}" stroke-width="1"/>
    <rect x="12.5" y="4.5" width="12" height="6" rx="2.5" fill="{a['visor']}"/>
    <rect x="15" y="6" width="2.4" height="3" rx="1" fill="{a['eye']}"/><rect x="20" y="6" width="2.4" height="3" rx="1" fill="{a['eye']}"/>"""
