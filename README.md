# Sofa Shade

See your sofa in any fabric colour, in your own room, before you buy.

Live:
- https://hammaadworks.github.io/sofa-shade/ (GitHub Pages, built by `.github/workflows/pages.yml` on every push to main): the live camera works here; Claude outlining of your own photos does not.
- https://claude.ai/artifact/MEjLmJ8f2v1woUUNbujDur (claude.ai artifact): Claude outlines your own photos; the live camera is blocked by the artifact sandbox.

## What it does
- Recolours the sofa in a room photo, part by part: seats, back & arms, cushions, ottomans & table.
- 60 standard fabric shades, any colour, a colour from a fabric photo, or the live camera over a shade book.
- Your own photos: Claude outlines the furniture (the artifact's `sample` capability, on the viewer's Claude account); a brush fixes the selection.
- Room lighting, hold for before, keep looks, compare two, full screen with zoom, share.
- Join waitlist: name, WhatsApp, email, who they are, a note. Sent to Lark (Sofa Shade Bot in the App Buzz Alerts group, keyword "Sofa Shade"; webhook in the `LARK_WEBHOOK_URL` repo secret, Pages build only) with what they were looking at, then offers a prefilled WhatsApp message (name, role, note) to +91 83104 28923.

## Build
```
python3 build.py        # -> index.html (embeds hall-*.jpg and zones.json)
python3 build.py test   # -> _test.html, smaller photos for a quick preview
```
`app.html` is the template; `zones.json` holds the traced shapes in 1600x1200 photo pixels. `_dev.py <n> z` draws a grid and the zones over photo n, for tracing.

Architecture notes: [docs/architecture.md](docs/architecture.md).
