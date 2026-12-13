# Sofa Shade

See your sofa in any fabric colour, in your own room, before you buy.

Live: https://claude.ai/artifact/MEjLmJ8f2v1woUUNbujDur (a claude.ai artifact)

## What it does
- Recolours the sofa in a room photo, part by part: seats, back & arms, cushions, ottomans & table.
- 60 standard fabric shades, any colour, a colour from a fabric photo, or the live camera over a shade book.
- Your own photos: Claude outlines the furniture (the artifact's `sample` capability, on the viewer's Claude account); a brush fixes the selection.
- Room lighting, hold for before, keep looks, compare two, full screen with zoom, share.

## Build
```
python3 build.py        # -> index.html (embeds hall-*.jpg and zones.json)
python3 build.py test   # -> _test.html, smaller photos for a quick preview
```
`app.html` is the template; `zones.json` holds the traced shapes in 1600x1200 photo pixels. `_dev.py <n> z` draws a grid and the zones over photo n, for tracing.

Architecture notes: [docs/architecture.md](docs/architecture.md).
