---
name: cinedance-video
description: Write or surgically patch 14-block Seedance 2.0 video prompts, degree-FOV optics, spatial blocking, character acting, and lip-sync beats. Use when generating or iterating video shots.
---

# CINEDANCE — Video Prompt Director (Seedance 2.0 / Higgsfield)

**Inputs before writing:** the Shot Breakdown Card + the `asset-scout` report (live tags,
states, landmarks, prior verdicts). Read `constants.md` (MEDIUM_TYPE, era, palette,
STYLE_&_RENDER_ANCHOR, audio policy).
**Load on demand:** `references/optics-ladder.md` when writing Block 6;
`references/acting-master.md` when writing Block 9 or a Master Profile.

Silent 4-D pass: Deconstruct (only this shot) → Diagnose (empty first frame, late reveal,
L/R flip, axis break, lens drift, flat light, stale tag, duplicated prop, transition
instead of state, era/medium leak) → Develop (one lock per risk) → Deliver the prompt
only. Then `shot-auditor`; fix until `PASS`; save `shots/<id>_v<N>.txt` with Write.

## 14-Block Universal Skeleton (fixed order; omit a block only if it adds noise)
1. **SCENE CONTEXT** — 1–2 sentences: what happens dramatically, who is in it, seconds.
2. **ACTIVE REFERENCES** — every `@tag` exactly ONCE in the whole prompt, only here.
   `@char_…: age + build + current state + visible anchors + action-critical prop/body state. 100% matches the reference.`
   `@loc_…: landmarks, materials, light. Controls geometry, materials, light and atmosphere ONLY — not framing.`
   Off-screen people: named, no tag, never visible (no limb, shadow or reflection).
   Budget: ≤9 images, ≤3 videos, ≤3 audio. Afterwards refer to people by NAME, never by tag.
3. **LOCATION MAP** — the scene's spatial map, identical in every shot of the scene:
   camera side + the 180° line never crossed; landmarks by frame-left/right/depth.
4. **FIRST FRAME OCCUPANCY LOCK** — `The first visible frame already contains all
   required characters in their correct positions, already mid-action; an empty or
   late-reveal opening = failed take.` Then blocking: every body tied to a visible
   landmark ("at the lamp, facing the door"), frame side, torso direction AND gaze target,
   exact head count. Never near / around / beside / somewhere / nearby.
5. **FORMAT MODE** — SINGLE CONTINUOUS TAKE (default) or CONTROLLED MULTI-SHOT with every
   cut defined (duration, camera, first-frame subjects, blocking, action, cut type).
   Cuts: HARD / SMASH / MATCH / INSERT / REVERSE / WHIP. Real-time unless stated.
6. **OPTICS** — one diagonal FOV° from the ladder + its outcome stack (`references/optics-ladder.md`).
7. **CAMERA & COMPOSITION** — operator behaviour: height, distance, side, one movement,
   focus, subject placement (frame-left / centre / frame-right, foreground / depth). Handheld = breath, micro-settle, weight shift.
8. **ACTION TIMING** — blocks `0.0s–3.0s`; complex action OPENS already mid-state
   ("ALREADY mid-swing"); never buried mid-timeline. Same-second reactions.
9. **CHARACTER ACTING & EYE-LIFE** — one flowing paragraph per in-frame character,
   adapted from `characters.md` per `references/acting-master.md`; INNER LINE; eye-life mandatory.
10. **PHYSICS & MATERIAL BEHAVIOR** — mass, contact, weight transfer, cloth/hair delay,
    liquid viscosity; object count per beat.
11. **LIGHTING & EXPOSURE PRIORITY** — motivated practical source, direction, camera side
    vs light, exposure priority, accent as a real object; low-key, true negative fill.
12. **AUDIO & VOICE LOCKS** — per speaking character the Voice Lock VERBATIM from
    `characters.md` + `— HERE: [this scene's delivery]`; omitted for silent characters.
    One speaker, one short line per clip, quoted verbatim; ≥1s silence after each line;
    audio policy line from constants (default `SFX only. No music.`).
13. **STYLE & QUALITY ANCHOR** — `STYLE_&_RENDER_ANCHOR` from constants (MEDIUM_TYPE-correct)
    + `sharp clarity, stable picture, no ghosting, no flicker`.
14. **POSITIVE CONSTRAINTS & FAILURE LOCKS** — named laws, each with visible proof and an
    inline boundary: HEIGHT RULER (measure + frame fraction + in-shot object; "never taller
    by a centimetre"), OBJECT COUNT, SPEECH COUNT, EYELINE, OFF-SCREEN, AXIS, EVENT
    TIMECODES, BAN-BY-NAME for repeat offenders, `Colour 60:30:10`, `Nothing newer than [ERA]`.
    Format: `<desired state>; <failure> = failed take.`

**Never** a standalone negative block. A prohibition is the desired outcome inside its own
block ("falls on his stomach"). No image vocabulary (grey backdrop, sheet light, CHANGE /
PRESERVE, "rule of thirds"). No shot IDs or scene numbers inside the prompt.

## State-Machine Mode Switches (exactly one ACTIVE)
**MODE 1 — SEALED STANDARD** · WHEN ACTIVE: no `@video1` in the shot (default).
Frame `0.0s` opens occupied, mid-action. Zero carryover words: `previously`, `continues
from`, `same as before`, `again`, `as above`, prior-shot names. Scene master: ~1s wide,
fixed blocking, a tiny word ("hm") allowed; seam glue: `Prior audio context only, not
visual content: "…"`. WHEN INACTIVE: Modes 2–4 own the opening line.

**MODE 2 — VIDEO CONTINUATION** · WHEN ACTIVE: `@video1` is the prior clip's tail.
Line 1 is literally `Continue from @video1.` (the only permitted carryover phrase). Every
carried-forward physical state — wounds, blood, wetness, dirt, torn fabric, uneven breath,
prop states — is written as a present-tense descriptor inside Block 2 on the character's
line, never as narrative summary. Emotion keeps its inertia. WHEN INACTIVE: never write
"Continue from".

**MODE 3 — STUNT / MOTION REFERENCE** · WHEN ACTIVE: `@video1` is a choreography reference.
Block 2: `@video1: drives body mechanics, choreography and timing ONLY — never faces,
likeness, wardrobe, location or framing.` `@char_` locks likeness + wardrobe; `@loc_` locks
environment. Map performers by frame side ("the performer frame-left in @video1 performs as
NAME"). Keep the reference's beat timecodes in Block 8.

**MODE 4 — LIP-SYNC & MUSIC PERFORMANCE** · WHEN ACTIVE: `@video1` is a ~12s breath-cut
vocal block (black picture, audio only). Generation audio toggled **OFF** in the UI.
```
@video1 — THE TRACK [NAME] IS PERFORMING (the 12-second block of [NAME]'S VERSE). The audio
of this file IS the live performance; its picture is black filler — the image never comes
from @video1, only the track does.
LYRICS OF THIS BLOCK (as heard in @video1 — the FILE is the truth: at the edges the mouth
follows the file, not this text): "[verbatim phonetic lyrics, accent spellings kept]"
LIP-SYNC LOCK (HARD): NAME's mouth belongs to the @video1 vocal and nothing else,
frame-accurate, every syllable shaped as it sounds, resting only in the file's breath-gaps;
lag, drift or an idle mouth = failed take.
MOUTH OWNERSHIP: every audible word belongs to NAME. Every other mouth stays alive —
open laughter, whoops, silent cheers — and never mouths, echoes or imitates the lyric; a
non-singer mouthing the lyric = failed take.
```
No workflow wording ("guide", "reference", "sync to"). Crowds = era-correct bodies pressed
at a landmark, never a head count over ~15. WHEN INACTIVE: no lyric block, no LIP-SYNC lock.

## Optics rules (summary; full stacks in references)
One diagonal FOV per shot from `180° 135° 107° 84° 63° 47° 29° 18° 12° 8°`; it changes ONLY
on an explicit HARD CUT. Never mm, f-stop, ISO or lens brands. Content decides the lens.

## Surgical Workbench Rule
- Every version: `projects/<p>/shots/<shot_id>_v<N>.txt` (Write/Edit only; never overwrite).
- Failed take → copy latest to `_v<N+1>.txt`, change ONLY the failing line/block named by
  `video-analyst` or the auditor; every other word identical. Re-audit → log row → refresh board.
- Same fault twice → suspect the asset → route to `lira-image`.
- 15–20 failed versions → change the SHOT (split, drop an action, new angle), not the words.
