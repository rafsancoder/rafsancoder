"""Build the animated hero banners (assets/hero-dark.svg, assets/hero-light.svg).

Scene: an engineer's drafting sheet on the left that fades into a sunlit
forest floor on the right, where R-01 (see robot.py) waves and tends a small
flower. SMIL animation only; no JavaScript, external images or web fonts.

    python scripts/build_hero.py
"""

import math
import random
from pathlib import Path

from palette import MONO, SANS, THEMES, splines
from robot import defs as robot_defs, flower, mini_robot, robot

ROOT = Path(__file__).resolve().parent.parent
W, H = 1200, 420


def fern(x: float, y: float, length: float, angle: float, t: dict, sway: float, dur: float, leaflets: int = 9, dark: bool = False) -> str:
    """A simple fern frond: curved stem with alternating leaflets, swaying."""
    c1, c2 = (t["fg_fern"], t["fg_fern_hi"]) if dark else (t["fern"], t["fern_hi"])
    parts = []
    for i in range(1, leaflets + 1):
        f = i / (leaflets + 1)
        px, py = 0, -length * f
        size = length * 0.21 * (1 - f * 0.75)
        for side in (-1, 1):
            rot = side * (62 - f * 20)
            parts.append(
                f'<path d="M0 0 q{size * 0.5:.1f} {-size * 0.28:.1f} {size:.1f} 0 q{-size * 0.5:.1f} {size * 0.28:.1f} {-size:.1f} 0 Z" '
                f'transform="translate({px} {py:.1f}) rotate({-90 + rot:.1f})" fill="{c1 if i % 2 else c2}"/>'
            )
    stem = f'<path d="M0 0 Q{length * 0.08:.1f} {-length * 0.5:.1f} 0 {-length:.1f}" fill="none" stroke="{c1}" stroke-width="{max(1.6, length / 60):.1f}"/>'
    vals = f"{angle} 0 0;{angle + sway} 0 0;{angle} 0 0"
    return (
        f'<g transform="translate({x} {y})"><g>'
        f'<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>'
        f"{stem}{''.join(parts)}</g></g>"
    )


def grass(x: float, y: float, t: dict, n: int, seed: int) -> str:
    rnd = random.Random(seed)
    blades = []
    for i in range(n):
        bx = x + i * 5 + rnd.uniform(-2, 2)
        h = rnd.uniform(10, 24)
        lean = rnd.uniform(-6, 6)
        blades.append(f'<path d="M{bx:.1f} {y} q{lean / 2:.1f} {-h / 2:.1f} {lean:.1f} {-h:.1f}" stroke="{t["fern_hi"] if i % 3 else t["fern"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    return "".join(blades)


def forest(t: dict) -> str:
    """Background trunks, light rays and the mossy ground on the right."""
    out = []
    # light rays from a sun just off the top-right corner
    rays = [(-150, 260, 9), (-40, 320, 11), (80, 230, 13)]
    for i, (dx, spread, dur) in enumerate(rays):
        sx = 1110
        x1, x2 = 760 + dx, 760 + dx + spread * 0.35
        out.append(
            f'<path d="M{sx} -20 L{sx + 40} -20 L{x2:.0f} {H} L{x1:.0f} {H} Z" fill="{t["sun"]}" opacity="{t["ray_op"]}">'
            f'<animate attributeName="opacity" values="{t["ray_op"]};{float(t["ray_op"]) * 0.4:.3f};{t["ray_op"]}" dur="{dur}s" begin="{-i * 3}s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>'
            f"</path>"
        )
    # distant trunks, fading into haze at the top
    for x, w in [(690, 26), (742, 10), (1086, 34), (1150, 16), (1188, 22)]:
        out.append(
            f'<rect x="{x}" y="-10" width="{w}" height="{H}" fill="{t["trunk"]}" mask="url(#trunkFade)"/>'
            f'<rect x="{x + w - 3}" y="-10" width="3" height="{H}" fill="{t["trunk_edge"]}" mask="url(#trunkFade)"/>'
        )
    # ground: a soft mossy mound under the robot
    out.append(
        f'<path d="M600 {H} C660 380 720 366 820 366 C930 366 1010 360 1080 362 C1140 364 1180 372 1200 376 V{H} Z" fill="{t["ground"]}"/>'
        f'<path d="M640 392 C720 368 780 366 820 366 C930 366 1010 360 1080 362 C1140 364 1180 372 1200 376" fill="none" stroke="{t["ground_hi"]}" stroke-width="2" opacity="0.8"/>'
    )
    return "\n  ".join(out)


def motes(t: dict) -> str:
    """Golden dust drifting slowly upward through the light."""
    rnd = random.Random(7)
    out = []
    for i in range(14):
        x = rnd.uniform(640, 1180)
        y = rnd.uniform(140, 380)
        r = rnd.choice([1.1, 1.4, 1.8, 2.2])
        dur = rnd.uniform(14, 24)
        dx, dy = rnd.uniform(-25, 25), -rnd.uniform(50, 110)
        begin = -rnd.uniform(0, dur)
        out.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{t["mote"]}" opacity="0">'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx:.0f} {dy:.0f}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;0.85;0.85;0" keyTimes="0;0.25;0.7;1" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
            f"</circle>"
        )
    return "\n  ".join(out)


def circuit(t: dict) -> str:
    """Drafting-sheet traces; the long one grows into a leaf near the ground."""
    tr = t["trace"]
    main = "M40 376 H296 L318 354 H520 L540 334 H630 C660 334 676 352 700 352"
    paths = [main, "M296 376 V398 H480", "M630 334 V300 L650 280 H690"]
    out = [f'<path d="{p}" fill="none" stroke="{tr}" stroke-width="1.8"/>' for p in paths]
    for x, y in [(40, 376), (480, 398), (690, 280), (296, 376)]:
        out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{t["bg"]}" stroke="{tr}" stroke-width="1.8"/>')
    # the trace ends in a small leaf, where the drawing meets the forest
    out.append(
        f'<path d="M700 352 q14 -14 30 -8 q-10 16 -30 8 Z" fill="{t["fern"]}" opacity="0.9"/>'
        f'<path d="M700 352 q14 -6 28 -7" stroke="{t["fern_hi"]}" stroke-width="1" fill="none"/>'
    )
    out.append(
        f'<path d="{main}" fill="none" stroke="{t["gold"]}" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="22 900" opacity="0.85">'
        f'<animate attributeName="stroke-dashoffset" values="22;-700" dur="7s" repeatCount="indefinite"/></path>'
    )
    return "\n  ".join(out)


def chips(t: dict) -> str:
    out = []
    x = 60
    for i, label in enumerate(["SENSE", "THINK", "MOVE"]):
        w = 88
        out.append(
            f'<g transform="translate({x} 296)">'
            f'<rect width="{w}" height="30" rx="6" fill="{t["chip_bg"]}" stroke="{t["chip_edge"]}" stroke-width="1.3"/>'
            f'<circle cx="16" cy="15" r="4" fill="{t["gold"]}" opacity="0.3">'
            f'<animate attributeName="opacity" values="0.3;1;1;0.3;0.3" keyTimes="0;0.08;0.3;0.4;1" dur="4.2s" begin="{i * 1.4}s" repeatCount="indefinite"/></circle>'
            f'<text x="{w / 2 + 7}" y="19.5" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="1.8" fill="{t["muted"]}">{label}</text>'
            f"</g>"
        )
        if i < 2:
            out.append(f'<path d="M{x + w + 5} 311 h16" stroke="{t["chip_edge"]}" stroke-width="1.5" stroke-dasharray="2 3"/>')
        x += w + 26
    return "\n  ".join(out)


def hero(theme: str) -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
  <title id="title">Rafsan's Robotics Lab: Asikul Haque Rafsan</title>
  <desc id="desc">Banner with the name Asikul Haque Rafsan, the subtitle Robotics, Embedded Systems, AI and IoT, and the tagline Building things that sense, think and move. A drafting grid on the left fades into a sunlit forest floor on the right, where a yellow industrial robot called R-01 blinks, waves, and now and then leans down to touch a small pink flower.</desc>
  <defs>
    <pattern id="gridMinor" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M20 0H0V20" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_minor']}" stroke-width="1"/>
    </pattern>
    <pattern id="gridMajor" width="100" height="100" patternUnits="userSpaceOnUse">
      <rect width="100" height="100" fill="url(#gridMinor)"/>
      <path d="M100 0H0V100" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_major']}" stroke-width="1"/>
    </pattern>
    <linearGradient id="gridFade" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.5" stop-color="#fff" stop-opacity="0.75"/>
      <stop offset="0.75" stop-color="#fff" stop-opacity="0.1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="gridMask"><rect width="{W}" height="{H}" fill="url(#gridFade)"/></mask>
    <linearGradient id="trunkGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0.15"/>
      <stop offset="0.6" stop-color="#fff" stop-opacity="0.9"/>
      <stop offset="1" stop-color="#fff" stop-opacity="1"/>
    </linearGradient>
    <mask id="trunkFade" maskUnits="userSpaceOnUse" x="0" y="-10" width="{W}" height="{H + 10}"><rect y="-10" width="{W}" height="{H + 10}" fill="url(#trunkGrad)"/></mask>
    <radialGradient id="sun" cx="1080" cy="-30" r="560" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{t['sun']}" stop-opacity="{t['sun_op']}"/>
      <stop offset="0.55" stop-color="{t['sun']}" stop-opacity="{float(t['sun_op']) * 0.3:.3f}"/>
      <stop offset="1" stop-color="{t['sun']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['bg']}" stop-opacity="0"/>
      <stop offset="1" stop-color="{t['forest']}" stop-opacity="0.55"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="16"/></clipPath>
    {robot_defs()}
  </defs>

  <g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{t['bg']}"/>
  <rect y="200" width="{W}" height="{H - 200}" fill="url(#floor)"/>
  <rect width="{W}" height="{H}" fill="url(#gridMajor)" mask="url(#gridMask)"/>
  <rect width="{W}" height="{H}" fill="url(#sun)"/>

  {forest(t)}

  <!-- drafting marks -->
  <g stroke="{t['chip_edge']}" stroke-width="1.5" fill="none">
    <path d="M24 44V24H44"/><path d="M24 376V396H44"/>
  </g>

  {circuit(t)}

  <!-- left column: identity -->
  <text x="60" y="94" font-family="{MONO}" font-size="14" letter-spacing="3.5" fill="{t['label']}">RAFSAN'S ROBOTICS LAB</text>
  <path d="M60 108 H112" stroke="{t['gold']}" stroke-width="2.5" stroke-linecap="round"/>
  <text x="57" y="166" font-family="{SANS}" font-size="56" font-weight="700" letter-spacing="-0.5" fill="{t['text']}">Asikul Haque Rafsan</text>
  <text x="60" y="210" font-family="{SANS}" font-size="23" font-weight="600" fill="{t['gold']}">Robotics · Embedded Systems · AI · IoT</text>
  <text x="60" y="251" font-family="{SANS}" font-size="20" fill="{t['muted']}">Building things that sense, think and move.</text>
  {chips(t)}

  <!-- foreground: robot, flower, ferns -->
  <g transform="translate(790 36)">
    {robot(t['shadow'], t['shadow_op'])}
    {flower()}
  </g>
  {fern(760, 384, 70, -28, t, 3, 6.5)}
  {fern(778, 388, 52, -8, t, -2.5, 7.5, 7)}
  {fern(1130, 380, 78, 22, t, -3, 7)}
  {fern(1158, 386, 56, 40, t, 2.5, 8, 7)}
  {grass(800, 372, t, 7, 1)}
  {grass(1060, 368, t, 8, 2)}
  {fern(1214, 436, 170, -52, t, 2, 9, 11, True)}
  {fern(1176, 446, 120, -18, t, -2, 8, 9, True)}
  {fern(706, 444, 120, 40, t, 2, 8.5, 9, True)}
  {motes(t)}

  <text x="1176" y="36" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{t['muted']}" opacity="0.75">SHEET 02 · R-01 FIELD UNIT</text>
  </g>
</svg>
"""


def footer(theme: str) -> str:
    """Closing strip: forest floor, a parked mini R-01 and a sprout that grows."""
    t = THEMES[theme]
    fh = 120
    blink = "0;0.92;0.95;0.98;1"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {fh}" width="{W}" height="{fh}" role="img" aria-labelledby="ftitle">
  <title id="ftitle">Footer: a small yellow robot parked beside a growing sprout on the forest floor</title>
  <defs>
    <clipPath id="fframe"><rect width="{W}" height="{fh}" rx="16"/></clipPath>
    <radialGradient id="fsun" cx="900" cy="-40" r="420" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{t['sun']}" stop-opacity="{float(t['sun_op']) * 0.8:.2f}"/>
      <stop offset="1" stop-color="{t['sun']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g clip-path="url(#fframe)">
  <rect width="{W}" height="{fh}" fill="{t['bg']}"/>
  <rect width="{W}" height="{fh}" fill="url(#fsun)"/>
  <path d="M0 96 C200 90 420 98 600 94 C800 90 1000 97 1200 92 V{fh} H0 Z" fill="{t['ground']}"/>
  <path d="M0 96 C200 90 420 98 600 94 C800 90 1000 97 1200 92" fill="none" stroke="{t['ground_hi']}" stroke-width="2"/>
  <path d="M60 70 H420" stroke="{t['trace']}" stroke-width="1.6"/>
  <circle cx="60" cy="70" r="4" fill="{t['bg']}" stroke="{t['trace']}" stroke-width="1.6"/>
  <path d="M60 70 H420" stroke="{t['gold']}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="16 600" opacity="0.8">
    <animate attributeName="stroke-dashoffset" values="16;-380" dur="6s" repeatCount="indefinite"/>
  </path>
  <path d="M420 70 q14 -14 30 -8 q-10 16 -30 8 Z" fill="{t['fern']}"/>
  <text x="60" y="52" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{t['label']}">END OF SHEET 02</text>
  {fern(560, 98, 46, -30, t, 3, 7, 7)}
  {fern(1100, 96, 60, 25, t, -3, 8, 8)}
  {fern(1130, 100, 42, 50, t, 2, 6.5, 6)}
  {grass(640, 95, t, 6, 3)}
  {grass(960, 94, t, 7, 4)}
  <g transform="translate(846 38) scale(1.7)">
    {mini_robot()}
    <rect x="15" y="6" width="2.4" height="3" rx="1" fill="#141813" opacity="0">
      <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{blink}" dur="5s" repeatCount="indefinite"/>
    </rect>
    <rect x="20" y="6" width="2.4" height="3" rx="1" fill="#141813" opacity="0">
      <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{blink}" dur="5s" repeatCount="indefinite"/>
    </rect>
  </g>
  <g transform="translate(924 96) scale(1.6)">
    <g>
      <animateTransform attributeName="transform" type="scale" values="0.55;1;1;0.55" keyTimes="0;0.4;0.85;1" dur="14s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(3)}"/>
      <path d="M0 0 C-2 -10 2 -18 -1 -26" fill="none" stroke="#6F8A3A" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M-1 -14 q10 -8 16 -3 q-7 8 -16 3 Z" fill="#6F8A3A"/>
      <path d="M-1 -22 q-11 -7 -15 -1 q7 6 15 1 Z" fill="#809B45"/>
      <circle cx="-1" cy="-28" r="3.4" fill="#E6B3BF"/>
    </g>
  </g>
  </g>
</svg>
"""


def main() -> None:
    out_dir = ROOT / "assets"
    out_dir.mkdir(exist_ok=True)
    for theme in THEMES:
        path = out_dir / f"hero-{theme}.svg"
        path.write_text(hero(theme), encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size} bytes)")
        fpath = out_dir / f"footer-{theme}.svg"
        fpath.write_text(footer(theme), encoding="utf-8", newline="\n")
        print(f"wrote {fpath.relative_to(ROOT)} ({fpath.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
