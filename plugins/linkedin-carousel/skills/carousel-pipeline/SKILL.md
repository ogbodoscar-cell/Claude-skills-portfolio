---
name: carousel-pipeline
description: This skill should be used when Oscar asks "how does the carousel pipeline work", "check the pipeline", "why did the carousel not arrive", "why was my post not published", or wants the Make.com or scheduled-task side set up, repaired or changed.
---

# Article to LinkedIn: how it works

1. Scheduled task "LinkedIn article drafting (5 a day)" saves article drafts in Gmail with no recipient (plugin linkedin-article-drafting). Runs 05:36, 07:36, 12:36, 15:36 and 19:36 Lagos time.
2. Oscar reads one, adds the publisher address and presses Send.
3. Make scenario "LinkedIn Article Publisher" writes the short post and image, emails him the full article as "Ready to paste" (the full article is NOT posted automatically), posts the short post and image **without asking again**, logs it and calls the carousel task.
4. Scheduled task "LinkedIn carousel (API)" builds the PDF (about 6 minutes) and saves a Gmail draft `[Carousel] <title>`. It never sends.
5. Oscar checks it and presses Send. Make posts the PDF with the email body as caption and emails the result.

`[no post]` in a subject = test: nothing goes to LinkedIn.

## Checking a problem, in order
1. Sent mail: did the email go to the publisher address, with the intended subject?
2. Make: is the scenario active, and what do its latest executions say? List executions and hook status only.
3. "Carousel not started" email: the call to the Claude task failed (usually the token or the task is off).
4. Scheduled tasks list: is "LinkedIn carousel (API)" enabled, and how did its last run end?
5. Task finished but no draft: it skips a title that already has a `[Carousel]` draft or sent mail, and looks back only 3 days.
6. Make usage: the free plan allows 1,000 operations a month and 2 active scenarios; an article plus carousel uses about 17 to 19.

## Safety rules
- Nothing is posted during testing. Any live post comes from Oscar's own Send.
- The task's API token is generated and pasted into Make by Oscar himself. Never ask for, view, type or repeat it.
- Do not read the scenario blueprint: it contains the token. If the token is ever exposed, Oscar should revoke it and make a new one.
- Keep the publisher address private: mail sent to it can lead to a public post.
- Do not edit the carousel task or the scenario unless Oscar asks.

Setup details: `references/make-scenario.md` and `references/scheduled-task.md`.
