# Sheet and handoff

## Columns

Name; Job title; Company; Country; Website; Work email; Email type; Fit rationale / personalisation angle; Evidence and sources; Research attempts; Last researched; Research status; Handoff to drafting.

- Keep ONE column for fit, rationale, problem and personalisation angle. Never add a second.
- Do not delete, sort or reorder anything. Do not recreate a column the user deleted without telling them.
- Email type is exactly "Named person", "Role inbox" or "General inbox".

## Research bookkeeping

Add 1 to Research attempts once per row per run and set Last researched to today.

Research status:
- "Complete": all filled, named person's email.
- "Retry - no named email"
- "Retry - no email"
- "Closed - not found after 3 tries": the third attempt still leaves a gap.

## Handoff to drafting

| Value | When |
|---|---|
| Ready - named person | A named person's work email, rationale filled, no doubt flagged |
| Ready - company inbox | Only a general or role inbox, rationale filled, no doubt flagged |
| Check first | Any doubt: person may have left, old source, title unconfirmed, address on an unconfirmed domain or likely to bounce, rationale missing. Write the reason in Evidence and sources, starting "CHECK:" |
| Not ready - no email | Work email empty |

- Set a value on every row with a company where the cell is blank, even rows not researched this run.
- Recalculate rows researched this run and rows marked "Not ready" that now have an email.
- Never overwrite a value starting "Drafted", "Sent", "Do not contact" or "Skip".
- The user may change "Check first" to a Ready value after checking. Do not change it back unless this run finds a new doubt.

## For the drafting agent (not yet built)

Agreed so far:
- Pick up rows whose handoff starts with "Ready". Leave "Check first" and "Not ready" alone.
- Use Name, Job title, Company, Country, the rationale column and Evidence and sources to personalise.
- Create a Gmail draft with the necessary attachments, then notify the user. Never send.
- Mark the row "Drafted YYYY-MM-DD".

Still to settle when building it: which attachments; whether the Gmail connection can attach files to a draft (not yet tested); wording and opt-out line; consent and marketing rules by country before anything is sent.
