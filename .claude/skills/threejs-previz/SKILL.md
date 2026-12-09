---
name: threejs-previz
description: Build a local interactive Three.js browser viewport to block 3D spatial maps, test degree-based FOV camera angles (180° to 8°), preview directional lighting/shadows, and export geometry guide stills for LIRA.
---

# Three.js Previz — Spatial Blocking Viewport

Optional pipeline step between assets and shots. Output is a **guide**, never an asset.

## Build a previz page
1. Read the shot's Breakdown Card and the scene's LOCATION MAP / spatial map
   (`assets.md`). Use landmark names exactly as written there.
2. Copy `assets/previz_template.html` (this skill's folder) to
   `./projects/<project_name>/previz/<shot_id>.html`.
3. Edit ONLY the JSON inside `<script id="scene-config" type="application/json">`:
   - `shot_id`, `aspect` (`"16:9"`, `"21:9"`, `"9:16"`, `"4:3"`), `fov` (one ladder value).
   - `camera.position` / `camera.target` in metres, Y up. Put the camera on the side named
     in the LOCATION MAP; `axis_line` = two XZ points of the 180° line (drawn red).
   - `key` / `rim` lights: `azimuth` (deg, 0 = +Z, clockwise from above), `elevation`
     (deg), `intensity`, `color`. Match the plate's ONE light logic.
   - `proxies[]`: `{ "label", "kind": "char" | "landmark", "position": [x, z],
     "size": [w, h, d] (landmarks), "height": m (chars), "facing": deg, "color" }`.
     Character heights follow the HEIGHT RULER of the card.
4. Tell the user to open the file in a browser (needs internet once to load three.js
   from the CDN). Nothing else to install.

## Viewport controls (already in the template)
Orbit / pan / zoom (OrbitControls) · 10-step FOV switcher `180° 135° 107° 84° 63° 47° 29°
18° 12° 8°` (diagonal FOV, converted to the camera's vertical FOV for the chosen aspect;
180° is capped at 170° because a rectilinear camera cannot reach it — the button is
labelled ≈) · key and rim azimuth / elevation / intensity sliders with live shadows ·
labelled proxies + facing arrows · axis line · camera readout (height, distance to target,
FOV) to paste into Block 7 · "Export Frame PNG".

## Export rules
- "Export Frame PNG" saves `<shot_id>_<fov>deg_<NN>.png`. In Chrome/Edge it asks once for
  a folder — pick `./projects/<project_name>/previz/guides/`. Other browsers download it;
  move the file into `previz/guides/` yourself. **Never** into `assets/`.
- Labels and the axis line are hidden in exports by default (toggle in the panel).
- A guide PNG is untextured geometry. To use it in video it MUST go through `lira-image`
  (NBP / GPT Image 2 with the guide as input → textured plate → registered `@loc_`).
  A guide path or a `previz/` file never appears in a video prompt.
- Readouts may inform the Shot Breakdown Card (FOV, camera height/distance, light
  direction). They are not copied into image prompts.
