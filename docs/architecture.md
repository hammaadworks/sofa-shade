# Architecture

One HTML file, no dependencies. `build.py` inlines the photos (base64) and zones into `app.html`.

## Recolouring (CIELAB)
- Each room has zones: `outline`, `seats`, `cushion`, `extra` (polygons `{p}` or ellipses `{e:[cx,cy,rx,ry]}`), drawn as feathered masks.
- Part weights: extra = E; cushion = C(1-E); seat = Se(1-C)(1-E); frame = max(0, O-Se)(1-C)(1-E).
- A pixel is fabric when its a/b is near the part's source colour (slider `tol`, soft edge 0.6·tol); Claude-outlined rooms use 0.6·tol because their outlines are looser.
- New colour: L = target L + lift + (pixel L - source L); a,b = target + (pixel - source)·0.5, so folds and shadows survive.
- Source colour: traced photos use a patch at `FABRIC_AT`; Claude rooms use the median colour of each part.

## Own rooms
Photo downscaled to 1280px, sent to Claude (`sample.json`, images, tier complex) with a prompt asking for 0-1000 polygons per group. Rooms (photo + zones) and brush strokes persist in localStorage (`sofa-rooms`, `sofa-edits`); saved colours in `sofa-mine`.

## Lighting
Post-process on a buffer canvas: brightness filter, multiply tint (warm/cool), screen gradient from the top left (sunlight).

## Limits found
- claude.ai artifacts block the camera (getUserMedia) and probably Web Share; share falls back to press-and-hold in the full-screen viewer.
- Claude cannot generate images, so putting a sofa into an empty room would need an image model.
