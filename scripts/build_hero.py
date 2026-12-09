"""Build the animated hero banners (assets/hero-dark.svg, assets/hero-light.svg).

The robot mascot "R-01" is drawn by hand with plain SVG shapes and animated
with SMIL only (no JavaScript, no external images or fonts). Run:

    python scripts/build_hero.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

THEMES = {
    "dark": {
        "bg": "#101820",
        "panel": "#192630",
        "silver": "#B9C9D4",
        "metal": "#2A3A46",
        "screen": "#0B1117",
        "teal": "#67D5CF",
        "amber": "#FFC776",
        "text": "#EDF4F6",
        "muted": "#9BAEB9",
        "grid": "#67D5CF",
        "grid_minor": "0.05",
        "grid_major": "0.10",
        "trace": "#3C5361",
        "shadow": "#000000",
        "shadow_op": "0.45",
    },
    "light": {
        "bg": "#F3F7F9",
        "panel": "#FFFFFF",
        "silver": "#7F95A3",
        "metal": "#DCE6EC",
        "screen": "#101820",
        "teal": "#1C8C86",
        "amber": "#B9770E",
        "text": "#101820",
        "muted": "#46596A",
        "grid": "#1C5C70",
        "grid_minor": "0.06",
        "grid_major": "0.11",
        "trace": "#B4C6D1",
        "shadow": "#101820",
        "shadow_op": "0.16",
    },
}

# Robot's own palette: the visor and chest screens stay dark in both themes so
# the LED eyes keep the same glow; these are the "lit" colours on the screens.
SCREEN_TEAL = "#67D5CF"
SCREEN_AMBER = "#FFC776"

SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', 'Cascadia Mono', Consolas, 'Liberation Mono', monospace"

EASE = "0.45 0 0.55 1"


def splines(n: int) -> str:
    return ";".join([EASE] * n)


def robot(t: dict) -> str:
    """The R-01 mascot in a 240 x 330 local box."""
    s = t
    wave_vals = ";".join(f"{a} 196 180" for a in (0, 0, -138, -160, -138, -160, -138, 0, 0))
    wave_times = "0;0.58;0.64;0.68;0.72;0.76;0.80;0.88;1"
    # ECG-like waveform, one period = 42 px, drawn over 3 periods so it can
    # slide left by one period and loop seamlessly.
    period = "l10 0 l4 -6 l4 12 l4 -18 l4 18 l3 -6 l13 0"
    wave_path = "M0 20 " + " ".join([period] * 4)
    return f"""
  <g id="robot" transform="translate(800 8) scale(1.12)">
    <!-- ground shadow breathes against the body bob -->
    <ellipse cx="120" cy="330" rx="84" ry="7" fill="{s['shadow']}" opacity="{s['shadow_op']}">
      <animate attributeName="rx" values="84;76;84" dur="4s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>
    </ellipse>

    <!-- drive base: stays on the ground -->
    <g id="base">
      <rect x="96" y="274" width="48" height="16" rx="4" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="2"/>
      <rect x="52" y="288" width="136" height="36" rx="18" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="3"/>
      <g fill="{s['panel']}" stroke="{s['silver']}" stroke-width="2.5">
        <circle cx="74" cy="306" r="10"/><circle cx="120" cy="306" r="10"/><circle cx="166" cy="306" r="10"/>
      </g>
      <g fill="{s['silver']}"><circle cx="74" cy="306" r="3"/><circle cx="120" cy="306" r="3"/><circle cx="166" cy="306" r="3"/></g>
    </g>

    <!-- upper body: bobs gently -->
    <g id="upper">
      <animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="4s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>

      <!-- left arm (viewer's left): small idle sway -->
      <g>
        <animateTransform attributeName="transform" type="rotate" values="0 52 180;4 52 180;0 52 180" dur="4s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>
        <rect x="30" y="172" width="22" height="70" rx="11" fill="{s['panel']}" stroke="{s['silver']}" stroke-width="3"/>
        <circle cx="41" cy="250" r="12" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="3"/>
      </g>

      <!-- right arm: waits, then waves hello, then rests (10 s loop) -->
      <g>
        <animateTransform attributeName="transform" type="rotate" values="{wave_vals}" keyTimes="{wave_times}" dur="10s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(8)}"/>
        <rect x="188" y="172" width="22" height="70" rx="11" fill="{s['panel']}" stroke="{s['silver']}" stroke-width="3"/>
        <circle cx="199" cy="250" r="12" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="3"/>
      </g>

      <!-- torso -->
      <rect x="58" y="158" width="124" height="118" rx="22" fill="{s['panel']}" stroke="{s['silver']}" stroke-width="3"/>
      <circle cx="66" cy="180" r="9" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="2.5"/>
      <circle cx="174" cy="180" r="9" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="2.5"/>

      <!-- chest screen with a scrolling waveform -->
      <rect x="78" y="174" width="84" height="42" rx="8" fill="{s['screen']}"/>
      <g clip-path="url(#chestClip)">
        <path d="{wave_path}" transform="translate(80 175)" fill="none" stroke="{SCREEN_TEAL}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" opacity="0.95">
          <animateTransform attributeName="transform" type="translate" values="80 175;38 175" dur="2.6s" repeatCount="indefinite"/>
        </path>
      </g>

      <!-- status LEDs: power (steady), link (teal/amber), activity (slow pulse) -->
      <circle cx="98" cy="236" r="6" fill="{SCREEN_TEAL}">
        <animate attributeName="opacity" values="1;0.75;1" dur="5s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>
      </circle>
      <circle cx="120" cy="236" r="6" fill="{SCREEN_TEAL}">
        <animate attributeName="fill" values="{SCREEN_TEAL};{SCREEN_TEAL};{SCREEN_AMBER};{SCREEN_AMBER};{SCREEN_TEAL}" keyTimes="0;0.45;0.55;0.85;1" dur="9s" repeatCount="indefinite"/>
      </circle>
      <circle cx="142" cy="236" r="6" fill="{SCREEN_AMBER}" opacity="0.35">
        <animate attributeName="opacity" values="0.35;0.35;1;0.35;0.35" keyTimes="0;0.3;0.5;0.7;1" dur="3.5s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(4)}"/>
      </circle>
      <text x="120" y="262" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{s['muted']}">R-01</text>

      <!-- neck -->
      <rect x="104" y="144" width="32" height="16" rx="4" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="2.5"/>

      <!-- head: tilts now and then -->
      <g>
        <animateTransform attributeName="transform" type="rotate" values="0 120 150;0 120 150;-4 120 150;-4 120 150;0 120 150;0 120 150" keyTimes="0;0.2;0.27;0.4;0.47;1" dur="13s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(5)}"/>

        <!-- antenna with a soft pulse -->
        <line x1="120" y1="50" x2="120" y2="22" stroke="{s['silver']}" stroke-width="3" stroke-linecap="round"/>
        <circle cx="120" cy="16" r="7" fill="{s['amber']}" fill-opacity="0" stroke="{s['amber']}" stroke-width="2">
          <animate attributeName="r" values="7;20" dur="3s" repeatCount="indefinite"/>
          <animate attributeName="stroke-opacity" values="0.7;0" dur="3s" repeatCount="indefinite"/>
        </circle>
        <circle cx="120" cy="16" r="7" fill="{s['amber']}">
          <animate attributeName="opacity" values="1;0.6;1" dur="3s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(2)}"/>
        </circle>

        <rect x="38" y="82" width="14" height="32" rx="5" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="2.5"/>
        <rect x="188" y="82" width="14" height="32" rx="5" fill="{s['metal']}" stroke="{s['silver']}" stroke-width="2.5"/>
        <rect x="48" y="48" width="144" height="98" rx="26" fill="{s['panel']}" stroke="{s['silver']}" stroke-width="3"/>
        <rect x="64" y="64" width="112" height="64" rx="16" fill="{s['screen']}"/>

        <!-- LED eyes: glance left/right occasionally, blink every ~5 s -->
        <g filter="url(#glow)">
          <animateTransform attributeName="transform" type="translate" values="0 0;0 0;6 0;6 0;0 0;0 0;-6 0;-6 0;0 0" keyTimes="0;0.15;0.2;0.32;0.37;0.62;0.67;0.78;0.83" dur="12s" repeatCount="indefinite" calcMode="spline" keySplines="{splines(8)}"/>
          <rect x="88" y="80" width="18" height="26" rx="8" fill="{SCREEN_TEAL}">
            <animate attributeName="height" values="26;26;3;26;26" keyTimes="0;0.9;0.93;0.96;1" dur="5.2s" repeatCount="indefinite"/>
            <animate attributeName="y" values="80;80;91.5;80;80" keyTimes="0;0.9;0.93;0.96;1" dur="5.2s" repeatCount="indefinite"/>
          </rect>
          <rect x="134" y="80" width="18" height="26" rx="8" fill="{SCREEN_TEAL}">
            <animate attributeName="height" values="26;26;3;26;26" keyTimes="0;0.9;0.93;0.96;1" dur="5.2s" repeatCount="indefinite"/>
            <animate attributeName="y" values="80;80;91.5;80;80" keyTimes="0;0.9;0.93;0.96;1" dur="5.2s" repeatCount="indefinite"/>
          </rect>
        </g>
        <path d="M108 116 q12 7 24 0" fill="none" stroke="{SCREEN_TEAL}" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>
      </g>
    </g>
  </g>"""


def circuit(t: dict) -> str:
    """Minimal circuit traces with a slow signal pulse travelling along them."""
    tr = t["trace"]
    paths = [
        "M40 372 H300 L322 350 H520 L540 330 H640",
        "M640 330 H700 L720 310 H790",
        "M1170 60 V120 L1150 140 V230",
        "M640 372 H760 L780 392 H1180",
    ]
    out = []
    for p in paths:
        out.append(f'<path d="{p}" fill="none" stroke="{tr}" stroke-width="2"/>')
    pads = [(40, 372), (640, 330), (790, 310), (1170, 60), (1150, 230), (640, 372), (1180, 392)]
    for x, y in pads:
        out.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{t["bg"]}" stroke="{tr}" stroke-width="2"/>')
    # one pulse on the long bottom-left trace, one on the right
    out.append(
        f'<path d="{paths[0]}" fill="none" stroke="{t["teal"]}" stroke-width="2.5" stroke-linecap="round" '
        f'stroke-dasharray="26 900" opacity="0.8"><animate attributeName="stroke-dashoffset" values="26;-640" '
        f'dur="6s" repeatCount="indefinite"/></path>'
    )
    out.append(
        f'<path d="{paths[2]}" fill="none" stroke="{t["amber"]}" stroke-width="2.5" stroke-linecap="round" '
        f'stroke-dasharray="18 400" opacity="0.7"><animate attributeName="stroke-dashoffset" values="18;-200" '
        f'dur="4.5s" begin="1.5s" repeatCount="indefinite"/></path>'
    )
    return "\n  ".join(out)


def pills(t: dict) -> str:
    """SENSE / THINK / MOVE chips that light up in sequence."""
    out = []
    labels = ["SENSE", "THINK", "MOVE"]
    x = 60
    for i, label in enumerate(labels):
        w = 86
        begin = f"{i * 1.2}s"
        out.append(
            f'<g transform="translate({x} 300)">'
            f'<rect width="{w}" height="30" rx="15" fill="{t["panel"]}" stroke="{t["trace"]}" stroke-width="1.5"/>'
            f'<circle cx="17" cy="15" r="4.5" fill="{t["teal"]}" opacity="0.3">'
            f'<animate attributeName="opacity" values="0.3;1;1;0.3;0.3" keyTimes="0;0.08;0.3;0.38;1" dur="3.6s" begin="{begin}" repeatCount="indefinite"/></circle>'
            f'<text x="{w/2 + 7}" y="20" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{t["muted"]}">{label}</text>'
            f"</g>"
        )
        if i < 2:
            out.append(
                f'<path d="M{x + w + 6} 315 h14" stroke="{t["trace"]}" stroke-width="2" stroke-linecap="round"/>'
            )
        x += w + 26
    return "\n  ".join(out)


def hero(theme: str) -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-labelledby="title desc">
  <title id="title">Rafsan's Robotics Lab: Asikul Haque Rafsan</title>
  <desc id="desc">Banner with the name Asikul Haque Rafsan, the subtitle Robotics, Embedded Systems, AI and IoT, and the tagline Building things that sense, think and move. On the right, a small animated robot called R-01 blinks, glances around, shows a waveform on its chest and waves now and then, on a blueprint grid with circuit traces.</desc>
  <defs>
    <pattern id="gridMinor" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M20 0H0V20" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_minor']}" stroke-width="1"/>
    </pattern>
    <pattern id="gridMajor" width="100" height="100" patternUnits="userSpaceOnUse">
      <rect width="100" height="100" fill="url(#gridMinor)"/>
      <path d="M100 0H0V100" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_major']}" stroke-width="1"/>
    </pattern>
    <linearGradient id="fade" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0.35"/>
      <stop offset="0.55" stop-color="#fff" stop-opacity="0.8"/>
      <stop offset="1" stop-color="#fff" stop-opacity="1"/>
    </linearGradient>
    <mask id="gridMask"><rect width="1200" height="420" fill="url(#fade)"/></mask>
    <clipPath id="chestClip"><rect x="80" y="176" width="80" height="38" rx="6"/></clipPath>
    <clipPath id="frame"><rect width="1200" height="420" rx="18"/></clipPath>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <g clip-path="url(#frame)">
  <rect width="1200" height="420" fill="{t['bg']}"/>
  <rect width="1200" height="420" fill="url(#gridMajor)" mask="url(#gridMask)"/>

  <!-- drafting marks -->
  <g stroke="{t['trace']}" stroke-width="1.5" fill="none">
    <path d="M24 44V24H44"/><path d="M1156 24H1176V44"/><path d="M24 376V396H44"/>
  </g>
  <text x="1176" y="406" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{t['muted']}" opacity="0.8">SHEET 01 / R-01 MASCOT</text>

  {circuit(t)}

  <!-- left column: identity -->
  <text x="60" y="92" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{t['teal']}">RAFSAN'S ROBOTICS LAB</text>
  <text x="58" y="160" font-family="{SANS}" font-size="56" font-weight="700" fill="{t['text']}">Asikul Haque Rafsan</text>
  <text x="60" y="206" font-family="{SANS}" font-size="24" font-weight="600" fill="{t['amber']}">Robotics · Embedded Systems · AI · IoT</text>
  <text x="60" y="250" font-family="{SANS}" font-size="21" fill="{t['muted']}">Building things that sense, think and move.</text>
  {pills(t)}

  {robot(t)}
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


if __name__ == "__main__":
    main()
