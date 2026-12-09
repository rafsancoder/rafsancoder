# Rafsan's Robotics Lab: design notes

How the profile is put together, so it can be maintained without guesswork.

## Idea

The profile picture shows a yellow-orange industrial robot resting in a sunlit forest. The profile extends that picture: an engineer's drafting sheet on the left slowly gives way to a mossy forest floor on the right, where R-01 (a yellow field robot drawn for this profile) works and looks after a small flower. One circuit trace on the sheet ends in a leaf, where the drawing meets the forest.

Everything is drawn in SVG and stored in this repository. There are no external images, fonts, counters or badges.

## Palette

Sampled from the profile picture with Pillow (median colours of hue/saturation masks over a 230 px copy), then adjusted for contrast:

| Sampled region | Sample | Used as |
|---|---|---|
| Robot armour, mid tone | `#986111`–`#AB7B17` | armour shadow `#9A6518`; armour `#D9A329` and highlight `#EDBE4A` lifted to read as painted metal |
| Darkest forest | `#181E19` | dark background `#141B17` |
| Ferns | `#687030`–`#7E8E40` | moss `#7E8C47`, fern `#5F7536` / `#8FA052` |
| Sun haze | `#E3D08C` | sun glow and rays `#E8D08A`, light background `#F2EDDA` |
| Flower | `#E0B7B8` | flower petals `#E6B3BF` (used only on the flower) |

| Role | Dark | Light |
|---|---|---|
| Background | `#141B17` | `#F2EDDA` |
| Text | `#EEE7CC` | `#1D2519` |
| Muted text | `#AEB194` | `#4E5942` |
| Gold (subtitle, pulses) | `#D9A329` | `#8A5A12` (darker for contrast) |
| Label | `#A3B266` | `#56693A` |

The robot keeps the same paint in both themes. All colours live in `scripts/palette.py`.

## Files

| File | What it is | Made by |
|---|---|---|
| `assets/hero-{dark,light}.svg` | Hero banner with R-01 | `python scripts/build_hero.py` |
| `assets/footer-{dark,light}.svg` | Closing strip with a parked mini R-01 | `python scripts/build_hero.py` |
| `assets/activity-{dark,light}.svg` | Contribution "LED matrix" panel | `scripts/build_activity.py`, run weekly by `.github/workflows/activity.yml` |
| `assets/projects/*.jpg` | Real screenshots from my own public repositories, resized to 820 px | by hand |
| `scripts/palette.py`, `scripts/robot.py` | Shared colours and the R-01 drawing | imported by the build scripts |

The README switches between dark and light files with `<picture>` and `prefers-color-scheme`. Each `<img>` fallback points to the dark version.

## R-01 animations (SMIL only, no JavaScript)

One 16-second loop tells a small story. R-01 rests, waves hello, glances to the left, then leans its head towards the flower and touches it with its gripper, and the flower glows softly before everything settles back. Other motion runs on loops of different lengths, so the robot never repeats in lockstep:

| Part | Motion | Loop |
|---|---|---|
| Body | breathes 2.5 px up and down; the shadow follows | 4.5 s |
| Eyes | blink | 5.3 s |
| Eyes | glance left, then down at the flower | 16 s |
| Head | small tilt while waving; leans 8° towards the flower | 16 s |
| Right arm | waves, rests, reaches to the flower | 16 s |
| Left arm | sways 3° | 4.5 s |
| Antenna and side lens | sensor ping (expanding ring) | 3.2 s |
| Visor | faint scan line sweeps across | 9 s |
| Chest | amber LED breathes, middle LED turns amber while touching the flower, signal-meter bars | 3–16 s |
| Flower | sways; nods and glows when touched | 7 s / 16 s |
| Scene | ferns sway, golden dust drifts up, light rays breathe, gold pulse on the circuit trace | 6–24 s |

Motion uses spline easing and small distances, with no flashing.

## Activity panel

- **Data:** the GitHub GraphQL contribution calendar for the profile owner, the same data as the graph on the profile page.
- **Colours:** cells go from shaded moss to sunlit gold, so busier days catch more light. The busiest day gets a gold ring. A mini R-01 patrols the rail and scans the matrix with its lamp.
- **Workflow:** weekly and on demand. It has top-level `permissions: {}`, and the job gets only `contents: write`. `actions/checkout` is pinned to a full commit SHA.
- **Fallback:** if the API call fails, the script stops before writing, so the last committed SVGs stay on the profile.

## Limitations

- SMIL ignores `prefers-reduced-motion`, so the motion is kept small. Viewers that do not run SMIL show the first frame, a complete still image.
- Wide SVGs scale down on phones, so the activity panel's small labels get hard to read. The numbers are also in the image alt text.
- The DSP screenshot keeps its original matplotlib colour map. It is a real result and is not recoloured.

## Maintenance

- **Change text or colours:** edit `scripts/palette.py` or `scripts/build_hero.py`, run `python scripts/build_hero.py`, and commit the SVGs.
- **Refresh activity now:** Actions → *Update activity panel* → *Run workflow*. Locally: `GITHUB_TOKEN=$(gh auth token) python scripts/build_activity.py`.
- **Update the pinned action:** look up the new release tag of `actions/checkout`, replace the SHA, and keep the version comment.
- **Add a project:** use only real results and screenshots. Images go in `assets/projects/`, at most ~820 px wide, JPEG quality ~82, each with alt text.
- **Validate:** `python -c "import xml.dom.minidom,glob; [xml.dom.minidom.parse(f) for f in glob.glob('assets/*.svg')]"`.
