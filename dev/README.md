# Developer notes

The live app is built from **`dev/app.html`**, a single self-contained page: HTML, CSS and JavaScript in one file. Never edit `index.html` or `fa/index.html` by hand; they are build outputs.

## Build and test

```
python3 dev/build.py 13                  # writes index.html, sw.js, fa/ into the repo root
python3 dev/build.py 13 --src dev/next/app.html --out dev/next/preview   # preview build elsewhere
python3 dev/check.py fa/index.html       # headless Chrome click-through (needs playwright + Chrome)
```

- The number is the offline-cache version. Raise it on every release, or phones keep the old files.
- `check.py` on the Persian build should report **0 translator misses** and **no errors**.

## Persian version

`build.py` turns the English page into `fa/index.html`:

- right-to-left layout, Persian fonts, and a link back to English;
- `dev/fa/fa_tr.js`, a translator that runs in the page and translates every visible string;
- the dictionary in `dev/fa/dict_base.json`, overridden by the `|`-separated lines in `dev/fa/dict_extra.txt`;
- rules in `fa_tr.js` for strings with numbers or names in them, such as "Day 3 of 30" or "Next: Push-up ›".

**Every new English string needs a Persian line in `dict_extra.txt`.** The app name "Gentle Strength" stays in English.

## Main structures in app.html

| Name | What it holds |
|---|---|
| `MU`, `CAT`, `EQ` | Muscle names, move categories and equipment names. |
| `def(id, name, cat, level 0–4, eq, 'primary muscles\|secondary muscles', cues[3], easier, harder, frames, extra)` | Defines one move. `extra` takes flags: `each` (per side), `side` (alternate sides), `plank` (a hold), `props`, `alt` (band alternatives) and `hidden`. |
| `fr(pose, wait, move)` | One animation keyframe. Poses are side-view joint angles. |
| `P(x,y,bend)` and `R(a,b)` | Helpers inside poses. `P` places a hand or foot target (solved with IK); `R` gives two segment angles. |
| `ST`, `HS` and similar | Base poses to copy and tweak, for example `{...ST, hip:[x,y]}`. |
| `LV` | Levels `start`, `beg`, `int`, `adv`, `gym`. `S` is the list of strength sessions; `wk(i)` gives `[work, rest]` seconds for week `i`. |
| `plan(lv, day)` | The session for a day. Start uses `STY`/`SW`; other levels use `WEEK=['S0','C','S1','C','S2','L','M']`. |
| `circuit()` | Builds the timed steps (warm-up, rounds, rests, cool-down). |
| `PACE`, `pw()`, `pr()`, `prs()` | The Relaxed/Steady/Energetic multipliers. **Every displayed time must go through these** and be shown with `fmtT()`. |
| `SEA` | Seasonal cardio: activities, tips and timed sessions. |
| `S` | Saved state in localStorage key `gs-app-v1`; `S.set` holds the settings. `fix()` adds defaults, so new settings need a default there. |
| `FONTS`, `THEMES` | Choices shown in the Look and feel sheet. |

## Rules that came from the user

- Keep the tone general. No medical-condition branding.
- Real calisthenics progressions that go from very beginner to advanced, including the handstand and the human flag.
- The figure is a grey muscle map: no face for the man; the woman has a ponytail and a bust. Worked muscles are highlighted red (primary) and orange (secondary).
- Timing always follows the pace setting, and total times are shown everywhere.
