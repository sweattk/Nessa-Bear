# Project Constants

Single source of truth for genre, medium, era, palette and audio. Skills read these
values at run time; nothing here is copied into another project.

Source references (in `assets/reference/`): `NESSA_BEAR_CHARACTER_REFERENCE.png`,
`NESSA_BEAR_GADGET_REFERENCE.png`, `NESSA_BEAR_TEASER_VISUAL_BOARD.png`,
`NESSA_BEAR_FULL_BODY.png`, `NESSA_BEAR_12_EXPRESSIONS.png`,
`NESSA_BEAR_REFERENCE_SHEET.html` (older draft that names her "Riah Bear / Imani Vale";
the images and this project use **Nessa Bear**). Values marked *(from teaser)* are read
off the teaser board and need producer confirmation.

## PROJECT_TITLE
Nessa Bear
- Project code (for tags): NB  → `@char_NB_Nessa_v1`
- Episode / short: "The Signal That Would Not Beep" (gadget sheet subtitle)
- Logline: TODO — one sentence. *(Teaser suggests: Nessa builds a backyard motion sensor
  with her pocket computer and block code to catch the dog who keeps fouling the lawn.)*
- Runtime / scenes: TODO

## MEDIUM_TYPE
ANIMATED_2D   ← LIRA sheet track C

## ERA_&_WORLD_LOCK
- Era: present-day suburban family home and fenced backyard *(from teaser)*
- Era rule (in every plate and every shot): `Nothing in frame newer than present day.`
- Period-correct anchors (stated positively): desktop monitor with block-style coding
  blocks, desk lamp, pencil cup, lap-siding house, wooden privacy fence, mown lawn,
  stepping stone, dome motion sensor on a cable *(from teaser)*
- Known leaks to ban by name: brand names and logos on any device (the pocket computer is
  described as a "single-board computer in an orange impact shell", never by brand),
  text on screens other than coloured code blocks or the pixel star

## STYLE_&_RENDER_ANCHOR
- Image register (LIRA, track C — pick the matching line in `tech-blocks.md`): early-2000s
  TV adventure cartoon, bold ink contours, flat colour, one cel-shadow tone per material,
  expressive held poses
- Video anchor (CINEDANCE Block 13): "hand-drawn 2D TV adventure cartoon, bold tapered ink
  contour, flat colour with one cel-shadow tone, painted backgrounds with soft dusk light"
- Medium leak rule: ANIMATED_2D → never film stock, grain, lens-brand, photoreal skin or
  3D-render words

## COLOR_RATIO_60_30_10
The 10% accent is always a real object with a light source in frame — never graded in.
| World | 60% base | 30% secondary | 10% accent (object) | Finish (patina / polish) |
|---|---|---|---|---|
| Nessa (character) | teal jacket #244E50 · charcoal cargo #3B3430 | ivory cuffs/sneakers #F1D9AA · skin #AE5F2F · coils #301D15 | orange satchel / band / gadget shell #EE791E | flat colour, ink #201A16, one cel shadow |
| Pocket computer | orange shell #EE791E | PCB green #3B6740 · dark bezel | display blue #2A4B78 with pixel star #F8DE9D (screen glow) | clear face with one diagonal glare streak |
| Backyard at dusk *(from teaser)* | lawn green · beige siding | lavender-to-peach sky · brown fence | low setting sun | painted, soft gradients |
| Bedroom desk at dusk *(from teaser)* | warm wall / wood desk | window dusk light | monitor glow + gadget screen | painted, soft gradients |

## AUDIO_POLICY
- Default line in every video prompt: `SFX only. No music.`
- ≥1 s silence after every spoken line. One speaker, one short line per clip.
- Music performance: Mode 4 only; generation audio toggled OFF in the UI.
- Subtitles / captions: never.
- Accents = conditions + 1–2 phonetic markers inside each Voice Lock (`characters.md`).

## PLATFORM_DEFAULTS (set in the UI, never in prompt text)
- Video: aspect TODO (earlier renders exist in 16:9 and 9:16) · clip length [4–15 s] ·
  refs ≤9 images / ≤3 videos / ≤3 audio
- Images: sheets 16:9 · plates TODO · props 1:1
- Higgsfield model IDs (from the Higgsfield MCP `models_list`, 2026-12-08): video
  `seedance_2_5` (Seedance 2.5, Higgsfield's default; 4–30 s, up to 30 image refs) ·
  image TODO
