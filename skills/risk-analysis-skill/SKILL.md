---
name: risk-analysis-skill
description: >
  Risk-Based Due Diligence (RBDD) framework modelled on Tier 1 international law firm methodology
  (Clifford Chance, Skadden, Freshfields etc.). Use whenever a legal professional needs to:
  conduct DD on any transaction (M&A, PE, real estate, debt finance, JVs, IPOs, restructurings);
  assess and classify legal/regulatory risk; advise clients on transaction risk and deal
  protections; draft red flag reports, full DD reports, or legal opinions; identify deal-breakers;
  negotiate warranties, indemnities, and conditions precedent. Trigger even for informal phrasing:
  "what risks should I flag", "help me advise my client", "what should I look out for in this
  deal", "help me write a DD report", "due diligence". Always use this skill for legal risk
  analysis and transaction advice.
---

# Risk-Based Due Diligence (RBDD) Framework
## For Senior Associates at Tier 1 International Law Firms

---

## OVERVIEW

This skill guides you through a complete RBDD engagement — from initial transaction orientation
through to client advice and report output. It mirrors the methodology used by Tier 1 firms
globally, adapted to transaction type and jurisdiction.

**Core principle:** Due diligence is not document review. It is risk identification, risk
assessment, and structured advice. Every action in this skill serves that purpose.

---

## PHASE 1: TRANSACTION ORIENTATION

Before reviewing any document, answer the following. These shape every subsequent step.

### Orientation Checklist

| Question | Purpose |
|---|---|
| What is the transaction structure? (asset deal / share deal / merger) | Determines liability exposure and what transfers |
| What side is the client on? (buy-side / sell-side / lender) | Shapes the DD posture and output format |
| What is the deal value? | Sets materiality thresholds |
| What is the sector / industry? | Activates sector-specific regulatory workstreams |
| What jurisdiction(s) are involved? | Determines applicable law and filing requirements |
| What is the timeline to signing / closing? | Sets depth and pace of review |
| What does the client specifically care about? | Directs focus of analysis |

### Scope Memorandum
Always document scope in writing before commencing. Confirm:
- Workstreams in scope (see Phase 2)
- Materiality threshold (e.g. flag all contracts above $X, litigation above $Y)
- Depth: full DD or red flag only?
- Reliance: who can rely on the report? (client only / lenders / board)
- Governing law for any opinions


---

## PHASE 2: RISK UNIVERSE AND WORKSTREAMS

### Standard Workstreams

| Workstream | Key Focus Areas |
|---|---|
| **Corporate & Governance** | Cap table, board authority, constitutional docs, shareholder rights |
| **Commercial Contracts** | Key contracts, change of control clauses, termination rights, exclusivity |
| **Employment & Benefits** | Key person dependency, unpaid entitlements, union/CBA agreements |
| **IP & Technology** | Ownership, licensing, open source contamination, data/privacy |
| **Real Estate** | Title, leases, encumbrances, planning permissions |
| **Litigation & Disputes** | Pending/threatened claims, regulatory investigations, arbitrations |
| **Regulatory & Compliance** | Licenses, AML/KYC, sanctions, sector-specific approvals |
| **Environmental / ESG** | Contamination, permit breaches, ESG exposure |
| **Finance & Tax** | Tax structure, hidden liabilities, off-balance-sheet items, debt instruments |
| **Data Protection** | GDPR/data law compliance, breach history, data flows |

Not every workstream applies to every deal. Select based on transaction type. See
`references/transaction-types.md` for workstream selection by deal type.

### Risk Tiering Matrix

Place every identified risk into this matrix:

```
         HIGH LIKELIHOOD
              │
    ┌─────────┼─────────┐
    │  MANAGE │CRITICAL │
    │         │         │
LOW ├─────────┼─────────┤ HIGH
IMPACT       │         │ IMPACT
    │ ACCEPT  │ MONITOR │
    │         │         │
    └─────────┼─────────┘
              │
         LOW LIKELIHOOD
```

| Tier | Description | Required Action |
|---|---|---|
| **CRITICAL** | High Impact + High Likelihood | Red flag immediately. May be deal-breaker. Escalate to partner. |
| **MANAGE** | Low Impact + High Likelihood | Recommend contractual protections (warranties, indemnities, price chip) |
| **MONITOR** | High Impact + Low Likelihood | Disclose in full report. Recommend specific indemnity or escrow. |
| **ACCEPT** | Low Impact + Low Likelihood | Note in full report. No specific action needed. |


---

## PHASE 3: DOCUMENT REVIEW METHODOLOGY

### Document Request List (DRL)
Issue a structured DRL on Day 1, organized by workstream. Never wait for the counterparty
to self-select documents. Chase on Day 3; escalate to partner if no substantive response by Day 5.

**Core DRL items (Corporate M&A — adapt by transaction type):**
- Certificate of incorporation and all amendments
- Memorandum & Articles of Association (current)
- Register of Members (certified, current)
- Board and shareholder minutes (3 years)
- Shareholders' agreement and all amendments
- Drag/tag/pre-emption rights documentation
- Top 10 customer contracts by revenue
- Top 10 supplier contracts by expenditure
- All contracts with change of control provisions
- All exclusivity, non-compete, or NDA agreements
- Employment contracts for key personnel
- IP ownership and licensing agreements
- Litigation schedule (pending and threatened)
- Regulatory licenses and correspondence
- Tax returns and assessments (3 years)

### Applying IRAC to Every Material Document

For every document that carries risk, apply the IRAC method:

1. **Issue** — What specific risk does this document implicate?
2. **Rule** — What does the law / contract / regulation require?
3. **Analysis** — What does the document actually say? Where is the gap between rule and reality?
4. **Conclusion** — Risk level (RAG rating)? Recommended action?

**IRAC Worked Example — Change of Control:**

> *Contract clause: "Either party may terminate immediately upon written notice if a Change
> of Control occurs in relation to the other party."*

| IRAC Step | Application |
|---|---|
| **Issue** | Does this acquisition trigger termination of a key revenue contract? |
| **Rule** | Contract defines "Change of Control" to include any transfer of majority ownership |
| **Analysis** | The proposed acquisition constitutes a Change of Control. Customer represents 35% of revenue. Counterparty has unilateral, immediate termination right. No consent mechanism or cure period exists. |
| **Conclusion** | 🔴 CRITICAL. Obtain consent/waiver pre-signing, or negotiate specific indemnity, or reprice deal to reflect contingent revenue loss. Escalate to partner immediately. |


---

## PHASE 4: RAG RATING SYSTEM

Apply a RAG rating to every risk finding.

| Rating | Label | Meaning | Required Action |
|---|---|---|---|
| 🔴 | **RED** | Critical risk. Deal-breaker or major post-closing liability exposure | Notify client immediately. Must resolve before closing. |
| 🟡 | **AMBER** | Significant risk. Manageable with contractual protection | Include specific warranty/indemnity in SPA. May affect pricing. |
| 🟢 | **GREEN** | Minor or no risk. Standard/acceptable position | Note in full report. No specific action. |


---

## PHASE 5: REPORT OUTPUT

### A. Red Flag Report Structure
*(For client board / senior management. Max 15 pages. Commercial language. Every flag has an action.)*

```
1. EXECUTIVE SUMMARY (1 page)
   - Transaction overview
   - Overall risk assessment (one clear sentence)
   - Headline recommendation

2. CRITICAL ISSUES — RED FLAGS 🔴
   For each issue:
   - Issue title
   - Description of risk (plain commercial language)
   - Commercial impact (quantify where possible)
   - Recommended action

3. SIGNIFICANT ISSUES — AMBER FLAGS 🟡
   Same structure as above

4. RECOMMENDED DEAL PROTECTIONS
   - Specific warranties to require
   - Specific indemnities to negotiate
   - Conditions precedent to include

5. SCOPE AND LIMITATIONS
   - What was reviewed / what was not
   - Reliance statement (who may rely on this report)
   - Qualifications and assumptions
```

### B. Full Due Diligence Report Structure
*(For legal/finance teams. Exhaustive. Organized by workstream.)*

```
1. Transaction Overview and Scope
2. Executive Summary (cross-workstream risk summary with RAG table)
3. Workstream Reports (one section per workstream):
   - Documents reviewed
   - Key findings
   - RAG-rated risk items with IRAC analysis
   - Recommended protections
4. Outstanding Items / Information Gaps
5. Scope and Limitations
```

### C. Legal Opinion Structure

```
1. Facts Assumed
   (State all facts your opinion relies on — protects you if facts change)

2. Question(s) Presented
   (Precisely frame the legal question)

3. Summary of Opinion
   (Give your bottom line FIRST — partners and clients read this first)

4. Detailed Analysis
   (Work through law + facts using IRAC at each sub-issue)

5. Qualifications and Assumptions
   (What you have not verified; what could change the opinion; jurisdictional limits)

6. Conclusion
   (Restate position clearly and without ambiguity)
```

**Opinion writing rule:** Never hedge every sentence. Qualify where legally necessary,
but own your conclusion. An opinion full of "it may be argued" is useless to a client
making a half-billion-dollar decision.


---

## PHASE 6: CLIENT ADVICE FRAMEWORK

Structure every client advisory conversation around three questions:

**Q1: What is the risk?**
Describe it clearly and commercially — without legal jargon.

**Q2: What happens if the risk materializes?**
Quantify it. "This could result in loss of the target's largest customer contract,
representing $X in annual revenue" is exponentially more useful than "this is a
significant risk."

**Q3: What are the options?**

| Option | Mechanism | Trade-Off |
|---|---|---|
| Walk away | Terminate negotiations | Safest. Deal dies. |
| Negotiate protection | Specific indemnity / price chip | Allocates risk to seller |
| Obtain third-party consent | Waiver/consent from counterparty | Best outcome; time-sensitive |
| Accept the risk | Proceed without specific protection | Only if risk is genuinely immaterial |

**Your role:** Not to decide. To ensure the client understands exactly what they
are deciding and what it costs them if they decide wrong.


---

## MASTER CHECKLIST: FIVE QUESTIONS FOR EVERY DOCUMENT

```
1. WHO owns / controls what is being transferred?
2. WHAT rights and obligations come with it?
3. WHAT could go wrong after the deal closes?
4. WHO bears that risk under the current documents?
5. WHAT do we need to change to protect our client?
```

If you can answer all five, you are performing due diligence. If you cannot, you need
more information — raise a query in the data room or flag an information gap in your report.


---

## RBDD WORKFLOW SUMMARY

```
ORIENT → SCOPE → RISK MAP → ISSUE DRL
                                 ↓
                           REVIEW DOCS
                           (IRAC method)
                                 ↓
                        RAG RATE EACH RISK
                                 ↓
               RED FLAG REPORT ←→ FULL DD REPORT
                                 ↓
                          ADVISE CLIENT
                    (Risk / Consequence / Options)
                                 ↓
               FEED INTO SPA / DEAL DOCUMENTS
               (Warranties, Indemnities, CPs, MACs)
```


---

## REFERENCE FILES

- `references/transaction-types.md` — Workstream selection and emphasis by deal type
  (M&A, PE, real estate, leveraged finance, IPO, JV, restructuring)
- `references/sample-drl.md` — Full Document Request List template by workstream
- `references/warranties-indemnities.md` — Common protective provisions by risk type
