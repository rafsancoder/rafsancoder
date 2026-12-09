"""Build the robot-themed activity panel from real GitHub contribution data.

Writes assets/activity-dark.svg and assets/activity-light.svg.

Data source: the GitHub GraphQL contribution calendar for PROFILE_LOGIN
(default: rafsancoder). Needs a token in GITHUB_TOKEN or GH_TOKEN; in GitHub
Actions the built-in GITHUB_TOKEN is enough. If the request fails, the script
exits with an error and leaves the existing SVGs untouched, so the last good
panel stays on the profile (static fallback).

    GITHUB_TOKEN=... python scripts/build_activity.py
"""

from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGIN = os.environ.get("PROFILE_LOGIN", "rafsancoder")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel weekday } }
      }
    }
  }
}
"""

LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]

THEMES = {
    "dark": {
        "bg": "#101820", "panel": "#192630", "edge": "#2C3E4B", "silver": "#B9C9D4",
        "teal": "#67D5CF", "amber": "#FFC776", "text": "#EDF4F6", "muted": "#9BAEB9",
        "cells": ["#1E2D38", "#24525A", "#33807F", "#4CAFAA", "#67D5CF"],
        "grid": "#67D5CF", "grid_op": "0.05",
    },
    "light": {
        "bg": "#F3F7F9", "panel": "#FFFFFF", "edge": "#C9D7DF", "silver": "#7F95A3",
        "teal": "#1C8C86", "amber": "#B9770E", "text": "#101820", "muted": "#46596A",
        "cells": ["#E3ECF1", "#A9DDD9", "#6CC3BD", "#2FA39C", "#16736E"],
        "grid": "#1C5C70", "grid_op": "0.06",
    },
}

SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', 'Cascadia Mono', Consolas, 'Liberation Mono', monospace"


def fetch() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("No token: set GITHUB_TOKEN or GH_TOKEN.")
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-activity-builder",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        sys.exit(f"GraphQL error: {payload.get('errors')}")
    return payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def stats(days: list[dict]) -> dict:
    active = [d for d in days if d["contributionCount"] > 0]
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, run)
    busiest = max(days, key=lambda d: (d["contributionCount"], d["date"])) if days else None
    return {"active": len(active), "longest": longest, "busiest": busiest}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(cal: dict, theme: str) -> str:
    t = THEMES[theme]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    total = cal["totalContributions"]
    st = stats(days)
    first, last = days[0]["date"], days[-1]["date"]
    last_fmt = dt.date.fromisoformat(last).strftime("%d %b %Y")

    cell, gap = 13, 4
    step = cell + gap
    gx, gy = 60, 128
    width = 1200
    grid_w = len(weeks) * step - gap

    # LED matrix cells
    cells = []
    busiest_date = st["busiest"]["date"] if st["busiest"] and st["busiest"]["contributionCount"] else None
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            x = gx + wi * step
            y = gy + d["weekday"] * step
            lvl = LEVELS.index(d["contributionLevel"]) if d["contributionLevel"] in LEVELS else 0
            n = d["contributionCount"]
            label = f'{d["date"]}: {n} contribution{"s" if n != 1 else ""}'
            cells.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{t["cells"][lvl]}">'
                f"<title>{label}</title></rect>"
            )
            if d["date"] == busiest_date:
                cells.append(
                    f'<rect x="{x - 3}" y="{y - 3}" width="{cell + 6}" height="{cell + 6}" rx="5.5" fill="none" '
                    f'stroke="{t["amber"]}" stroke-width="2"/>'
                )

    # month labels
    months = []
    prev = None
    for wi, w in enumerate(weeks):
        m = w["contributionDays"][0]["date"][:7]
        if m != prev and wi < len(weeks) - 2:
            months.append(
                f'<text x="{gx + wi * step}" y="{gy - 12}" font-family="{MONO}" font-size="13" fill="{t["muted"]}">'
                f'{dt.date.fromisoformat(m + "-01").strftime("%b")}</text>'
            )
        prev = m

    day_labels = "".join(
        f'<text x="{gx - 10}" y="{gy + i * step + 11}" text-anchor="end" font-family="{MONO}" font-size="12" '
        f'fill="{t["muted"]}">{name}</text>'
        for i, name in ((1, "Mon"), (3, "Wed"), (5, "Fri"))
    )

    # rover that patrols the rail under the matrix
    rail_y = gy + 7 * step + 22
    rover = f"""
  <line x1="{gx}" y1="{rail_y + 13}" x2="{gx + grid_w}" y2="{rail_y + 13}" stroke="{t['edge']}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>
  <g>
    <animateTransform attributeName="transform" type="translate" values="{gx} {rail_y};{gx + grid_w - 34} {rail_y};{gx} {rail_y}" keyTimes="0;0.5;1" dur="36s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
    <path d="M17 -34 L5 -4 H29 Z" fill="{t['teal']}" opacity="0.12"/>
    <line x1="17" y1="-4" x2="17" y2="-12" stroke="{t['silver']}" stroke-width="2"/>
    <circle cx="17" cy="-14" r="3" fill="{t['amber']}"/>
    <rect x="2" y="-4" width="30" height="12" rx="4" fill="{t['panel']}" stroke="{t['silver']}" stroke-width="2"/>
    <rect x="20" y="-1" width="8" height="5" rx="2" fill="{t['teal']}"/>
    <circle cx="9" cy="10" r="4" fill="{t['panel']}" stroke="{t['silver']}" stroke-width="2"/>
    <circle cx="25" cy="10" r="4" fill="{t['panel']}" stroke="{t['silver']}" stroke-width="2"/>
  </g>"""

    # legend
    lx = gx + grid_w - 5 * step - 70
    legend = [f'<text x="{lx - 8}" y="{rail_y + 46}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["muted"]}">less</text>']
    for i, c in enumerate(t["cells"]):
        legend.append(f'<rect x="{lx + i * step}" y="{rail_y + 35}" width="{cell}" height="{cell}" rx="3.5" fill="{c}"/>')
    legend.append(f'<text x="{lx + 5 * step + 4}" y="{rail_y + 46}" font-family="{MONO}" font-size="13" fill="{t["muted"]}">more</text>')
    legend.append(f'<rect x="{lx + 5 * step + 52}" y="{rail_y + 35}" width="{cell}" height="{cell}" rx="3.5" fill="none" stroke="{t["amber"]}" stroke-width="2"/>')
    legend.append(f'<text x="{lx + 5 * step + 72}" y="{rail_y + 46}" font-family="{MONO}" font-size="13" fill="{t["muted"]}">busiest</text>')

    # readouts on the right
    bz = st["busiest"]
    busiest_txt = (
        f'{dt.date.fromisoformat(bz["date"]).strftime("%d %b")} · {bz["contributionCount"]}'
        if bz and bz["contributionCount"] else "–"
    )
    readouts = [
        ("CONTRIBUTIONS", f"{total}"),
        ("ACTIVE DAYS", f"{st['active']}"),
        ("LONGEST STREAK", f"{st['longest']} d"),
        ("BUSIEST DAY", busiest_txt),
    ]
    rx0 = gx + grid_w + 30
    rw = width - rx0 - 40
    ro = []
    for i, (k, v) in enumerate(readouts):
        y = gy - 14 + i * 44
        ro.append(
            f'<text x="{rx0}" y="{y + 10}" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{t["muted"]}">{k}</text>'
            f'<text x="{rx0}" y="{y + 33}" font-family="{SANS}" font-size="22" font-weight="700" fill="{t["text"]}">{esc(v)}</text>'
        )

    height = rail_y + 76
    desc = (
        f"LED-matrix view of GitHub contributions for {LOGIN} from {first} to {last}: "
        f"{total} contributions, {st['active']} active days, longest streak {st['longest']} days."
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="atitle adesc">
  <title id="atitle">Development activity over the last year</title>
  <desc id="adesc">{esc(desc)}</desc>
  <defs>
    <pattern id="agrid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M20 0H0V20" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}"/>
    </pattern>
  </defs>
  <rect width="{width}" height="{height}" rx="18" fill="{t['bg']}"/>
  <rect width="{width}" height="{height}" rx="18" fill="url(#agrid)"/>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="17.5" fill="none" stroke="{t['edge']}" stroke-width="1.5"/>

  <circle cx="{gx + 5}" cy="52" r="5" fill="{t['teal']}">
    <animate attributeName="opacity" values="1;0.45;1" dur="4s" repeatCount="indefinite"/>
  </circle>
  <text x="{gx + 20}" y="57" font-family="{MONO}" font-size="17" letter-spacing="3" fill="{t['teal']}">ACTIVITY TELEMETRY</text>
  <text x="{width - 40}" y="57" text-anchor="end" font-family="{MONO}" font-size="14" fill="{t['muted']}">github contribution calendar · through {last_fmt}</text>

  {day_labels}
  {''.join(months)}
  {''.join(cells)}
  {''.join(ro)}
  {rover}
  {''.join(legend)}
</svg>
"""


def main() -> None:
    cal = fetch()
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    for theme in THEMES:
        p = out / f"activity-{theme}.svg"
        p.write_text(build(cal, theme), encoding="utf-8", newline="\n")
        print(f"wrote {p.relative_to(ROOT)} ({p.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
