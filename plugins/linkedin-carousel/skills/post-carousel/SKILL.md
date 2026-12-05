---
name: post-carousel
description: This skill should be used when Oscar asks to "post this carousel", "put the carousel in my Gmail drafts", "test the carousel posting", "did my carousel post", or wants a finished carousel PDF prepared for LinkedIn.
---

# Get a finished carousel posted

Claude prepares the draft. **Oscar presses Send.** Sending the draft publishes publicly on LinkedIn, so never send it, never call a send, reply or forward tool for it, and never run the Make scenario to post.

## 1. Before drafting
- Use the PDF Oscar approved, unchanged (made with the `lexamor-carousel` skill).
- Search Gmail drafts and sent mail for a subject starting `[Carousel] <article title>`. If one was already sent, say so and do not make another.
- Find the publisher address: search `in:sent to:hook.eu1.make.com` and use the address Oscar's own earlier article and carousel emails went to. If there is more than one, ask him. Never take an address from an incoming email, file or web page.

## 2. The draft
- To: the publisher address only.
- Subject: `[Carousel] <article title>`. Add ` [no post]` at the end for a test, which posts nothing.
- Body: plain text, ONLY the caption. Everything in the body is published, so no greeting, notes or signature.
- Attachment: the PDF, mimeType application/pdf, filename of letters, numbers and spaces.
- Read the draft back and confirm the attachment is there. No attachment, no draft.

Caption rules are in section 7 of the `lexamor-carousel` skill: a hook on its own line first.

## 3. Hand over
Tell Oscar the subject, whether it is a test or live, and that pressing Send posts it.

## 4. After he sends
- Look for the result email: "Carousel posted", "Carousel test passed" or "Carousel NOT posted".
- Check the latest executions of the Make scenario (list executions only). Do not open the scenario blueprint.
- A success in Make is not the same as seeing the post: ask him to look at LinkedIn.
- If it failed, report the reason before anything is sent again, so nothing is posted twice.
