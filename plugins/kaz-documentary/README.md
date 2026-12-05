# Kaz Documentary

Turns a voiceover and a folder of images into a narrated documentary video in the Kaz evidence-board style. It uses one continuous camera over a map or board, pinned archival photos, red circles and strings, typed name tags, stamps, year and thesis cards, and a glitch end title. For key moments it can cut in vintage silent-film 2D animation.

**To use it,** ask: "Make a Kaz documentary from this voiceover and these images", optionally adding "make the [moment] part a vintage 2D animation".

**What you provide:** a voiceover (MP3 or WAV) or a script, plus photos of the people and events. You supply photos of real people yourself.

**What it makes:** maps, notes, labels, stamps, 2D scenes, intertitles, music and sound effects, delivered as a 1080p MP4.

**Requirements** (all standard in Claude's workspace): Python 3 with numpy, opencv-python and Pillow; ffmpeg; the FreeMono and Caladea fonts.

## Automation Walkthrough

Turns a voiceover, screenshots and a description of an AI automation or business application into a clean walkthrough video in landscape, vertical or both.

**To use it,** ask: "Make an automation walkthrough video from this voiceover and these screenshots".

**What you provide:** the voiceover and its script, screenshots or images, and the steps of the automation.

**What it makes:** title and closing cards, animated workflow diagrams, sliding and zooming screenshots with highlights, before and after comparisons, captions, and 1080p MP4 files.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install kaz-documentary --marketplace ogbodoscar-cell/claude-skills-portfolio
```

On older versions, add the marketplace first with `/plugin marketplace add ogbodoscar-cell/claude-skills-portfolio`, then run `/plugin install kaz-documentary@oscar-ogbodo-skills`. For claude.ai, see the main README.

## Credits

The original Kaz Documentary plugin and its evidence-board skill (`skills/kaz-documentary`) were created by Kaz. Oscar Ogbodo extended the plugin: he added the Automation Walkthrough skill (`skills/automation-walkthrough`, with its storyboard engine, timing estimator and brand settings) so the plugin can make walkthrough videos that explain AI automations and business applications. The original work remains its author's. The MIT licence in this repository covers Oscar's additions only.
