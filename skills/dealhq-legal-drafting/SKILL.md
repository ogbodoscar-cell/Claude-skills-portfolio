---
name: dealhq-legal-drafting
description: >-
  Draft legal documents in DealHQ Partners' house style — contracts and
  agreements, letters of engagement, legal due diligence reports, legal
  opinions, reliance letters and other legal writing under Nigerian law.
  Use this skill whenever the user asks to draft, prepare, review, reformat
  or brand any legal document, letter, report or opinion, whenever DealHQ
  Partners (or "DealHQ") is mentioned, or whenever a document must follow
  the firm's template, formatting, franking, watermark or Candara branding,
  even if the user does not say "DealHQ style" explicitly.
---

# DealHQ Partners Legal Drafting

This skill produces legal documents in the house style of DealHQ Partners, a Lagos-based transaction advisory law firm. Every output must be identifiable as a DealHQ document: Candara typography, copper (#BF957F) branding, franked cover pages, the firm's numbering conventions, and its precise, specific drafting language under Nigerian law.

## Workflow

1. **Identify the document type** and read the matching reference file (see routing table). Always read `references/house-style.md` first — it governs every document.
2. **Ask for or locate templates.** Before drafting, ask the user whether there is a template or precedent for the specific document; if the user's folder contains one, read it and follow it. Templates supplied by the user prevail over this skill's structure notes where they conflict. The templates known to this skill are not exhaustive.
3. **Gather the transaction facts**: parties (full names, RC numbers, registered addresses, roles), the transaction, amounts in figures and words, dates, governing documents. Where a fact is unknown, use the placeholder `[•]` — never invent names, numbers, dates or commercial terms.
4. **Draft** following the type-specific reference file and the language rules in `references/house-style.md` (section 8). Key rules that apply to everything: one idea per paragraph; no bullet dots (use (a), (b), (c) or (i), (ii), (iii)); no em dashes; full names, no abbreviations; refer to documents by their exact name, parties, designations and date; no conclusive legal recommendations without stating the legal and factual basis.
5. **Produce the .docx** using the docx skill together with `scripts/dealhq_docx.py`, which encodes the house formatting (fonts, margins, header/footer, watermark, franking, TOC field). Import its helpers rather than re-implementing formatting.
6. **Verify before delivery** (see checklist below).

## Routing table

| Request involves | Read |
|---|---|
| Any DealHQ document (always) | `references/house-style.md` |
| Agreement, contract, agency/dealer/facility/transaction document | `references/contracts.md` |
| Letter of engagement, LOE, fee proposal, work scope letter | `references/engagement-letters.md` |
| Due diligence report, LDD, red flag report, target review | `references/due-diligence-reports.md` |
| Legal opinion, solicitor's opinion, reliance letter | `references/legal-opinions.md` |

For document types not listed (board resolutions, programme memoranda, ordinary letters), apply `references/house-style.md` plus the nearest analogue, and tell the user which analogue was used.

## Non-negotiable house rules (summary)

These come from the firm's drafting standards document; the full detail is in `references/house-style.md`:

1. Candara font; body 11 pt justified; cover party names 12–14 pt; firm address 9 pt; 1-inch margins.
2. Cover page: double-spaced, no page number, no watermark; header states document name, version and date; franking (DealHQ logo + address) right-aligned on the last line.
3. All other pages numbered; drafts watermarked in #BF957F; execution versions never watermarked.
4. Documents over 10 pages: dynamic table of contents, capitalised and bold, limited to main headers, references and schedules.
5. Schedules attached, listed in the TOC, each starting on a new page; annexures for reference only.
6. Numbering: 1 / 2.1 / 2.3.A / 2.3.(A)(I) / 2.3.(A)(I)(a); main headings capitalised and bold; never bullet dots.
7. Clean versions only to clients or counterparties — no tracked changes, comments or markups; version control belongs to the document owner.
8. Write for a reader who has never heard of the transaction; the document must stand on its own for years.

## Brand assets

- `assets/dealhq-logo.png` — the firm logo (copper quill, DEAL HQ / PARTNERS wordmark) for cover pages, franking and letterheads.
- `assets/dealhq-firm-signature.png` — the firm's handwritten signature mark. Use only on final, firm-approved versions (e.g., signing a legal opinion "DealHQ Partners") and only when the user expressly confirms the document is authorised for signature; drafts must not carry it.

## Verification checklist (run before delivering any document)

- Font is Candara throughout, including headers, footers and tables.
- Cover page: franking present and right-aligned; no page number; header carries name, version, date.
- Watermark present on drafts (not the cover), absent on execution versions.
- TOC present and dynamic if over 10 pages; schedules each start a new page.
- No bullet dots, no em dashes, no undefined abbreviations, no invented facts; every unknown is `[•]`.
- Every referenced document named in full with parties, designations and date.
- Recommendations, if any, state their legal and factual basis.
- Professional-responsibility note: outputs are drafts for review by a legal practitioner of DealHQ Partners before issue; they are not legal advice to third parties.
