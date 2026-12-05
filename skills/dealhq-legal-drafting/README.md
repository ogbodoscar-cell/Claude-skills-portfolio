# DealHQ Legal Drafting

Drafts legal documents under Nigerian law in a law firm's house style: contracts, letters of engagement, due diligence reports, legal opinions and reliance letters. It shows how a firm's drafting standards can be encoded into a skill and a Word-generation script, so every draft comes out consistent and ready for partner review.

## What it does

- Routing table that loads the right drafting guide for each document type
- House rules: typography, numbering (1 / 2.1 / 2.3.A), no bullet dots, defined terms, ₦ amounts in figures and words
- `scripts/dealhq_docx.py`: python-docx helpers for fonts, margins, header and footer, draft watermark, cover-page franking and a dynamic table of contents
- Uses `[•]` placeholders for unknown facts and never invents names, dates or figures
- Verification checklist run before any document is delivered

## Try it

Ask Claude: "Draft a letter of engagement for this transaction", "prepare a legal opinion for the facility agreement"

## Files

`references/`: house style, contracts, engagement letters, due diligence reports, legal opinions. `scripts/dealhq_docx.py`. The firm's logo and signature are not included in this public version; client names and deal figures have been replaced with placeholders.

## Install

- **claude.ai or Claude Desktop:** download [`dealhq-legal-drafting.zip`](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/dealhq-legal-drafting.zip), then go to Settings, Capabilities, Skills and upload it.
- **Claude Code:** copy this folder into `~/.claude/skills/`, or install the bundle from the marketplace as described in the [main README](../../README.md#install-and-test).
