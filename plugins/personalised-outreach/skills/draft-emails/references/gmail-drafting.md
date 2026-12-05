# Saving drafts in Gmail

Only create drafts. Never use a send, reply or forward tool.

## Documents and videos

Link to them; do not attach them. The campaign profile lists each link. Do not draft with a link the profile does not list.

(Attaching failed in scheduled runs: a file downloaded from Drive was refused, and the project copy could not be saved to disk. Links work in every kind of run.)

## Creating the draft

- `to`: the recipient's work email.
- `body`: plain text with full links.
- `htmlBody`: `<div dir="ltr">` with `<p>` paragraphs, `<br>` line breaks and named links (for example "Read the teardown (PDF)").

## Verify

Read the new draft back and confirm the recipient, subject and every link.

## Keep the original

For learn-from-sent, add each verified draft to the Project doc `claude/outreach-<campaign>-originals-YYYY-MM-DD.md` (Africa/Lagos date). Read the doc first if it exists, and keep its entries. Per entry:

```
### <draft ID> | <recipient> | <company>
thread: <thread ID>
subject: <subject>

<plain text body exactly as drafted>
```

In a batch, write the doc after every five drafts and at the end, including when the run stops early. Without a Projects tool, say that these drafts will not be learned from.

## Links must open directly

The Gmail connector stores every link as a `google.com/url?q=...` redirect, in plain text and HTML alike, which shows the reader a redirect notice. Do not try to disguise links to get past this.

- If Claude in Chrome is available and connected, run fix-draft-links on the drafts just created.
- If not, say at the top of the report: "Links still go through a Google redirect. Run fix-draft-links before sending."
