# Legal Due Diligence (LDD)

A 10-phase legal due diligence process with Nigerian law as the primary framework and IBA, OECD and FATF practice applied throughout. Claude works through the phases with the lawyer one at a time, stopping for confirmation after each, and never moving ahead on assumptions.

## What it does

- Finds the report template in your project folder and structures every output to it (falls back to a bundled template)
- Takes an inventory of every document in the folder and reads each one before analysing it
- Phases: research, transaction deep dive, client profile, multi-expert scope, information map, request list, document review, external verification, legal synthesis, report drafting
- Missing Document Notices that state the legal consequence of each gap
- Risk register with severity, likelihood, legal basis and mitigation; Word report through the docx skill
- Never fabricates registry searches: it points to the right portal (CAC, FIRS, court registries) and asks the lawyer for results

## Try it

Ask Claude: "Run due diligence on this acquisition", "what documents do I need for this deal?", "red flags in this transaction"

## Files

`references/`: document checklist, international standards, report template, Nigerian legal framework

## Install

- **claude.ai or Claude Desktop:** download [`legal-due-diligence.zip`](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/legal-due-diligence.zip), then go to Settings, Capabilities, Skills and upload it.
- **Claude Code:** copy this folder into `~/.claude/skills/`, or install the bundle from the marketplace as described in the [main README](../../README.md#install-and-test).
