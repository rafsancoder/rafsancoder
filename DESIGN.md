# Rafsan's Robotics Lab: design notes

How the profile is put together, so it can be maintained without guesswork.

## Idea

The profile reads like a page from a lab notebook: a blueprint grid, thin circuit traces, and one small robot (R-01) that is clearly alive but never distracting. Everything is drawn in SVG and stored in this repository. There are no external images, fonts, counters or badges.

## Palette

| Role | Dark | Light |
|---|---|---|
| Background | `#101820` navy | `#F3F7F9` |
| Panel | `#192630` | `#FFFFFF` |
| Line / metal | `#B9C9D4` silver | `#7F95A3` |
| Accent 1 | `#67D5CF` teal | `#1C8C86` (darker for contrast) |
| Accent 2 | `#FFC776` amber | `#B9770E` (darker for contrast) |
| Text | `#EDF4F6` | `#101820` |
| Muted text | `#9BAEB9` | `#46596A` |

The robot's visor and chest screens stay dark in both themes, so its LED eyes look the same everywhere.

Fonts are system stacks (`Segoe UI`/Helvetica/Arial and `ui-monospace`/Consolas). SVGs shown through `<img>` cannot load web fonts.

## Files

| File | What it is | How it is made |
|---|---|---|
| `assets/hero-dark.svg`, `assets/hero-light.svg` | Hero banner with the R-01 mascot | `python scripts/build_hero.py` |
| `assets/activity-dark.svg`, `assets/activity-light.svg` | Contribution "LED matrix" panel | `scripts/build_activity.py`, run weekly by `.github/workflows/activity.yml` |
| `assets/projects/*.jpg` | Real screenshots taken from my own public repositories, resized to 820 px | by hand (see below) |

The README switches between the dark and light files with `<picture>` and `prefers-color-scheme`.

## R-01 animations (SMIL only, no JavaScript)

| Part | Motion | Loop |
|---|---|---|
| Body | bobs 4 px up and down; the ground shadow shrinks and grows to match | 4 s |
| Eyes | blink (height squeeze) | 5.2 s |
| Eyes | glance right, back, left, back | 12 s |
| Head | tilts 4° and returns | 13 s |
| Right arm | rests, then waves twice and lowers | 10 s |
| Left arm | sways 4° | 4 s |
| Antenna | soft glow and expanding ring | 3 s |
| Chest screen | scrolling ECG-style waveform | 2.6 s |
| Status LEDs | power breathes, link fades teal ↔ amber, activity pulses | 5 / 9 / 3.5 s |
| Circuit traces | short signal pulses travel along two traces | 6 s, 4.5 s |
| SENSE / THINK / MOVE | chips light up one after another | 3.6 s |

All motion uses spline easing, small distances and no full-area flashes. The loops have different lengths, so the robot does not repeat the same pose in lockstep.

Limitation: SMIL ignores `prefers-reduced-motion`, so these animations cannot be switched off for visitors who ask for reduced motion. The motion is kept small for that reason.

## Activity panel

- Data: the GitHub GraphQL contribution calendar for the profile owner (the same data as the graph on the profile page).
- Shows: last ~12 months as an LED matrix using GitHub's own quartile levels, plus total contributions, active days, longest streak and busiest day. Hovering a cell (where the viewer supports it) shows the date and count.
- Workflow: weekly on Mondays and on demand (`workflow_dispatch`). Top-level `permissions: {}`; the job only gets `contents: write` to commit the two SVGs. The one action used, `actions/checkout`, is pinned to a full commit SHA.
- Fallback: if the API call fails, the script exits with an error before writing anything, so the last committed SVGs stay on the profile.

## Maintenance

- **Change the banner text or colours:** edit `scripts/build_hero.py`, run it, and commit the two SVGs.
- **Refresh activity now:** Actions → *Update activity panel* → *Run workflow*. Locally: `GITHUB_TOKEN=$(gh auth token) python scripts/build_activity.py`.
- **Update the pinned action:** look up the new release tag of `actions/checkout`, replace the SHA, and keep the version comment.
- **Add a project:** use only real results and real screenshots. Put images in `assets/projects/`, at most ~820 px wide, JPEG quality ~82, and give each one alt text.
- **Validate:** every SVG must parse as XML (`python -c "import xml.dom.minidom,sys; [xml.dom.minidom.parse(f) for f in sys.argv[1:]]" assets/*.svg`).
