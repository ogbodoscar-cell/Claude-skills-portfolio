# Personalised Outreach

Drafts brief, personal outreach emails for any product or service and saves them in Gmail. It never sends.

| Skill | What to say |
|---|---|
| campaign-setup | "Set up a new outreach campaign for ..." |
| draft-emails | "Draft an email to this lead" |
| review-drafts | "Check my outreach drafts" |
| daily-drafting-run | "Run today's drafts" or "Turn on daily outreach" |
| learn-from-sent | "Learn from my sent emails" |
| fix-draft-links | "Fix my draft links" |

LeadRescue AI is the first campaign.

## How it learns

Each draft's original text is kept in the claude.ai Project. After you edit and send a draft, the next run compares the two, records your corrections as lessons and reads them before writing. Say "show me the lessons" to see, change or remove them.

## Needs

Gmail, Google Drive and Google Sheets connected, and a claude.ai Project for the learning records. Claude in Chrome for direct links and booking pages. The humaniser and brand voice skills are used when available.

## Known limits

- Drafts made through the Gmail connection carry Google redirect links. They can be made direct only through Chrome on your computer.
- Only emails sent from the connected Gmail account are learned from.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install personalised-outreach --marketplace ogbodoscar-cell/claude-skills-portfolio
```

On older versions, add the marketplace first with `/plugin marketplace add ogbodoscar-cell/claude-skills-portfolio`, then run `/plugin install personalised-outreach@oscar-ogbodo-skills`. For claude.ai, see the main README.
