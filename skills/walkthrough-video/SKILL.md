---
name: "walkthrough-video"
description: "Use to take a finished product from nothing to a narrated walkthrough video: script, screenshot cues, voiceover timing, landscape and vertical. Wraps automation-walkthrough for rendering."
---

# Walkthrough video

**Single goal:** a video that shows a business owner the product working, by following one case through it.

This skill covers everything around the render: learning the product, the script, the screenshots, the voiceover handoff and the checks. For the storyboard and rendering itself, load `kaz-documentary:automation-walkthrough` and follow it. If it is not available, say so before starting, because this skill has no renderer of its own.

The script, voiceover and picture share one timeline. Each approval below protects the next step from rework.

## 1. Gather what exists

Read the project docs, any product teardown (its text, example and screenshots are the first source), past chats and the live system (read only). List what is automated, what a person does, what is planned and how it runs today. Narration may only claim what the live system does; check schedules and connected inputs.

## 2. Ask, with options

Use AskUserQuestion, recommended option first. Skip what is already answered and state assumptions.

- **Focus:** walkthrough only with a brief intro (recommended) / walkthrough plus problem and value / short teaser
- **Story:** reuse the teardown's example customer / a new made-up customer; how far to follow them (first follow-up / through to sale and after-sale)
- **Length:** about 60 seconds / 90 seconds / 3 minutes or less / full length
- **Format:** landscape and vertical / landscape / vertical
- **Captions:** on vertical with a no-caption copy too / both formats / none
- **Voice:** the user records / the user generates it elsewhere (no voice is generated here)
- **Style:** Lexamor navy #17275C and gold #C5A35C / client colours / neutral
- **Ending:** the offer and contact details. For a Lexamor service offer: assess their process, apply the system to it and embed it in how they work, for a fee; Lexamorpartners@gmail.com, +234 902 080 1777, linkedin.com/in/Oscar-ogbodo, lexamorpartners.substack.com. Confirm before use.

## 3. Write the script and get approval

- Follow the one customer through the product in the order things happen: entry, processing, record, alerts, follow-up, stages, dashboard, daily use, ending.
- Plain spoken language. It must not read like marketing copy; leave benefits and before/after to the teardown unless the user asked for them.
- Many specific visual cues, roughly one for every line or two. Each cue names a numbered image file and what to highlight or zoom to.
- Give every scene a start time and total length. Say these are estimates; real recordings can differ by a minute or more on a four-minute script.
- Label any stage that goes beyond what really happened as "Illustration".
- Deliver the script as a document, plus a voiceover text file with only the spoken words, one sentence per line.
- List open items: missing screenshots, claims not yet true, visible faults.

## 4. Collect the screenshots

Reuse teardown images where they are sharp enough. Capture the rest with Claude in Chrome without saving changes; ask before adding test data or running anything. Check that the images actually show the story's customer, and tag any substitute on screen. Number the files to match the script, cover personal data with solid boxes, open every image, and send them as a zip. Report typos or layout faults visible in them so they can be fixed and retaken.

## 5. Time to the recording

When the audio arrives, check its length. If there are several recordings, confirm which to use. Align every scene and highlight to the audio, not to the earlier estimates. If the closing card needs to stay after the voice ends, pad the audio with about 5 seconds of silence.

## 6. Render and make it readable

Render with `automation-walkthrough` and review contact sheets before the full render.

- Crop and enlarge wide spreadsheets and emails; never retype their content.
- Vertical needs its own layout: closer zooms, narrower grids, fewer table columns, text re-wrapped from the same pixels. Tell the user what was left out.

## 7. Check and deliver

- Pull frames at narration points and confirm picture matches voice.
- Inspect for unredacted personal data, including sender names and profile photos.
- Check the length against the current limits of the platforms the user will post to (search, since limits change) and offer a shorter cut if needed.
- If it presents a legal practice's service, remind the user to check advertising rules.

Send the files with a short list of what to fix before publishing, and ask the user to watch once with sound. Do not post or publish unless asked. In a project, save notes: files delivered, choices made, open items.