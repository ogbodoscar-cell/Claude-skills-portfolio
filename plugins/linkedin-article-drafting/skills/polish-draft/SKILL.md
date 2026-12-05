---
name: polish-draft
description: This skill should be used when the user asks to "polish my draft", "run the passes again", "humanize this article draft", "apply my brand voice to the draft in Gmail", "I edited the draft, check it", or to change something in an article draft already saved in Gmail.
---

# Rework an article draft already in Gmail

1. Find the draft (`subject:"Article draft"`). If more than one could be meant, ask. Read it with full content.
2. Treat what is in Gmail as the current text. Oscar edits there. Keep his wording and facts unless he asks for a change; if his edit looks factually wrong, breaks a rule or is a typing slip, tell him instead of silently replacing it.
3. Load `anthropic-skills:oscar-brand-voice` and `anthropic-skills:humanizer`. If either is unavailable, say so and stop.
4. Make the changes he asked for, verifying any new fact (see `../draft-article/references/research-and-verification.md`).
5. Brand voice pass.
6. Humanizer pass, as the final writing step. Follow `../draft-article/references/standard.md`.
7. Save with `update_draft`, sending the full HTML with original link addresses, not `google.com/url` redirects. If the draft has attachments, `update_draft` would remove them: make a new draft with the same files or ask first.
8. Read it back, run `../draft-article/scripts/check_article.py` on the same HTML, and compare facts and attributions with what was there before. Any further fix goes through the humanizer again.
9. Tell him what changed and what still needs his check.

Never send, post or publish.
