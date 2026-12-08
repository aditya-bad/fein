# Gemini web-app pack #2 — Black Box (BBOX) second opinion, DEEP RESEARCH mode (web sources allowed)

> **09-Dec-2026 RESULT: STALLED 3 times in Deep Research.** Gemini diagnosed (plausibly) that NSE archive URLs block/tarpit its crawler, and the
> "base the report on D1-D5" rule made the planner retry forever. **Rule for future Deep Research packs: never anchor on nsearchives/nseindia URLs;
> use BSE / company-website / screener document links, and let it fall back.** For BBOX, use pack #1 (normal chat, PDFs attached from the phone).

Mode: Deep Research (top model if selectable). Not blind in the strict sense (it reads the web) but told to avoid github.com / "FEIN".
Compare with pack #1 (normal chat, documents only) and agy `second-opinion-bbox-2026-12`.

**v2 (08-Dec, user request: same sources and sections as pack #1):** core sources D1-D5 = the same 5 NSE PDFs as pack #1, cited by page;
web extras allowed only as [EXTRA]/[NEWS]. The v2 prompt is the one to use; v1 kept below for the record.

v1 prompt (superseded):

```text
Act as a skeptical long-term investor researching Black Box Ltd (NSE: BBOX, BSE: 500463), an Indian-listed IT services and digital-infrastructure company with large overseas operations. Share price Rs 1,046.65 at the NSE close of 07-Dec-2026 (market cap about Rs 18,600 cr). Base rate: about 21% of Indian small/mid caps of this size triple within 5 years; start from that number and move it only for reasons you can cite.

SOURCES: Prefer primary sources: the company's annual reports, quarterly results, investor presentations and earnings-call transcripts (company website, nseindia.com, bseindia.com), credit-rating rationales (CRISIL etc.), SEBI/NCLT orders, and US/overseas filings of its subsidiaries. Use news and analyst pieces only for facts you cannot find in a primary source, and label them. Do NOT use any source on github.com or any page that mentions "FEIN". Do not use broker target prices or "buy/sell" recommendations as evidence. Cite a URL (and page/section where possible) for EVERY factual claim; write "not found" instead of guessing.

Write a report with these sections:
(1) The 5 most important facts about this business (incl. revenue/profit by region, the history of its overseas business and any past restructuring or losses).
(2) The 3 biggest risks.
(3) What would have to be true for the stock to triple in 5 years (from Rs 1,046.65), and your probability of that (0-100%) next to the 21% base rate, with the reasons for any move away from it. Show the arithmetic (required earnings, exit multiple).
(4) RED-FLAG SWEEP - for each item give a finding with its source or "nothing found (searched: ...)": (a) one-off items inside operating profit; (b) accounting-policy or estimate changes; (c) contradictions between sources (e.g. annual report vs call guidance vs presentations) - flag with both sources, do not judge; (d) cash conversion: operating cash flow vs profit, receivables, any factoring; (e) management pay and ESOPs; (f) related-party flows with the promoter group (Essar group entities): loans, guarantees, payments, and whether they round-trip; (g) overseas subsidiaries: share of revenue/profit, auditors, goodwill and deferred tax on past losses; (h) contingent liabilities, litigation, tax disputes; (i) promoter holding, pledges, share sales/purchases in the last 3 years; (j) auditor remarks (qualifications, emphasis of matter, CARO, audit trail); (k) regulatory or exchange actions, insider-trading code violations, rating actions.
(5) PROMISE CHECK: measurable targets management gave in the last 3 years (revenue, margin, order book, debt, deal wins) and whether they were met, missed or not yet due - quote both the promise and the outcome with dates.
(6) The 3 questions you would ask management.
(7) A table of every number you cite: claim | value | unit | period | source URL.
At the very top, state the model and mode you ran with.
```

## v2 prompt (use this one)
```text
Act as a skeptical long-term investor. Research Black Box Ltd (NSE: BBOX, BSE: 500463), an Indian IT services and digital-infrastructure company with large overseas operations. Share price Rs 1,046.65 at the NSE close of 07-Dec-2026 (market cap about Rs 18,600 cr). Base rate: about 21% of Indian small/mid caps of this size triple within 5 years; start from that number and move it only for reasons you can cite.

CORE SOURCES - read these 5 public NSE documents first and base the report on them; cite document + page number for every claim taken from them:
[D1] Annual report FY2025-26: https://nsearchives.nseindia.in/annual_reports/AR_30571_BBOX_2025_2026_A_17394158_24082026210925.pdf
[D2] Earnings-call transcript Q2 FY27 (19-Nov-2026): https://nsearchives.nseindia.in/corporate/BBOX_19112026130254_SE_Transcript_Q2FY27.pdf
[D3] Earnings-call transcript Q1 FY27 (20-Aug-2026): https://nsearchives.nseindia.in/corporate/BBOX_20082026205218_SE_Transcript_Q1FY27.pdf
[D4] Earnings-call transcript Q4 FY26 (07-Jun-2026): https://nsearchives.nseindia.in/corporate/BBOX_07062026165139_SE_Transcript_Signed.pdf
[D5] Earnings-call transcript Q3 FY26 (19-Feb-2026): https://nsearchives.nseindia.in/corporate/BBOX_19022026204907_SE_Intimation_Transcript_Q3FY26.pdf
If you cannot open one of these, say so at the top and list which ones you could read.

EXTRA SOURCES (allowed, but kept separate): other primary sources only - older annual reports and transcripts, results and investor presentations on nseindia.com / bseindia.com / the company website, credit-rating rationales (CRISIL), SEBI/NCLT orders, filings of overseas subsidiaries. Mark every claim from them as [EXTRA] with its URL. News only if no primary source exists, marked [NEWS]. Do NOT use github.com or any page that mentions "FEIN". Do not use broker target prices or buy/sell recommendations. Write "not found" instead of guessing; do not invent numbers.

Write the report with exactly these sections:
(1) The 5 most important facts about this business.
(2) The 3 biggest risks.
(3) What would have to be true for the stock to triple in 5 years (from Rs 1,046.65), and your probability of that (0-100%) next to the 21% base rate, with the reasons for any move away from it. Show the arithmetic (required earnings, exit multiple).
(4) SWEEP - for each item a finding with its source, or "nothing found (searched: ...)": (a) one-off or non-recurring items inside operating lines (revenue, other operating income, cost of services, employee cost, subcontracting, other expenses, exchange differences, write-backs, grants) rather than in exceptional items; (b) accounting-policy or estimate changes; (c) contradictions between sections of D1, or between D1 and the calls D2-D5 - FLAG each with both locations, do not judge; (d) cash conversion and working capital: operating cash flow vs profit, receivables, inventory, payables, any factoring or bill discounting; (e) pay and ESOP mechanics (KMP and director pay incl. any paid by subsidiaries, link to results, ESOP terms); (f) related-party flows with promoter entities (Essar group) and group companies: amounts, pricing, loans, guarantees, investments, round-tripping; (g) overseas subsidiaries: share of revenue and profit by region, who audits them, tax rates, deferred tax on past losses, goodwill and impairment testing; (h) contingent liabilities and litigation, with change from the prior year; (i) capex and acquisitions: cost, funding, debt maturities, short-term borrowings; (j) auditor remarks: key audit matters, emphasis of matter, reliance on other auditors, CARO items, internal-control and audit-trail remarks; (k) shareholder votes and any resolution with notable votes against.
(5) Other red flags in governance, accounting or capital allocation.
(6) PROMISE CHECK: each measurable target management gave on the older calls and whether a later call or report shows it met, missed or not yet due (quote both, with dates).
(7) The 3 questions you would ask management.
(8) AFTER THE ANNUAL REPORT: every document or event dated after D1's date, one line each with its date.
End with a table of every number you cite: claim | value | unit | period | source (D1-D5 + page, or [EXTRA]/[NEWS] URL).
At the very top, state the model and mode you ran with.
```
