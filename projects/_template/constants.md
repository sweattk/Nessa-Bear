# Project Constants

Single source of truth for genre, medium, era, palette and audio. Skills read these
values at run time; nothing here is copied into another project.

## PROJECT_TITLE
[Title]
- Project code (for tags): [CODE]  → `@char_[CODE]_Name_v1`
- Logline: [one sentence]
- Runtime / scenes: [e.g. 12 min / 18 scenes]

## MEDIUM_TYPE
[PHOTOREAL | STYLIZED_3D | ANIMATED_2D]   ← exactly one; selects LIRA sheet track A / B / C

## ERA_&_WORLD_LOCK
- Era: [place + year/period, e.g. "South-East London, autumn 2011" | "timeless storybook village"]
- Era rule (in every plate and every shot): `Nothing in frame newer than [era].`
- Period-correct anchors (stated positively): [e.g. flip phones, CRT monitors]
- Known leaks to ban by name: [e.g. smartphones, LED screens in a crowd]

## STYLE_&_RENDER_ANCHOR
- Image register (LIRA, pick from `tech-blocks.md` for this MEDIUM_TYPE): [one line]
- Video anchor (CINEDANCE Block 13): [e.g. "Kodak Vision3 500T, real grain, grounded physical cinema texture" | "feature-animation stylized 3D, soft subsurface skin, clay-like surfaces" | "hand-drawn 2D cel animation, tapered ink line, flat two-tone shading"]
- Medium leak rule: [e.g. ANIMATED_2D → never film stock, grain or lens-brand words]

## COLOR_RATIO_60_30_10
The 10% accent is always a real object with a light source in frame — never graded in.
| World | 60% base | 30% secondary | 10% accent (object) | Finish (patina / polish) |
|---|---|---|---|---|
| [world 1] | [hue] | [hue] | [hue — object] | [...] |
| [world 2] | [hue] | [hue] | [hue — object] | [...] |

## AUDIO_POLICY
- Default line in every video prompt: `SFX only. No music.`
- ≥1 s silence after every spoken line. One speaker, one short line per clip.
- Music performance: Mode 4 only; generation audio toggled OFF in the UI.
- Subtitles / captions: never.
- Accents = conditions + 1–2 phonetic markers inside each Voice Lock (`characters.md`).

## PLATFORM_DEFAULTS (set in the UI, never in prompt text)
- Video: aspect [21:9] · clip length [4–15 s] · refs ≤9 images / ≤3 videos / ≤3 audio
- Images: sheets 16:9 · plates [21:9] · props 1:1
- Higgsfield model IDs (from `higgsfield --help`): video [id] · image [id]
