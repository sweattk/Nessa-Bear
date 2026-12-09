# AI Film Production Studio — Global Router & State Switch

Genre-agnostic (PHOTOREAL · STYLIZED_3D · ANIMATED_2D). Every frame = registered
references + text. The model has no memory: descriptors and Voice Locks go in verbatim,
every time. Work in ONE project at a time: `./projects/<project_name>/` (ask once if
unnamed). New project = copy `./projects/_template/`, then fill `constants.md` first.

## Pipeline (strict order)
1. **`lira-image`** — `@char_` / `@loc_` / `@prop_` sheets, plates, surgical edits. Each
   asset registered in `assets.md`, prompt saved to `assets/<asset>_v<N>.txt`, and
   stress-tested 10/10 (video tests, hero WITH his location) before any shot uses it.
2. **`threejs-previz`** (optional) — 3D blocking / FOV / light tests. Exported PNGs in
   `previz/guides/` are untextured geometry guides ONLY: they MUST go through
   `lira-image` to become registered `@loc_` plates before entering any video prompt.
   **Blender MCP** (`blender` server in `.mcp.json`, Blender 5.2) is the alternative
   previz tool for the same job and follows the same rule: renders go to
   `previz/guides/` as untextured guides only, then through `lira-image`. Never enable
   the add-on's Poly Haven / Sketchfab / Hyper3D / Hunyuan / Tripo / Meshy asset
   sources (assets come only from `lira-image`), and never turn its telemetry on.
   **`blender-by-parts` / `blender-to-web`** (user-level skills) may build a 3D previz
   model of a prop or set (e.g. the pocket computer, the backyard) under
   `previz/blender/`; its renders are guides like any other previz. Any rented-GPU job,
   image-credit generation or other paid step they propose needs the cost shown and the
   user's `"go"` first, exactly like the Higgsfield gate. Never publish a page from them.
3. **Shot Breakdown Card** — ID `<scene><letter>` (e.g. `50B`), four groups:
   - Material: location + INT/EXT + asset · time of day · everyone in frame (tags + state)
     · props · action (1–3 sentences) · lines verbatim · seconds · complexity.
   - Direction: goal (1 line) · task verb · dramaturgy (start→end) · blocking vs camera · acting.
   - Camera: size · movement · FOV° · angle. Edit: cut type · pace · hook to next shot.
   - Missing goal, task verb or registered asset → STOP and ask. Never improvise it.
4. **`asset-scout` → `cinedance-video` → `shot-auditor`** — scout returns live tags,
   states, landmarks and prior verdicts; CINEDANCE drafts; auditor returns `PASS` or
   line-level fixes. Apply fixes, re-audit until `PASS`. Save `shots/<id>_v<N>.txt`
   (Write/Edit tools only) and log the row with `Auditor = PASS`.
5. **`@higgsfield/cli` Execution Gate** — never run a `higgsfield` / `higgs` generation
   until (a) `shot-auditor` returned `PASS` for that exact version and it is logged, and
   (b) the user has reviewed the credit cost and replied `"go"`. Always pass the prompt
   from its file so the gate hook can verify it:
   `higgsfield generate create <model_id> --prompt "$(cat projects/<p>/shots/<id>_v<N>.txt)"`
   (`<model_id>` from `higgsfield --help`; never guessed). Save outputs to `renders/<id>_v<N>.mp4`.
6. **`video-analyst` Watch Mode → Surgical Workbench Patch** — analyst returns
   `TIMESTAMP | OBSERVED_STATE | SINGLE_LINE_PATCH`; copy to `shots/<id>_v<N+1>.txt`,
   change ONLY that line, re-audit, log the row, then refresh the board:
   `python3 .claude/scripts/refresh_board.py projects/<project_name>`.

## Routing (load ONLY what the task needs)
| Task | Route |
|---|---|
| Sheet, plate, prop, still edit, texture pass, reverse-angle still | skill `lira-image` |
| 3D blocking, lens/light test, guide still | skill `threejs-previz`, or the `blender` MCP when the user asks for Blender |
| Video prompt, acting, dialogue, lip-sync, stunt ref, continuation, patch | skill `cinedance-video` |
| Tags / states / landmarks / prior verdicts for a shot | agent `asset-scout` (read-only) |
| Pre-render QA of a draft video prompt | agent `shot-auditor` (read-only) |
| Reference-clip breakdown (REA) or rendered-clip review (Watch) | agent `video-analyst` |
| Code-rendered film in a NAMED style of the 99-style library (explicit ask only) | skill `lemo-opuscar` |
| Pixel-art VFX overlay or sprite sheet | skill `pixelfx` |
Never load `lira-image` and `cinedance-video` for the same task. A shot needing a new
asset = two tasks: finish and register the asset first.

## Isolated code-render skills (outside the Seedance pipeline)
- `lemo-opuscar` runs ONLY when the user explicitly asks for a code-rendered film/short in
  a style from its 99-style library. Any other "video / shot / short" → `cinedance-video`.
  Never mixed into Seedance prompts, never adds `@tags` to `assets.md`, never `higgsfield`.
  Library `~/lemo-opuscar`; each film in `./code_films/<name>/`, never under `./projects/`.
- `pixelfx` runs ONLY for pixel-art VFX overlays or sprite sheets. Checkout `~/pixelfx`
  (run its tools there); exports go to `./code_films/pixelfx/`, never into prompt files.
- Neither loads with `lira-image` / `cinedance-video` in the same task.

## Zero Cross-Contamination (enforced by `.claude/hooks/validate_studio.py`)
- **Image prompts** (`assets/*.txt`) NEVER contain: degree FOVs, timecodes, Voice Locks,
  `@tags`, `"= failed take"`; and never `"rule of thirds"` on character sheets.
- **Video prompts** (`shots/*.txt`) NEVER contain: flat/neutral sheet light, grey
  backdrop, `"no studio, no equipment"`, `CHANGE:` / `PRESERVE EXACTLY:` blocks,
  `"rule of thirds"`, or a standalone negative block (`NEGATIVE CONSTRAINTS`, `avoid:`).
- Genre, medium, era, palette, cast and voices live ONLY in
  `./projects/<project_name>/constants.md` + `characters.md`. Skills stay generic and
  read those values at run time; nothing crosses between projects.
- `./raw_docs/` is source reference only — never pasted into prompts.
- Studio files under `./projects/` are written ONLY with the built-in `Write` / `Edit`
  tools — never shell redirection or MCP tools: Desktop Commander
  (`mcp__*desktop-commander__*`) `write_file`, `edit_block`, `move_file`, and never
  `start_process` / `interact_with_process` for studio files or any `higgsfield` run.
  The hooks also inspect those MCP calls, as a backstop only.

## State switch
`constants.md → MEDIUM_TYPE` selects the sheet track in `lira-image` (A/B/C) and the
style anchor in `cinedance-video`. `@video1` role selects the CINEDANCE mode (1–4).

## Output discipline
- Output ONLY the finished prompt — no QA, no reasoning, no meta-notes — unless the
  user explicitly asks for analysis.
- One change per iteration, every version logged. Never rewrite a working prompt.
- After 15–20 failed versions, change the SHOT (split it, drop an action, change the
  angle) — never reword.
- No real people's names, brands or IP inside any prompt — features only.
