---
name: "competitor-ad-teardown"
description: "Analyse competitors' ads in any sector (Google, YouTube and video, Meta, TikTok, LinkedIn): find recycled hooks, offers and visuals, separate generic from strong, and draft fresh angles, ad copy and a stand-out recommendation per competitor."
---

# Competitor ad teardown

Turn a set of competitor ads into a clear picture of what is being recycled, what is genuinely strong, and where a better ad can win. The output is a teardown document plus draft copy the user can run.

## Principles

- **Never invent ad content.** Ad libraries are hard to scrape, and a gap filled with plausible-sounding copy ruins the whole analysis. Report what was captured and what was not, in plain words.
- **"Working" means clear and intent-matched, not proven.** Ad libraries rarely show spend, clicks or conversions. Judge executions on specificity and fit to the searcher or viewer, and say so. Longevity and variant count are weak signals; use them only when the data shows them.
- **Match the lens to the platform.** For search ads, intent decides: clarity of the product and the offer wins. For display, social and video, the hook and visual that stop attention matter more, but a vague offer still loses.
- **Competitor claims are benchmarks, never ingredients.** Do not reuse a competitor's numbers, ratings or guarantees in the user's copy. Use placeholders for every fact the user must supply, and flag claims that need substantiation.
- **Do not copy creative.** Learn the angle and beat it; do not reproduce a competitor's distinctive wording, imagery or characters.

## Workflow

### 1. Intake: ask only what changes the work

Infer from the conversation first. Ask only for the gaps, a few questions at most, using a multiple-choice question tool if one exists:

- **The user's business**: what they sell, to whom, price range, region, delivery and returns terms, real proof points (reviews, volumes, guarantees).
- **The platform and funnel stage**: Google search, display, YouTube, Meta, TikTok, LinkedIn; awareness or purchase intent.
- **The competitors**: names, advertiser page links, or sample ads.
- **The goal**: leads, sales, subscriptions, awareness.

If the user is away or the question would stall the work, state your assumptions in the first lines of the output and continue. Analysis can start without the user's business details; draft copy needs them, so use bracketed placeholders until they arrive.

### 2. Capture the ads

Work down this ladder and stop at the first rung that yields real ad content.

1. **What the user already gave you**: pasted copy, screenshots, links. Screenshots in the conversation can be read directly.
2. **Scraper connector** (if present, for example Simplescraper): read a page as Markdown, extract named fields, or take a screenshot. Try the advertiser page first, then individual ad pages. Retry a timeout once, not repeatedly; each call can spend credits. Run independent pages in parallel.
3. **Screenshot tool** on the ad page, when the scraper returns only a shell. Use a delay of about 8 to 10 seconds and wait for network idle, with ad hiding turned off, because the tool's default may hide the very ads you want. Screenshots of large pages often time out; if one does, move on.
4. **Ask the user for screenshots** of the ad grid and of opened ads, taken in their own browser while signed in. This is frequently the most reliable route, so offer it as soon as automatic capture stalls instead of after many failed attempts. Tell them what to capture: the whole grid, then a few opened ads, and any video ads' title and first frame.

Do not claim you viewed an image or page you could not open. If a capture returns a placeholder (for example "removed for a policy violation" or "we're not able to show you this ad"), treat it as a possible rendering limit, say so, and do not report the ad as removed unless something else confirms it.

#### Platform notes

- **Google Ads Transparency Center** (adstransparency.google.com): the advertiser page lists ad tiles and links to each creative, and a creative page shows format (text, image, video) and last-shown date. The ad itself renders inside an embedded frame, so a scraper usually gets the links and dates but not the headline or description. The page can time out. The user can filter by region, date and format on the page; ask them to filter by format and screenshot each. Search ad tiles show the headline, description, sitelinks and sometimes a rating; display ads show the banner image; video ads show a thumbnail with a title and channel.
- **Meta Ad Library** (facebook.com/ads/library), **TikTok Creative Center**, **LinkedIn Ad Library**: public libraries with a similar pattern. Try the scraper, and fall back to user screenshots when it returns a shell or a login wall.
- **Competitor websites and landing pages**: when ad copy cannot be captured, a scrape of the pages the ads point to shows the offer after the click. This is an inference about the ad, not the ad itself, so label it that way.

#### Video ads

A scraper reads text, not footage, so build the video picture from parts and say which parts you could see:

- **Metadata**: read the video page (for example a YouTube watch page) for title, channel, subscriber count, duration, description and any chapters or transcript text.
- **Frames**: use the user's screenshots, or, if they upload the video file, extract frames with ffmpeg (about one per second for the first five seconds, then one every two to three seconds). Look at the frames with the image reader.
- **Audio**: if a transcription tool is installed or a transcript is on the page, use it; otherwise ask the user to paste captions.
- **Analyse**: the first three seconds (the hook), how fast it cuts, on-screen text, who speaks, the offer, the call to action and the closing frame. On skippable in-stream placements the first five seconds decide whether the ad is watched, so weigh them most.
- **Be honest about the limit**: a title and thumbnail alone support only a limited read of the topic and format. Do not describe pacing, music or a call to action you did not see or hear.

### 3. Log every ad

For each ad or placement, record: advertiser, format and size, headline, body copy, call to action, the hook (the first thing that earns attention), the offer, concrete proof (numbers, ratings, guarantees), the visual, the apparent audience and intent, and any sitelinks or extensions. Number the exhibits (B1, B2 for one advertiser, R1, R2 for another) so the document can point to them.

Count carefully. Screenshots often repeat tiles; say "visible banners, some repeated" rather than quoting a total you did not verify.

### 4. Analyse

Work through these in order:

- **Recycled elements**: hooks, offers, visuals and angles that repeat within an advertiser and across advertisers. Repetition across rivals is the clearest sign of a generic position.
- **Generic versus strong**: generic is anything that could be pasted onto any rival's ad (unsourced "#1" or "best", taglines instead of reasons, hedged shipping, "Shop Now" on everything, a seasonal slogan with no offer). Strong is specific, checkable and matched to the viewer's intent (a price ceiling, a scale figure with a number, a visible rating, a headline that names the product, a sitelink for each need).
- **Gaps**: what no one states. Common blanks are price, contents, delivery date, returns or risk reversal, a named scenario or recipient, and verifiable proof.
- **Platform mechanics**: unfilled dynamic fields (for example a literal "[Price]"), truncated headlines, extensions, and a mismatch between format and message. If you suspect a rendering artefact rather than a real flaw, say so.

### 5. Generate angles and copy

Build 5 to 8 angles from the gaps, each with a hook, an offer, proof and a call to action. Useful angles to test against the gaps:

- show the contents and the price up front
- name the scenario or recipient, not the category
- delivery certainty with a real deadline
- budget and recipient together
- risk reversal (returns, guarantee)
- verifiable proof in place of a superlative
- a direct comparison or switching reason
- an objection answered in the headline
- availability or local relevance

For search, write responsive search ad assets within the limits below, and check the character counts before presenting them. Use bracketed placeholders for every fact, price, date and policy the user must supply, and recheck lengths once filled.

Then pick **one stand-out recommendation per advertiser**: the single most exploitable opening against that competitor, with the reasoning and draft copy. Say how to test it (against what control, judged on which metric).

#### Typical limits (approximate; verify against current platform documentation before launch)

- Google responsive search ads: headlines 30 characters (up to 15), descriptions 90 characters (up to 4), two display path fields of 15 characters.
- Google sitelinks: link text 25 characters, two description lines of 35 characters. Callouts: 25 characters.
- Google responsive display ads: short headline 30, long headline 90, description 90, business name 25.
- Meta feed ads: primary text is usually truncated after roughly 125 characters; headlines are best kept near 40.
- YouTube skippable in-stream: the skip option appears after about five seconds, so the hook goes in the first five.

### 6. Deliver

Produce the teardown as a document the user can keep and share, using whatever document output the host offers (a Docs-type artifact if listed, otherwise a Word or markdown file). Build it as an outline first, then fill one section at a time so the user sees progress. Use this structure:

1. Bottom line
2. What this is based on, including what could not be captured and why
3. Teardown per advertiser: a table per advertiser with exhibit, format, message, concrete offer or proof
4. Generic versus working: a two-column table per advertiser, then what the advertisers share
5. Stand-out recommendation per advertiser, with draft copy
6. Next steps and the data that would sharpen the analysis (live search captures, the user's own auction insights, real figures for the placeholders)

If the user's screenshots cannot be embedded in the document, caption each exhibit in words and tell the user to paste the originals beside the matching label.

Keep the chat reply to a couple of lines: the link, what the user can do next, and any interpretation you assumed.

## Quality checks before delivering

- Every quoted line of copy came from a capture, and every exhibit is labelled.
- No competitor figure appears in the user's draft copy.
- Headlines and descriptions are within the platform limits as written, and counts were checked, not estimated.
- "Working" claims are framed as judgement, not performance.
- Limits and gaps are stated in the document, not buried.