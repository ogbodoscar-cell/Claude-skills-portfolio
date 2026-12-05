---
name: "product-teardown"
description: "Use to turn a finished product or automation into a client-facing teardown with real screenshots, editable HTML and PDF, for marketing it to business owners."
---

# Product teardown

**Single goal:** a document that lets a business owner understand a product we built, see how it works and what it can do for them, and get in touch.

The reader is usually not technical. Write in plain, specific language with practical examples. Work in small steps, keep a task list, and stop at the approval points, because rework after screenshots and layout is expensive.

## 1. Learn the product before asking anything

Read what already exists: project docs, past chats, saved preferences, and the live system through connectors or the browser (read only). Then write a short inventory:

- every step the product automates, in order
- tools used and what each does
- what people still do by hand
- what is planned but not built
- how it runs today (schedule, on demand or instant), limits and known faults

Every claim in the teardown must trace to this inventory. Check settings in the live system; a description of the design is not proof of how it is set now.

## 2. Ask, with options

Use AskUserQuestion (up to four questions per round), recommended option first. Skip anything already answered and say what you assumed.

**Round A: use case**
- Reader: a specific industry owner / any business owner / a named client
- Use: send to prospects / newsletter or web post / leave-behind for a meeting or demo
- Offer: done-for-you service (assess the process, improve it, apply and embed the system) / product sale / demo only
- One worked example to follow through the document: suggest a made-up customer with realistic details

**Round B: editing and presentation**
- Length: short (about 4 pages) / standard (8 to 10) / detailed (about 15)
- Sections: all of the core five below / a selection / extra ones (FAQ, setup, data protection)
- Format: editable HTML first, PDF after approval / both now / Markdown for a newsletter platform
- Style: Lexamor navy #17275C and gold #C5A35C / client's brand colours / neutral

**Round C: proof and contact**
- Evidence: product walkthrough only / add sourced third-party research / real client results (only if the user supplies them)
- Pricing: leave out / state it / "on request"
- Contact block: confirm email, website, LinkedIn and phone. For Lexamor, offer Lexamorpartners@gmail.com, lexamorpartners.substack.com, linkedin.com/in/Oscar-ogbodo and +234 902 080 1777
- Words to avoid or prefer for this audience

## 3. Draft the text first (Markdown)

Core five sections:

1. **Problem:** how opportunities or time are lost today, in the reader's daily terms.
2. **Solution:** all the benefits and the exact steps automated, numbered, plus what stays with people.
3. **Technology:** the user journey step by step with the worked example, and how the parts connect (table of tools, flow diagram).
4. **Business value:** specific and practical (sales, relationships, capturing demand, campaign follow-up, admin time, visibility) and how the owner can measure it. No generic claims.
5. **Opportunity:** the same case before and after, labelled as an illustration.

Also include:
- Near the start: the system can be shaped to the company's process. If the process or culture is not working, software alone will not fix it: improve the process, agree one that fits, then apply the system.
- What is planned, clearly marked as not yet built.
- How to start using it, a data protection note suited to the law where the reader operates, and a clear call to action.

Place a note wherever a picture belongs: figure number, file name, what to show, caption. Give the draft to the user and wait for edits.

Honesty rules: no invented testimonials, results or figures; no guaranteed sales; say if it is an MVP. If it is marketed as a legal practice's service, flag advertising rules for the user to check.

Wording: avoid words the reader could misread. In particular, do not use "agent" alone for a human, since it sounds like an AI; use the person's role (sales agent, realtor, marketer).

## 4. Prepare demo data

Ask permission before changing the live system, adding records, running workflows or sending messages. Say what it will cost in credits and who will receive emails.

Use 10 to 15 made-up records covering the important cases (priorities, stages, missing information, no consent, unassigned). Run the workflows so that emails, statuses and charts exist. Check outputs against the product's own rules and report any that are wrong instead of hiding them. Record what test data was left behind.

## 5. Capture screenshots

Use Claude in Chrome on the user's signed-in session and do not save changes while viewing a builder or editor. If it is unavailable, ask the user for screenshots using the figure list.

- Typical set: entry form, each workflow canvas, key rules, records, each notification, status changes, each dashboard page.
- Save each capture to disk, crop tight with PIL, and name it `fig-NN-name.png`.
- Move the pointer away first; remove it if it still shows.
- Cover email addresses, phone numbers, account and connection names and other personal data with a solid box, in every copy.
- Zoom in or split wide screens so text is readable on an A4 page.
- Open every image and look at it before using it. Note visible typos or layout faults and offer to fix them and retake.

Draw overview diagrams, flowcharts and concept mock-ups in HTML and render them with Playwright. Stamp anything unbuilt "CONCEPT: NOT YET BUILT".

## 6. Build the document

- Editable version: `index.html` plus an `images/` folder, zipped.
- Single-file HTML with images embedded.
- One consistent style for headings, tables and captions. Keep scoring rules and similar logic as compact tables like the others, not large graphics.
- Replace figure notes with the images and captions, and state that screenshots use test data.
- PDF (when chosen): A4 with page numbers; keep figures, tables and their lead-in lines together.

## 7. Check before delivery

- All approved text is present (compare by script) and no figure notes remain.
- Render every page as an image and look at it.
- Search text and inspect images for unredacted personal data.
- List the links and ask the user to click each one.
- Re-check claims against the live system, especially schedules and which inputs are connected.

Send the files with a short list of anything to fix before publishing. Do not publish online or send to anyone unless asked. In a project, save the text source and a notes file (what was delivered, choices made, open items).