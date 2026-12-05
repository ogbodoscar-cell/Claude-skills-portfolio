---
name: automation-walkthrough
description: This skill should be used when the user asks to "make a walkthrough video", "make an automation walkthrough", "present my automation", "turn this workflow into a video", "demo video for a client", "explain this AI workflow on video", "show how this app or business application works", or wants a narrated video built from a voiceover, screenshots, workflow diagrams and on-screen text.
---

# Automation Walkthrough

Turn a voiceover, screenshots and a description of an AI automation or business application into a clear, clean walkthrough video (MP4) in landscape (16:9), vertical (9:16) or both.

For history or evidence-board documentaries, use the `kaz-documentary` skill instead.

Scripts are in `${CLAUDE_PLUGIN_ROOT}/skills/automation-walkthrough/scripts/`:

| Script | Role |
|---|---|
| `walkthrough_engine.py` | Renders a storyboard JSON: `check`, `stills` (contact sheet), `render` (voiceover, optional music and soft sounds included). |
| `estimate_timing.py` | Estimates when each script line is spoken, from the pauses in the voiceover. |

The engine is data-driven. Write a storyboard for each video; do not edit the engine for ordinary content changes. Read `references/storyboard.md` before writing one.

## Workflow

1. **Intake.** Collect the voiceover, the script, screenshots or images, and a short description: the business problem, what triggers the automation, the steps, the tools used and the result. Ask which format is wanted if not said (landscape, vertical or both). Ask for the client name, logo and colours only if the video is for a particular client. With no voiceover yet, offer a draft script for the user to record. The plugin has no voice generator.
2. **Privacy pass, before anything else.** Look at every screenshot. Flag names, emails, phone numbers, account details, API keys, tokens, webhook URLs and client data. Cover them with `redact` boxes (solid fill) and tell the user what was covered. Ask before showing a client's name or data.
3. **Timing.** If word-level transcription (faster-whisper) works, use it. Otherwise put the script one sentence per line and run `estimate_timing.py script.txt voice.mp3`. Say that timing is estimated.
4. **Story.** Default order: title, the problem (`points` or `compare`), the workflow overview (`workflow`), each step on screen (`screenshot` or `slides`), the result (`compare` or `stats`), outro. Drop scenes that have no real material. Share the outline briefly with any missing images.
5. **Storyboard.** Write `storyboard.json` in a project folder with the images beside it. Set each `at` to the moment the voiceover says that thing.
6. **Review stills.** Run `check`, then `stills`. Open the contact sheet for each format and look: readable text, highlight boxes on the right spot, nothing private visible, no arrows crossing cards. Fix and repeat. To place a highlight box accurately, draw a grid on a copy of the screenshot and read the coordinates.
7. **Render.** `python3 walkthrough_engine.py render storyboard.json --format both --out project-name`.
8. **QC and deliver.** Pull frames from the finished MP4 at a few narration points, check they match, and send the files with a short note.

## Writing on-screen text

- Keep it short: headings up to 8 words, node labels up to 3 words, details up to 8 words.
- Plain, direct, specific. Name the tool, task and outcome. No buzzwords. If a brand-voice skill is available for the user, follow it.
- Never invent numbers, time savings, clients, results or testimonials. Use `stats` only with figures the user supplied, and fill `source` with where they come from.
- Do not claim a step is automated if a person does it. Show human review steps as such.
- If the video promotes legal services, remind the user to check it against the applicable advertising rules.

## Branding

Defaults are in `assets/brand.json`. For a client video, add a `brand` object to that storyboard; it overrides only the keys given. Do not edit the default file for one client. Use only logos the user supplies. Do not redraw other companies' logos; the built-in icons are generic.
