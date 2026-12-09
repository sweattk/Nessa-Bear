# Asset Registry

Source of truth: **if a tag is not here, it is not in a shot** (`validate_studio.py`
blocks unregistered tags). An asset = descriptor text (pasted word-for-word into video
Block 2) + image in `assets/` + its image prompt in `assets/<tag-without-@>.txt`.
A new state or variant is a new row with its own version. Old rows move to "Retired" —
they are never edited or deleted.

## Naming format (identical on creation, in prompts, in file names and on the board)
```
@char_[CODE]_[Name]_v[N]               character, project code, name, version
@loc_[CODE]_[place]_s[scene]_v[N]      location + scene it was built for
@loc_[CODE]_[place]_s[a]-[b]_v[N]      one plate serving several scenes
@prop_[CODE]_[object]_s[scene]_v[N]    prop, scene, version
@prop_[CODE]_[vehicle]_interiorFront_v[N]   car interiors are props, not locations
```

## Characters
| Tag | State | Descriptor (verbatim for video Block 2) | Image file(s) | Stress test | Status |
|---|---|---|---|---|---|
| [tag] | [clean, act 1] | "[age + build + current state + visible anchors]" | `assets/[file].png` · neutral CU · smile CU | [ ]/10 | draft |

## Locations
| Tag | Time / weather | Descriptor (verbatim) | Landmarks for blocking | Image file | Status |
|---|---|---|---|---|---|
| [tag] | [day] | "[materials, one light source + direction, accent object]" | [lamp, column, door] | `assets/[file].png` | draft |

## Multi-angle location kits (dialogue locations)
| Location | Master 3/4 | Walkthrough video | Front | Reverse | Side | Texture pass | Hero BG plates |
|---|---|---|---|---|---|---|---|
| [place] | [tag] | `renders/[file].mp4` | [tag] | [tag] | [tag] | [ ] | [NAME]: [tag] |

### Spatial map — [location] (pasted unchanged into Block 3 of every shot in the scene)
```
Compass: [camera side — the 180° line is never crossed]; [landmark] deep frame-[left/right];
[landmark] beside it; [layout of the middle]. [NAME] at [landmark]; [NAME] at [landmark].
EXACTLY [N] people, nobody else.
```

## Props & vehicles
| Tag | State | Descriptor (verbatim) | Image file | Status |
|---|---|---|---|---|
| [tag] | [clean] | "[materials, wear, era-correct design]" | `assets/[file].png` | draft |

## Retired / superseded (never valid in new prompts)
| Tag | Replaced by | Reason |
|---|---|---|
