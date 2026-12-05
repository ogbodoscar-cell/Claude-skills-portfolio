---
name: fix-draft-links
description: This skill should be used when the user asks to "fix my draft links", "remove the redirect notice", "make the links go directly", "clean the links before sending", or after outreach drafts have been created through the Gmail connector and Claude in Chrome is available.
---

# Make draft links open directly

The Gmail connector saves links as `https://www.google.com/url?q=...`. Restore the real address inside Gmail on the web. **Never press Send, and never use a keyboard shortcut that sends.**

Needs Claude in Chrome, with the user's Gmail signed in. If it is not available, say so and stop.

## Which drafts

Today's outreach drafts, or the ones the user names. Leave every other draft alone.

## Approved links

Only the links listed in the campaign profile. Restore a link only when its `q` value is on that list (a website listed with https may appear with http; restore the https form). If a draft holds any other redirected link, leave that link, and report it as something to look at.

## For each draft

1. Open the draft with its view link and wait until the body shows.
2. In the "Message Body" box, for each anchor whose href is a `google.com/url` address with an approved `q`, set href to the approved address and remove `data-saferedirecturl`.
3. Click in the body, type one space and delete it, so Gmail saves.
4. Wait for "Draft saved", then close the compose window with its X.
5. Read the draft back with the Gmail connector (full content). Confirm the links are direct, and the recipient and subject are unchanged.

## Report

Drafts fixed, drafts that failed and why, and any link that was not on the list. This has not been proven on a received email until the user sends one to themselves and clicks it.
