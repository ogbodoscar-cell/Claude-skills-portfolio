# LinkedIn Carousel Builder

Turns one article into an illustrated LinkedIn carousel (PDF, at most 10 slides) in navy and white, with cartoon people acting out each point.

## What it does

- A slide plan that tells a story: hook, one point per slide, the key question for the reader, then the call to action
- `scripts/kit.py`: brand frame, text helpers, Open Peeps figures (CC0), editable HTML and PDF export
- Automatic checks for text that is too long, plus a look at every slide preview before delivery
- Writes a LinkedIn caption that stays within what the article says
- Works in chat or as an unattended scheduled run that leaves the PDF in a Gmail draft

## Try it

Ask Claude: "Turn this article into a carousel"

## Files

`scripts/`: setup.sh, kit.py, base.css, editor.js, peeps.js and an approved example carousel. `assets/emblem.png`. Needs Node and Python with Playwright.

## Install

- **claude.ai or Claude Desktop:** download `lexamor-carousel.zip` from the [latest release](https://github.com/ogbodoscar-cell/claude-skills-portfolio/releases/latest), then go to Settings, Capabilities, Skills and upload it.
- **Claude Code:** copy this folder into `~/.claude/skills/`, or install the bundle from the marketplace as described in the [main README](../../README.md#install-and-test).
