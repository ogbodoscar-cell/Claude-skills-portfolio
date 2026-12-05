# Storyboard reference

All times are seconds from the start of the video. Paths are relative to the storyboard file.

## Top level

| Key | Meaning |
|---|---|
| `voiceover` | MP3 or WAV. Sets the length (plus 1s). |
| `duration` | Seconds. Required only without a voiceover. |
| `music`, `music_volume` | Optional track supplied by the user; ducked under the voice. Default volume 0.15. |
| `sfx` | Soft transition and pop sounds. Default `true`. |
| `captions` | Optional `[{"start":0,"end":3.2,"text":"..."}]`. Output of `estimate_timing.py`. |
| `brand` | Optional object (or path to a JSON file) overriding `name`, `tagline`, `contact`, `logo`, `accent`, `background`, `card`, `ink`, `muted`. |
| `scenes` | List, in order. Each has `type` and `start`. A scene ends where the next starts. The first starts at 0. |

Most scenes take `heading`, plus `kicker` (small label above) or `step` (shows "STEP n").
Any `at` may be left out; items then appear evenly across the scene.

## Scene types

- **title**: `title`, `subtitle`, `kicker`, `client`, `icons` (small chain of icons as an illustration).
- **points**: `items` `[{"text","at","icon"}]` (up to 5), optional `image` (a screenshot or the user's illustration) and `redact`.
- **workflow**: `nodes` `[{"id","label","detail","icon","at"}]` (up to 8). Links run in order. For branches, set `col` and `row` on every node and give `edges` `[{"from","to","label"}]`. Columns run left to right; in vertical video the grid is turned so columns run top to bottom. Avoid links that skip over another card.
- **screenshot**: `image`, `caption`, `focus` `[{"box":[x,y,w,h],"at","label","caption","zoom"}]`, `redact` `[[x,y,w,h]]`. Boxes are fractions of the image (0 to 1). The view zooms to each box and highlights it; `"zoom": false` highlights without zooming.
- **slides**: `images` `[{"path","caption","at","redact"}]`. Images slide across one after another.
- **compare**: `before` and `after`, each `{"title","items":[...]}`; `after_at`.
- **stats**: `items` `[{"value","label","at"}]` (1 to 4), `source`. Whole numbers count up.
- **outro**: `title`, `cta`, `contact`.

## Icons

trigger, email, form, ai, database, sheet, chat, person, clock, check, bell, document, calendar, code, filter, web, phone, chart, search, gear

## Example

```json
{
  "voiceover": "voice.mp3",
  "scenes": [
    {"type": "title", "start": 0, "title": "Lead intake on autopilot", "subtitle": "From web form to booked call", "icons": ["form","ai","calendar"]},
    {"type": "workflow", "start": 6, "heading": "How it works", "nodes": [
      {"id": "form", "label": "Web form", "detail": "A visitor sends an enquiry", "icon": "form", "at": 6.8},
      {"id": "ai", "label": "AI triage", "detail": "Reads and scores it", "icon": "ai", "at": 9.5},
      {"id": "crm", "label": "Tracker", "detail": "Saved as a new row", "icon": "sheet", "at": 12}
    ]},
    {"type": "screenshot", "start": 16, "step": 1, "heading": "The enquiry arrives", "image": "form.png",
     "focus": [{"box": [0.1,0.2,0.4,0.15], "at": 18, "label": "New enquiry"}], "redact": [[0.6,0.1,0.3,0.05]]},
    {"type": "outro", "start": 24, "title": "Want this for your business?", "cta": "Book a walkthrough"}
  ]
}
```

## Limits

- Images are still pictures. Screen recordings and GIF motion are not played.
- No generated voice, no stock footage, no AI-generated artwork. Illustrations are the built-in icons, diagrams, and images the user supplies.
- Right-to-left scripts and characters missing from the Inter font may not display.
