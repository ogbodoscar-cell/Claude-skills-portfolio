---
name: campaign-setup
description: This skill should be used when the user asks to "set up a new outreach campaign", "use the outreach agent for another product or service", "create a campaign profile", "change the campaign", "update the booking link, signature or document links", or "set up a booking page for outreach".
---

# Set up or change a campaign

A campaign profile holds everything the other skills need. LeadRescue's profile ships with the plugin (draft-emails `references/campaigns/leadrescue.md`). Use it as the model.

## Collect

Take what is already known from the chat and files. Ask only for what is missing, a few questions at a time. Use `references/profile-template.md`.

For the offer, separate what works today from what is planned. Confirm it with the user; drafts may only claim what works today.

## Booking page

If the call to action is an appointment and there is no link, offer to create a Google Calendar appointment schedule through Claude in Chrome: title, length, days, hours and time zone, Google Meet, short description. Confirm the days and hours first. Then offer a test booking to prove the confirmation, the alert to the host and the calendar event. A test booking creates a real event and emails, so ask before pressing Book.

## Documents and videos

Put each file in Google Drive and link to it. A prospect can open it only if it is shared as "anyone with the link can view"; ask before changing sharing. Confirm the permission, then record the link and its label.

## Save

- A new campaign: save the profile as a Google Doc named "Outreach campaign - <name>" in Drive, and give its link. Daily tasks for it must name that document.
- A change to LeadRescue: the plugin's own copy is read-only while running. Update the plugin and ask the user to accept the new version.

## Before the first batch

Write two samples with draft-emails and get approval. Raise marketing consent rules for each target country as something for the user to confirm; do not state them as settled.
