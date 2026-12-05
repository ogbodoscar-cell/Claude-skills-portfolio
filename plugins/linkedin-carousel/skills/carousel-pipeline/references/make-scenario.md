# Make scenario (as of 5 December 2026)

This is a description for checking or rebuilding, not an export of the scenario.

- Name "LinkedIn Article Publisher", in your own Make team and zone, triggered by an email hook (scenario, team and webhook IDs kept private).

## Route A: an article
1. Email hook receives the article.
2. OpenAI step writes the short post (question at the end, 2 or 3 hashtags).
3. OpenAI step makes the image.
4. "Ready to paste" email to Oscar: cover image, post angle, short post preview, full article.
5. LinkedIn image post, then a Google Sheets log row. Both skipped when the subject has [no post].
6. HTTP call that starts the Claude carousel task, passing the article subject and mode. On error it emails "Carousel not started".

## Route B: subject contains [Carousel]
1. Upload the attached PDF to LinkedIn.
2. Post it with the email body as caption (skipped for [no post]).
3. Email the result ("Carousel posted", "Carousel test passed" or "Carousel NOT posted") and log a row.

## Connections needed
Email hook, OpenAI, LinkedIn, Google (Sheets and mail), and the task's API address and token in the HTTP step (Oscar enters these).

## Not done yet
- The short-post prompt has no hook instruction. Suggested line for Oscar to paste: "Open with a hook on its own line, one short sentence of about 15 words at most, true to the article and with no clickbait."
- A real article (without [no post]) had not yet been seen running short post, image and carousel call together.
