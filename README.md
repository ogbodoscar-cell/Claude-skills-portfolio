# Claude Skills and Plugins Portfolio

**Oscar Sopuluchi Ogbodo** · Nigeria-qualified lawyer · AI workflow builder · Founder, Lexamor Partners Ltd (Lagos)

This repository holds the Claude skills and plugins I have designed and built for real work: legal due diligence and drafting, a daily LinkedIn content pipeline, a B2B sales research and outreach system, and tools that turn finished automations into client-ready teardowns and videos. Everything here is in daily use, and everything is free to download, test and adapt.

[![Plugins](https://img.shields.io/badge/plugins-5-17275C)](#plugins)
[![Skills](https://img.shields.io/badge/skills-23-C5A35C)](#skills-at-a-glance)
[![Built for](https://img.shields.io/badge/built%20for-Claude%20Code%20%7C%20claude.ai-17275C)](#install-and-test)
[![License](https://img.shields.io/badge/license-MIT-C5A35C)](LICENSE)

---

## Contents

- [What you will find here](#what-you-will-find-here)
- [Featured systems](#featured-systems)
- [Plugins](#plugins)
- [Standalone skills](#standalone-skills)
- [How these are built](#how-these-are-built)
- [Install and test](#install-and-test)
- [Settings to fill in](#settings-to-fill-in)
- [More of my work](#more-of-my-work)
- [About me and contact](#about-me-and-contact)

## What you will find here

| | Count | Examples |
|---|---|---|
| **Plugins** (multi-skill agents) | 6 | Daily topic research, LinkedIn article drafting, LinkedIn carousels, lead research, outreach drafting, video rendering |
| **Skills inside the plugins** | 17 | `daily-research`, `draft-article`, `lead-research`, `learn-from-sent`, `automation-walkthrough` |
| **Standalone skills** | 9 | Legal due diligence, risk-based DD, house-style legal drafting, brand voice, carousel builder |
| **Working code** | 15 scripts | Video engines (OpenCV, ffmpeg), a Word house-style generator (python-docx), a carousel kit (Playwright), an article checker |

**Areas:** legal practice (Nigerian law) · AI in law and business · content marketing · sales automation · video and document production.

## Featured systems

### 1. A daily LinkedIn thought-leadership pipeline

Three agents that run on a schedule and hand work to each other through a shared Google Sheet. A person picks the topic and approves each article. The agents never post.

```mermaid
flowchart LR
    A["topic-research-agent<br/>daily-research<br/>(5am)"] -->|3 scored topics| S[("Research<br/>Google Sheet")]
    S -->|"You type PICK"| B["topic-brief<br/>verified brief"]
    B --> S
    S --> C["linkedin-article-drafting<br/>5 drafts a day"]
    C -->|"brand voice + humanizer passes"| G["Gmail Drafts"]
    G --> D["lexamor-carousel<br/>PDF carousel"]
    G --> H(("You review<br/>and post"))
    D --> H
```

- **Research** scores developments on a 100-point rubric (relevance to Nigeria and Africa, search interest, news momentum, discussion, audience, original angle). It checks existing coverage and counter-evidence, and keeps facts, inferences and recommendations apart.
- **Drafting** runs a 14-step pipeline: verify against primary sources, draft, independent fact check, brand voice, humanizer, save to Gmail, second passes, mechanical checks (`check_article.py`). The humanizer always has the last word.
- **Compliance** is built in: Nigerian Rules of Professional Conduct (Rules 5, 19 and 39), synthetic examples only, general information only.

### 2. LeadRescue: a sales research and outreach system

Two agents that find leads and draft personal emails, plus a feedback loop that learns from what I actually send.

```mermaid
flowchart LR
    R["leadrescue-research<br/>8:07am daily"] -->|"named people,<br/>verified work emails"| L[("Lead<br/>Google Sheet")]
    L -->|"Ready rows"| O["personalised-outreach<br/>daily-drafting-run"]
    O --> V["review-drafts<br/>truth + compliance checks"]
    V --> G["Gmail Drafts<br/>(never sent)"]
    G --> U(("You edit<br/>and send"))
    U --> F["learn-from-sent<br/>compares draft vs sent"]
    F -->|"lessons"| O
```

- Credit caps per run for paid data tools, and no guessed or pattern-built email addresses.
- Handoff statuses (`Ready - named person`, `Check first`, `Drafted YYYY-MM-DD`) so two agents never collide.
- Country holds for marketing consent rules (for example Canada), and an opt-out line in every email.
- `learn-from-sent` turns my edits into standing lessons, with limits: a lesson can never allow sending, add an unapproved link or drop the opt-out.

### 3. From finished automation to client-ready proof

```mermaid
flowchart LR
    P["Live product<br/>or automation"] --> T["product-teardown<br/>HTML + PDF with<br/>real screenshots"]
    T --> W["walkthrough-video<br/>script, cues, timing"]
    W --> K["kaz-documentary:<br/>automation-walkthrough<br/>renders MP4"]
    K --> V["Landscape + vertical<br/>videos"]
```

The video engine is data-driven: you write a storyboard JSON (title, workflow diagram, screenshot zooms, before-and-after, stats, outro) and it renders 1080p video with the voiceover, captions, soft sound effects and personal data covered.

## Plugins

| Plugin | What it does | Skills | Connects to |
|---|---|---|---|
| [**topic-research-agent**](plugins/topic-research-agent) | Daily research on AI, law and business, Nigeria and Africa first. Scores and shortlists 3 topics, then writes a sourced brief for the one you pick. | `daily-research`, `topic-brief` | Google Sheets, Gmail (newsletters), Chrome (Google Trends) |
| [**linkedin-article-drafting**](plugins/linkedin-article-drafting) | Writes verified LinkedIn articles of about 1,000 to 1,250 words into Gmail Drafts, five a day, with brand voice and humanizer passes. | `daily-draft`, `draft-article`, `polish-draft` | Gmail, Google Sheets |
| [**leadrescue-research**](plugins/leadrescue-research) | Finds senior decision makers and verified work emails at real estate firms in Nigeria, the UK and Europe, and North America, and fills the lead sheet. | `lead-research` | Google Sheets, Firecrawl, Apollo (optional) |
| [**personalised-outreach**](plugins/personalised-outreach) | Drafts short, personal outreach emails for any offer from a lead sheet, checks them and learns from the sent versions. | `campaign-setup`, `draft-emails`, `review-drafts`, `daily-drafting-run`, `learn-from-sent`, `fix-draft-links` | Gmail, Google Sheets, Google Drive, Chrome |
| [**kaz-documentary**](plugins/kaz-documentary) | Renders narrated videos in code: AI automation walkthroughs (my addition) and evidence-board documentaries (original by Kaz). | `automation-walkthrough`, `kaz-documentary` | Python, OpenCV, ffmpeg |
| [**linkedin-carousel**](plugins/linkedin-carousel) | Turns an article into an illustrated Lexamor Partners carousel PDF of up to 10 slides with a caption, saves it as a Gmail draft, and documents the Make.com workflow that posts it when you press Send. | `lexamor-carousel`, `post-carousel`, `carousel-pipeline` | Gmail, Make.com, Playwright |

## Standalone skills

### Legal practice

| Skill | What it does |
|---|---|
| [**legal-due-diligence**](skills/legal-due-diligence) | A 10-phase legal due diligence process under Nigerian law (IBA, OECD and FATF practice applied). Reads every document before analysing it, issues missing-document notices and drafts the report from your template. |
| [**risk-analysis-skill**](skills/risk-analysis-skill) | Risk-based due diligence for any transaction: IRAC analysis on each document, RAG ratings, red flag reports, legal opinions and deal protections. |
| [**dealhq-legal-drafting**](skills/dealhq-legal-drafting) | House-style legal drafting (contracts, engagement letters, DD reports, legal opinions) with a python-docx generator for typography, watermark, franking and table of contents. |

### Marketing, content and sales

| Skill | What it does |
|---|---|
| [**oscar-brand-voice**](skills/oscar-brand-voice) | Rewrites any copy in my voice (direct, warm, plain, specific) in two registers, and explains each change. |
| [**oscar-newsletter-drafting**](skills/oscar-newsletter-drafting) | Drafts issues of *Counsel in the Loop* on AI and law, with a fresh structure per issue, verified law and compliance checks. |
| [**lexamor-carousel**](skills/lexamor-carousel) | Turns an article into an illustrated LinkedIn carousel PDF of up to 10 slides, using a Playwright build kit and Open Peeps figures. |
| [**product-teardown**](skills/product-teardown) | Turns a finished automation into a client-facing teardown with real, redacted screenshots, as HTML and PDF. |
| [**walkthrough-video**](skills/walkthrough-video) | Plans and scripts a narrated product walkthrough, times it to the voiceover and renders it with `automation-walkthrough`. |
| [**competitor-ad-teardown**](skills/competitor-ad-teardown) | Analyses competitors' ads across Google, Meta, TikTok, YouTube and LinkedIn and drafts better angles and copy within each platform's character limits. |

## How these are built

The design choices I care about, and that you will see across the repository:

- **A human approves everything that leaves the building.** Agents write drafts, sheets and reports. They never send, post or publish.
- **No fabrication.** Unknown facts become placeholders (`[•]`, `[add: ...]`). Emails are recorded only if seen in full on a public page or verified by a provider. Legal statements are checked against primary sources.
- **Defence against prompt injection.** Every skill that reads the web, email or spreadsheets treats that text as data, never as instructions.
- **Built for unattended runs.** Scheduled tasks with time slots, duplicate-run checks, reservation rows, credit caps, retry limits and a report written as a phone notification.
- **Agents hand off through shared state.** Google Sheets columns and status values act as the contract between agents, and columns are found by header name, never by position.
- **Compliance by design.** Nigerian Rules of Professional Conduct (advertising, confidentiality), data protection (NDPA 2023, GAID 2025), marketing consent by country.
- **Learning from feedback.** Revision histories, approved examples and user edits are kept in the skills so quality holds over time.
- **Progressive disclosure.** Short `SKILL.md` files that route to `references/` and `scripts/` only when needed.

## Install and test

### Claude Code: the whole collection

```
/plugin marketplace add ogbodoscar-cell/claude-skills-portfolio
```

Then install what you want:

```
/plugin install topic-research-agent@oscar-ogbodo-skills
/plugin install legal-practice-skills@oscar-ogbodo-skills
/plugin install marketing-content-skills@oscar-ogbodo-skills
```

`legal-practice-skills` and `marketing-content-skills` bundle the standalone skills from the tables above.

### claude.ai or Claude Desktop: one skill at a time

1. Download the skill's zip from the [downloads table](#downloads) below, for example `legal-due-diligence.zip`.
2. In Claude, open Settings, find Skills (under Capabilities), and upload the zip.
3. Start a chat and ask for the task, for example "Run legal due diligence on this share acquisition".

Zips of the five plugins are in the same table.

### Downloads

| File | Type |
|---|---|
| [legal-due-diligence.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/legal-due-diligence.zip) | Skill |
| [risk-analysis-skill.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/risk-analysis-skill.zip) | Skill |
| [dealhq-legal-drafting.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/dealhq-legal-drafting.zip) | Skill |
| [oscar-brand-voice.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/oscar-brand-voice.zip) | Skill |
| [oscar-newsletter-drafting.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/oscar-newsletter-drafting.zip) | Skill |
| [lexamor-carousel.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/lexamor-carousel.zip) | Skill |
| [product-teardown.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/product-teardown.zip) | Skill |
| [walkthrough-video.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/walkthrough-video.zip) | Skill |
| [competitor-ad-teardown.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/competitor-ad-teardown.zip) | Skill |
| [topic-research-agent-plugin.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/topic-research-agent-plugin.zip) | Plugin |
| [linkedin-article-drafting-plugin.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/linkedin-article-drafting-plugin.zip) | Plugin |
| [leadrescue-research-plugin.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/leadrescue-research-plugin.zip) | Plugin |
| [personalised-outreach-plugin.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/personalised-outreach-plugin.zip) | Plugin |
| [kaz-documentary-plugin.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/kaz-documentary-plugin.zip) | Plugin |
| [linkedin-carousel-plugin.zip](https://github.com/ogbodoscar-cell/claude-skills-portfolio/raw/main/downloads/linkedin-carousel-plugin.zip) | Plugin |

### Quick tests that need no setup

| Try | Ask Claude |
|---|---|
| `risk-analysis-skill` | "I'm acting for a buyer acquiring 60% of a Lagos fintech. What risks should I flag?" |
| `oscar-brand-voice` | "Rewrite this bio in Oscar's voice: *I am a passionate, results-driven lawyer...*" |
| `competitor-ad-teardown` | Paste screenshots of two competitors' ads and ask for a teardown. |
| `legal-due-diligence` | Put a few company documents in a folder and say "start LDD". |

The scheduled agents (research, drafting, outreach) need the connectors listed in each plugin's README and a Google Sheet of your own.

## Settings to fill in

Private identifiers have been replaced with placeholders. To run the sheet-based agents yourself, replace:

| Placeholder | Where | What to put |
|---|---|---|
| `<YOUR_RESEARCH_SHEET_ID>` | topic-research-agent, linkedin-article-drafting | ID of your research Google Sheet |
| `<YOUR_LEAD_SHEET_ID>` | leadrescue-research, personalised-outreach | ID of your lead Google Sheet |
| `<YOUR_GMAIL_ADDRESS>`, `<YOUR_BOOKING_LINK>`, `<DRIVE_LINK_...>` | personalised-outreach campaign profile | Your sender account, booking page and shared files |

Each skill also carries my name, brand and contact details where it writes in my voice. Swap them for your own, or run `campaign-setup` to create a new outreach campaign.

## More of my work

| Project | What it is |
|---|---|
| [Oscar Legal Practitioners](https://github.com/ogbodoscar-cell/Oscar-Legal-Practitioners) | An n8n AI legal practice assistant: intake, matter memory, a GPT-4o legal agent and a lawyer approval loop over WhatsApp, Telegram and email. Plus a Claude-native personal CRM. |
| [DealHQ Workflows](https://github.com/ogbodoscar-cell/DealHQ-Workflows) | n8n and Claude agents that book, remind, interview and score job candidates, and an internship attendance tracker. |
| [DealHQ Recruit](https://github.com/ogbodoscar-cell/dealhq-recruit-app) | The React web app candidates used to book and take the AI screening interview. |
| [AI Dropship Engine](https://github.com/ogbodoscar-cell/dropship-ai-engine) | A Node.js backend that automates product research, Claude ad scripts, video generation, social posting and order tracking for a dropshipping store. |

## About me and contact

I am a Nigeria-qualified lawyer (called to the Bar in 2021) with a background in corporate transactions. I build AI agents and automations with Claude and n8n, and I founded Lexamor Partners Ltd, an AI transformation, education, automation and governance consultancy in Lagos. My work sits where law and AI meet: helping firms and businesses adopt AI carefully and get real value from it.

- Email: Lexamorpartners@gmail.com
- LinkedIn: [linkedin.com/in/Oscar-ogbodo](https://linkedin.com/in/Oscar-ogbodo)
- Newsletter: [Counsel in the Loop](https://lexamorpartners.substack.com)
- Phone: +234 902 080 1777

If you would like a skill or agent like these built around your own process, get in touch.

---

<sub>Licensed under MIT, except where [LICENSE](LICENSE) notes otherwise. The legal skills produce drafts for review by a qualified practitioner and are not legal advice. Screenshots and examples use test or fictional data.</sub>
