# Walkthrough Video

Takes a finished product to a narrated walkthrough video: script, screenshot cues, voiceover timing, and landscape and vertical cuts. It handles everything around the render and hands the storyboard to `kaz-documentary:automation-walkthrough`.

## What it does

- Follows one example customer through the product in the order things happen
- Visual cue for every line or two of the script, each naming a numbered screenshot
- Re-times every scene to the real recording, not the estimate
- Separate layout for vertical video (closer zooms, narrower grids)
- Checks every frame for personal data before delivery

## Try it

Ask Claude: "Make a walkthrough video of my automation for LinkedIn and YouTube"

## Files

Needs the kaz-documentary plugin from this repository for rendering.

## Install

- **claude.ai or Claude Desktop:** download [`walkthrough-video.zip`](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/walkthrough-video.zip), then go to Settings, Capabilities, Skills and upload it.
- **Claude Code:** copy this folder into `~/.claude/skills/`, or install the bundle from the marketplace as described in the [main README](../../README.md#install-and-test).
