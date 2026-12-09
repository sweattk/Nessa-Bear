# LIRA Reference — Tech Blocks, Palette Wrapper, Mood Refs

Image prompts only. Pick ONE register line per prompt. Soul Cinema carries grain and
film texture natively — keep the line short there. Never stack registers.

## Register lines by MEDIUM_TYPE

### PHOTOREAL — film-grain cinematic
```
Photorealistic cinematic film still, organic 35mm Kodak Vision3 250D film grain, soft
cinematic falloff, anamorphic large-format character
```
Pair with desaturated grading + one cinematographer mood ref. Never "painterly".

### PHOTOREAL — modern clean digital
```
Clean modern digital cinematic capture on a large-format sensor, crisp natural detail,
minimal fine grain, soft cinematic falloff, hyperrealistic photographic detail; natural
living skin tones, medium contrast, subtle cool tone in the shadows, true-to-life colour
```

### STYLIZED_3D
```
Feature-animation quality stylized 3D render, [hand-sculpted clay | soft vinyl | painted
resin] surface finish, physically based shading, gentle subsurface scattering on skin,
soft ambient occlusion in creases, clean silhouette readability
```
State the shader explicitly (matte / satin / gloss; roughness; subsurface yes/no).

### ANIMATED_2D
```
Hand-drawn 2D animation frame, [tapered ink line | clean vector line] at [weight],
[flat two-tone cel shading | painterly gouache background fills], limited palette,
crisp silhouette, consistent line weight across the frame
```
State line weight and fill style explicitly. "Painterly" is allowed only here.

## Palette wrapper (60:30:10)
```
Palette of 60% [P60], 30% [P30], 10% [P10] carried by [the real accent object and its
light source]; deep blacks, restrained naturalistic grading, soft low contrast
```
- Hues come from `constants.md → COLOR_RATIO_60_30_10`, never invented.
- Name real hues in words ("dried oxblood", "wet-asphalt grey"), not hex codes.
- Two worlds sharing a hue are separated by finish and age: patina (dried, tarnished,
  one aged lamp) vs polish (saturated, mirror-bright, many identical lamps).
- The brief's in-world ratio 80–85% base / 10–15% accent / ~5% counter-note may be used
  instead when `constants.md` says so; never both in one prompt.

## Light language (sheets vs plates)
- **Sheets:** soft even light with no hard shadows, no blown highlights. Banned: rim
  light, edge glow, "overhead key light", any named lamp or fixture.
- **Plates:** ONE named source + direction + temperature + one shadow direction
  ("low amber sodium streetlight from frame-left, long shadows falling right").
  Never two suns.

## Real-surface anti-render vocabulary (PHOTOREAL plates)
rust bloom, hairline cracks, peeling paint, gaffer tape, greasy fingerprints, oil stains,
water marks, scuffed skirting, chipped enamel, sun-faded labels, grime in the grout.

## Camera-anchor phrasing (locations)
- `three-quarter wide view, camera at eye height in the corner looking diagonally across the room`
- `high angle three-quarter wide view, camera high above the room looking diagonally down`
- Plain words beat jargon (no CCTV / fisheye / extreme-corner wording).
- Frame-within-frame: foreground walls as dark silhouettes around the opening.

## Cinematographer / mood refs (one per prompt, max)
Deakins (naturalistic controlled light) · Lubezki (natural light, wide) · van Hoytema ·
Blauvelt (First Cow) · Pawlikowski (austere institutional interiors) · Tarkovsky
(frame-within-frame) · Kurosawa (landscape stillness) · Kawase (atmospheric rural).
