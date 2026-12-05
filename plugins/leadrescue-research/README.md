# LeadRescue Research

A daily research agent for LeadRescue AI. It finds senior people and work emails at real estate firms, fills the lead sheet, writes why each firm may need LeadRescue, and marks which rows are ready for email drafting. It never sends or drafts email.

## Use it

Say "run the lead research" or "research my leads".

## Connect first

| Connector | Needed for |
|---|---|
| Google Sheets | Required: reading and updating the lead sheet |
| Firecrawl | Recommended: finding named work emails |
| Apollo.io | Optional: stays unused until you approve a credit limit |

Gmail will be needed later by the drafting agent, not by this one.

The plugin does not install connectors; connect them in your Claude settings.

## Daily run

Installing the plugin does not schedule anything by itself. The daily task is set up separately and carries its own copy of these rules, so a change here also needs the task updated. Ask Claude to "update the daily LeadRescue task to match the skill".

## Settings you might change

Open the skill and edit the Settings table: sheet, companies per run, credit limits and start time.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install leadrescue-research --marketplace ogbodoscar-cell/claude-skills-portfolio
```

On older versions, add the marketplace first with `/plugin marketplace add ogbodoscar-cell/claude-skills-portfolio`, then run `/plugin install leadrescue-research@oscar-ogbodo-skills`. For claude.ai, see the main README.
