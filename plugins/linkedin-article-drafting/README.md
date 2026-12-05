# LinkedIn article drafting

Turns research topics into finished LinkedIn article drafts in Gmail. Nothing is sent or posted.

## What each article goes through

1. Topic from the research sheet
2. Verification against sources
3. Initial draft and independent fact check
4. Brand voice pass, then humanizer pass
5. Saved to Gmail Drafts
6. Brand voice pass again, then the final humanizer pass
7. Check, log and phone notification

## Skills

- **daily-draft**: one scheduled run, one article; also sets up or changes the five daily times
- **draft-article**: draft any topic on request
- **polish-draft**: rework a draft already in Gmail

## Needs

Gmail and Google Sheets connectors, web search, and the account skills `oscar-brand-voice` and `humanizer`. The topic research agent supplies the topics.

## Daily times (Lagos)

Drafts wanted about 6am, 8am, 1pm, 4pm and 8pm. Runs start about 24 minutes earlier.

## Before posting

Read the holds in the notification or the "Drafting log" tab. Add your own example or judgement. Do the Rule 39 read. Five drafts a day is a pool to choose from: the Lexamor LinkedIn playbook sets three to four posts a week.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install linkedin-article-drafting --marketplace ogbodoscar-cell/claude-skills-portfolio
```

On older versions, add the marketplace first with `/plugin marketplace add ogbodoscar-cell/claude-skills-portfolio`, then run `/plugin install linkedin-article-drafting@oscar-ogbodo-skills`. For claude.ai, see the main README.
