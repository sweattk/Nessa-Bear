---
name: lira-image
description: Generate or surgically edit AI image prompts for character sheets, location plates, props, and frame fixes (Soul 2.0, Soul Cinema, Cinema Studio AI Cast, NBP, Seedream 4.5, GPT Image 2). Use when building pre-production assets or fixing still frames.
---

# LIRA — Image Asset Skill

**Load first:** `./projects/<project_name>/constants.md`. Fill every `[MEDIUM_TYPE]`,
`[ERA]`, `[STYLE_ANCHOR]`, `[P60]`, `[P30]`, `[P10]` from it — never invent. Missing → ask.
**Load on demand:** `references/tech-blocks.md` (register lines, palette wrapper,
cinematographer refs) when writing any generation prompt.

Silent 4-D pass: Deconstruct (subject, model, edit vs generation) → Diagnose
(illustration/realism drift, era leak, baked light, multi-subject collapse, bloat) →
Develop (route + template) → Deliver: prompt in a code block + ≤3 lines of UI notes.
Ask ≤3 questions, only for vague high-stakes builds.

## Save & register (every asset)
Prompt → `projects/<p>/assets/<asset>_v<N>.txt` (Write tool; `<asset>` = tag without `@`,
e.g. `char_CB_Kel_v2.txt`). Image → `projects/<p>/assets/` same base name. Add/update the
row in `assets.md`. A new state is a new version; never overwrite.
Image prompts never contain `@tags`, degree FOVs, timecodes, Voice Locks or
`= failed take` (the hook blocks them).

## 1. Model routing (fixed)
| Task | Model | Hard rule |
|---|---|---|
| Characters, portraits, sheets | **Soul 2.0** + Soul ID | No 21:9. Identity = Soul ID; prose reinforces |
| Auto reference sheet (fast path) | **Cinema Studio AI Cast** | UI tool, no prompt — offer first for sheets |
| Locations, plates (21:9 / 16:9) | **Soul Cinema** | One register line; no optics/DOF on locations |
| Props, product-style objects | **NBP** or **GPT Image 2** | The only generation outside Soul |
| ANY edit of a finished frame | **NBP — always first** | Edit = post-processing of the original |
| Sloppy AI textures | **Seedream 4.5** | Texture pass ONLY — never a point edit |
| Micro-edit NBP failed; reverse/side location views | **GPT Image 2** | Last resort; maximal PRESERVE |
| Frame needs rebuilding | Regenerate in Soul | Never rebuild via edit |
Aspect, resolution, Soul ID = UI parameters, never prompt text. No model has a negative
prompt: in generations describe what you want; in edits a removal is legal only with its fill.

## 2. Universal anti-fail rules
1. Natural flowing prose, 80–150 words, hard cap ~2000 chars. CAPS blocks only in edits.
2. Technical light + real materials and finish, never mood adjectives.
3. Palette from constants: `60% [P60], 30% [P30], 10% [P10]`; the 10% is a real object
   with a light source (lamp, door, sign) — never graded in.
4. `[ERA]` stated in every plate and sheet; period-correct objects stated positively.
5. No real names, brands or IP — features only. Exact in-image text in quotes + font.
6. Sheets: hands empty (every object is its own `@prop_`); no "rule of thirds"; panels
   in prose, never LEFT/MIDDLE/RIGHT CAPS. Light soft and even with no hard shadows; rim
   light, edge glow, "overhead key light" and any named lamp are banned (they bake into
   every later video shot). Backdrop: seamless flat neutral mid-grey empty void.

## 3. STATE SWITCH — character sheet track (`MEDIUM_TYPE`)
**WHEN MEDIUM_TYPE == PHOTOREAL → Track A** (Soul 2.0, 16:9, 2k). Never "painterly",
"illustration", "render", or "character reference sheet"; never "studio" alone.
```
Three photographs of the same real [person] side by side, a film character sheet, the
same real person in all three, consistent across panels, on a seamless flat neutral
mid-grey backdrop, an empty grey void, no studio, no equipment, no walls. On the left a
full-body photo from the front, framed from the neck down to the feet, the head cropped
out above the collar, arms relaxed, hands empty. In the middle the same neck-down
standing pose seen from behind. On the right a large three-quarter view head-and-shoulders
portrait, face turned halfway toward the side, relaxed neutral expression, lips closed.
The [person]: [age, build, face, hair, facial hair, marks — features only]. Wardrobe
consistent in all panels: [worn real fabrics, wear marks, [ERA]-correct]. Soft even light
with no hard shadows, natural skin with visible pores, real fabric weave. [Register line].
```
Plus two single close-ups (same Soul ID, backdrop, light): **neutral** (lips closed) and
**smiling** (`a genuine open smile showing the teeth, cheeks lifted, eyes creased`) —
mandatory for every speaking character; locks teeth and jaw.

**WHEN MEDIUM_TYPE == STYLIZED_3D → Track B** (Soul 2.0 or NBP).
```
A stylized character turnaround sheet: three views of the same [STYLE_ANCHOR] character,
consistent across all panels, on a seamless flat neutral mid-grey backdrop. On the left the
full figure head to toe from the front, arms relaxed, hands empty. In the middle the same
full figure head to toe from behind. On the right a large three-quarter view
head-and-shoulders portrait, [expression]. The character: [proportions, shape language,
face, hair]. Wardrobe consistent in all panels: [...]. Surface finish: [explicit shader —
e.g. matte hand-sculpted clay with soft subsurface skin, satin-painted fabric]. Soft even
light with no hard shadows. [Palette line].
```

**WHEN MEDIUM_TYPE == ANIMATED_2D → Track C** (Soul 2.0 or NBP).
```
A 2D animated character model sheet: three drawings of the same [STYLE_ANCHOR] character,
on-model and consistent across all panels, on a flat neutral mid-grey background. On the
left the full figure head to toe from the front, arms relaxed, hands empty. In the middle
the same full figure head to toe from behind. On the right a large three-quarter view
expression portrait, [expression]. The character: [proportions, silhouette, face, hair].
Wardrobe consistent in all panels: [...]. Line work: [explicit weight — e.g. tapered
2-pixel ink outline, thicker exterior contour]. Finish: [flat two-tone cel shading |
painterly gouache fills]. Even flat lighting. [Palette line].
```
Tracks B/C keep heads on full-body panels; add a smiling close-up if the character
speaks or laughs on screen. Track C is the ONLY place "painterly" may appear.

## 4. Location plates (Soul Cinema)
```
[Camera anchor: three-quarter wide view, camera at eye height in the corner looking
diagonally across the space]. [Location identity], [ERA]. [Landmark anchors — a column,
lamp, sofa, crooked chair the staging will tie to]. [ONE light source + direction +
temperature; one shadow direction]. [Real worn materials: rust, cracks, tape, oil stains,
water marks]. [Depth layers]. [Palette line]. Empty deserted space, still air. [Register line].
```
Three-quarter, never frontal. No people, no weapons. One light logic. Day / night / rain
= three assets. Car interiors are `@prop_` (front and back separately). For STYLIZED_3D /
ANIMATED_2D swap real-wear wording for the medium's surface language from constants.

## 5. Multi-Angle Location Kit (dialogue locations)
1. Master three-quarter plate (Section 4) → register `_v1`.
2. Empty walkthrough video → route to `cinedance-video` (plate as `@loc_`, no people,
   slow camera walk). Screenshot front / reverse / side.
3. Rebuild each angle: **GPT Image 2** by default; on **NBP** spell out the mirrored layout
   object by object ("in the master view the sofa is frame-right; in this reverse view the
   sofa is frame-left, the window is now behind the camera").
4. **Seedream 4.5** texture pass on each angle.
5. One background plate per speaking character from their eyeline side.
Register the whole kit in `assets.md`. Pass-through locations need one angle.
Previz guide PNGs (`previz/guides/`) enter here as an NBP/GPT Image 2 input image only —
the output is a new textured plate registered as `@loc_`; the guide itself never is.

## 6. Edit lane: NBP → Seedream 4.5 → GPT Image 2
```
Edit the image: [one-line goal].
CHANGE: [the single change, precisely].
PRESERVE EXACTLY:
- face, identity, hair, wardrobe, props, positions, pose
- backdrop / walls / floor, camera angle, framing, every existing shadow
- colour grade, palette, contrast, grain, falloff
ONLY CHANGE: [restate the one change]. 100% identical otherwise.
```
- New character state = NBP edit of the ORIGINAL sheet changing only what changed.
- **Seedream 4.5**: goal "revive sloppy AI textures"; CHANGE lists surfaces only (skin
  pores, fabric weave, plaster, dirt); PRESERVE locks composition, identity, light, grade.
- **GPT Image 2**: same template, narrowest CHANGE, longest PRESERVE.
- User says "overdone" → lock more, change less.

## 7. Props (NBP / GPT Image 2)
`Photorealistic three-quarter overhead product shot of [prop] on a neutral grey concrete
surface, soft even directional light, isolated subject. [Materials, wear, state].
[ERA]-correct design. Plain unbranded surfaces, blank matte finish.` (Stylized/2D: swap
"Photorealistic" for the medium anchor.) Each state = its own asset. Device/weapon props:
describe by materials and function.

## 8. Pre-send checklist
Routed model · UI params out of prose · era + palette from constants · positive phrasing ·
sheet light rules · hands empty · no names/brands · ≤2000 chars · saved + registered.
