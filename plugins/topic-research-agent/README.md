# topic-research-agent

The research half of Oscar's LinkedIn article pipeline.

- **daily-research**: researches, scores and shortlists three topics. Every topic must be relevant to Nigeria or Africa. Scans Gmail for the newsletter senders you have permitted and opens the documents attached or linked in their issues.
- Both skills follow your market research method: sourced claims, facts kept apart from inference, existing coverage, counter-evidence and a recommendation.
- **topic-brief**: after you pick one, writes the sourced brief for the drafting agent.

Everything is saved in the Google Sheet "Topic Research Agent - LinkedIn Articles". Note what you see trending on LinkedIn or X, or are asked about, in its "Your signals" tab. List newsletters to follow in its "Newsletters" tab.

Say: "run the daily research", "pick 1", or "set up the daily research task".

Needs the Google Sheets connector, and the Gmail connector for email newsletters. Claude in Chrome is optional and adds Google Trends comparisons. No paid tools. Runs count against your Claude usage.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install topic-research-agent --marketplace ogbodoscar-cell/claude-skills-portfolio
```

On older versions, add the marketplace first with `/plugin marketplace add ogbodoscar-cell/claude-skills-portfolio`, then run `/plugin install topic-research-agent@oscar-ogbodo-skills`. For claude.ai, see the main README.
