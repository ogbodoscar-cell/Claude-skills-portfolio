---
name: lead-research
description: This skill should be used when the user asks to "run the lead research", "research my leads", "run the LeadRescue research agent", "fill the lead sheet", "find work emails for these real estate companies", "add new real estate leads", "enrich the LeadRescue sheet", or to set up or change the daily LeadRescue research task.
---

# LeadRescue lead research

Research real estate businesses and keep the lead sheet up to date. Do research and sheet updates only. Never send, draft or schedule any email or message.

## Settings

Treat a value the user gives in chat as overriding these.

| Setting | Value |
|---|---|
| Spreadsheet ID | `<YOUR_LEAD_SHEET_ID>` ("LeadRescue Leads - Real Estate Pilot") |
| Tab | Untitled |
| Companies per run, existing and new together | 30 at most |
| Attempts per row | 3 at most |
| Retries per run | 5 at most |
| Firecrawl credits per run | 80 at most |
| Apollo credits per run | 0 (not approved) |
| Daily start | 8:07 a.m. Africa/Lagos, so results are in by 9 |

## Read first

- `references/sheet-and-handoff.md`: columns, statuses and the handoff to the drafting agent.
- `references/research-rules.md`: who to target, which tools to use, accuracy rules.
- `references/offer.md`: what LeadRescue does and how to write the rationale.

## Run

1. Open the sheet with the Google Sheets connector. If it cannot be read or written, stop and say exactly what failed. Never create another spreadsheet.
2. Read the whole tab and the header row, every run. Find columns by header name, not position.
3. Choose at most 30 companies, in this order:
   a. Existing rows never researched (Research attempts empty or 0), including rows added by hand, top to bottom.
   b. Up to 5 retries: rows with a gap and 1 or 2 attempts, fewest attempts first, then oldest Last researched.
   c. New leads for whatever is left of the 30. If a and b use all 30, add none.
4. Research each company following `references/research-rules.md`.
5. Before writing a row, check its company name still matches, in case the sheet was edited during the run.
6. Write results, then set the handoff value for each row as `references/sheet-and-handoff.md` describes.
7. Read back what was written.
8. Report in the format below.

A gap is an empty Name, Job title, Company, Country, Website, Work email or rationale cell, or no named person's email (a general or role inbox still counts as a gap). Never work a row whose Research status is "Complete" or starts with "Closed", one already at 3 attempts, or one whose handoff starts with "Drafted", "Sent", "Do not contact" or "Skip".

## Existing rows

Study the rationale column first and use it to guide the research. Verify it and sharpen it with what is found, keeping facts that still hold. Otherwise do not overwrite what is already entered. One exception: when a named decision maker's work email is found, replace a general or role inbox, update Name, Job title and Email type to match that person, and note the old address in Evidence and sources.

## New leads

Real estate agencies, brokerages, developers and property managers, split about equally between Nigeria, UK or Europe, and USA or Canada. One row per company. Check each candidate against all rows by company name and website domain. Prefer businesses that show enquiry volume (several developments, offices or listings, enquiry forms, inspection bookings) and publish their staff. Append below the last used row, adding grid rows if needed. New rows start at 1 attempt. Quality before number: add fewer and say so if not enough qualify.

## Report

Lead with one line: "Ready for drafting: N newly ready (X named people, Y company inboxes); Z need your check."
Then give: companies researched, existing rows worked, new leads added, named-person emails found, company inboxes only, rows with no email, rows closed after 3 tries, rows still never researched, Firecrawl credits used, Apollo credits used, and any problem, including a missing connector. Give true counts, including when the run stopped early. If a connector or credits were unavailable, say so at the very top.

## Scheduling

If asked to run this daily, use the scheduled-task tool with the start time in Settings and push notifications on. Each firing starts fresh and may not have this plugin, so write the task prompt to contain the full rules from this file and its references. Attach the Google Sheets and Firecrawl connectors, then check that the saved task lists both. Look for an existing LeadRescue research task first and update it instead of adding a second one.
