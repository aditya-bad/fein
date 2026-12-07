# Pre-registration — does heavy mutual-fund selling in a small/mid cap predict further falls (or a rebound)?

Status: **FROZEN 07-Dec-2026** after step 0 passed (below). Drafted 06/07-Dec. No return, price or event count has been computed.
Stage 3 (signals) → if adopted, feeds stage 4 (what to read in a dive) and the card's "look harder" list. Edge question from
memory/next_steps.md priority queue #6 ("heavy fund selling in small stock → further falls?").

**Why this could be an edge:** Indian MF holdings are public quarterly (shareholding pattern, Reg 31), but few people track
the *change* systematically in the Rs 1,000–20,000 cr band. Two competing stories, both from the literature:
(i) informed selling / slow diffusion → further underperformance; (ii) flow-driven fire sales (Coval–Stafford 2007) → the
price overshoots, then rebounds. We test both directions, two-sided, and say which (if either) holds.

Seen before writing: NSE `corporate-share-holdings-master` returns ~46 quarterly SHP rows per company with XBRL links (PGIL
probe, 07-Dec); BSE `shareholding` list works too. No holding or return numbers have been computed. Literature summaries in
memdb (inattention premium, fund-size handicap). Nothing else.

## Step 0 — data pilot (before freezing)
20 random universe names (seed 20261207): fetch SHP XBRL per quarter, parse the "Mutual Funds" row (Institutions — Domestic)
as % of total shares, and total shares. Two XBRL schemas exist ('<Cat>_ContextI' from 2025, '<Cat>I' before;
MF spelled 'MutualFundsOrUti'); parser handles both (shp.py). Report: share of quarters parsed, any format breaks (pre-2018 XBRL schema), and
hand-check 10 values against the HTML SHP page. **Freeze only if ≥ 90% of quarters parse and 10/10 hand-checks match.**
Bulk fetch: Pi job (public NSE/BSE data, standing approval), polite pacing; cloud only if the Pi is down.

**Step 0 result (07-Dec, `mf_selling_outputs/pilot_result.md`): PASS.** Parse 608/618 quarters ≥ Mar-2018 = 98.4% (7 quarters have no
XBRL link, 3 parse failures). 10/10 hand-checks match (Pi, `hand_check_rows.csv`): 8 against BSE's own SHP filings (independent copy),
2 NSE-only companies (AJOONI, BOHRAIND, MF = 0) re-read from the NSE XBRL (parsing check only, not independent). Extra checks: computed
MF % = the filing's reported MF % in 576/576; parsed promoter % = NSE's list field in 638/639.

## Definitions (frozen 07-Dec-2026)
- **Universe:** research_notes/Backtests/india_pead_live/universe.csv (1,547 currently listed names), non-financial and
  financial both included (sector reported). **Survivorship caveat:** names delisted before 2026 are missing; stated as a
  limit, both arms are affected alike in that respect only.
- **Band at each quarter end Q:** mcap = SHP total shares(Q) × raw close on the last trading day ≤ Q, Rs 1,000–20,000 cr. Raw close =
  Yahoo `.NS` split-adjusted Close × the product of split/bonus ratios dated after Q (yfinance `splits`), fixed at freeze so the band does
  not depend on later corporate actions.
- **Prices for returns:** Yahoo `.NS` split-adjusted Close (price return, no dividends — same basis as the ^CRSLDX price index).
  A company with no Yahoo history for the window is dropped from both arms and counted.
- **Quarters:** SHP for Q = Mar-2018 … Dec-2025 (so 12-month outcomes complete by 2026-12). NSE XBRL starts Mar-2018
  (earlier rows have no XBRL link — found in the PGIL probe 07-Dec); first change d needs Q−1, so events start Jun-2018.
- **MF stake** m(Q) = MF shares / total shares (%). Change d = m(Q) − m(Q−1), in pp.
- **Event (primary, "heavy selling"):** d ≤ −2.0 pp AND m(Q−1) ≥ 3.0%. One event per company-quarter.
  Event date E = the SHP broadcast date for Q (when the market can see it), not Q itself.
- **Mirror arm ("heavy buying"):** d ≥ +2.0 pp (reported, same rules).
- **Controls:** all other in-band company-quarters with m(Q−1) ≥ 3.0% and |d| < 0.5 pp, same quarter Q.
- **Outcome:** price return from close on E+1 trading day to +126 (6 m, secondary) and +252 trading days (12 m, primary),
  minus the Nifty 500 (^CRSLDX, price index — both arms equally) over the same window. Delisted inside the window: last price.
- **Estimate:** mean excess(event) − mean excess(same-quarter controls), averaged over quarters (equal weight per event).
  95% CI by company-cluster bootstrap, 10,000 draws, seed 20261207.

## Decision rule (two-sided; fixed now)
- **"Selling → further falls" ADOPTED as a stage-3 caution flag** if the 12-m difference ≤ −5 pp with the CI below 0, AND the
  6-m difference is negative, AND the point estimate is negative in both halves (E in 2018–2021 and 2022–2025).
- **"Selling → rebound" ADOPTED as a stage-3 opportunity flag** if the 12-m difference ≥ +5 pp with the CI above 0, AND the 6-m
  difference is positive, AND positive in both halves.
- Momentum check (secondary, decides the label, not the verdict): repeat within terciles of the stock's own excess return over
  the 6 months before E. If the effect is gone within terciles → label "momentum, not flows" and do NOT adopt.
- Otherwise: NOT ADOPTED.
- Reported, not gated: the buying arm; thresholds −1.5 / −3.0 pp; MF stake ≥ 5%; size terciles; sector.

## What it unlocks
If adopted: a dive reads the MF stake history and who sold (monthly AMFI portfolios) before forming a view; the card gets a
"look harder" note (no size change before the season). If not adopted: one more public-data idea retired (L-number).

## Amendment 1 (07-Dec-2026, after freeze, BEFORE any price, return or event count was computed)
Found while writing the price fetcher: the price data ends 27-Nov-2026 (the shared Yahoo call's fixed end date), and an event from a late
SHP (e.g. Dec-2025, broadcast ~Jan-2026) has no complete +252-day window. Rule: an event enters an outcome horizon only if that whole
window (E+1 … E+126 or E+252 trading days) lies on or before the last price date; otherwise it is excluded from that horizon and counted
in the report. Same rule for controls. The halves split is unchanged. Price fetcher: `mf_selling_outputs/prices.py` (fetch only).

## Amendment 2 (07-Dec-2026, before any SHP bulk data, price return or event count exists; written with the analysis code)
Gaps found while coding `mf_selling_outputs/analyse.py`; fixed now, blind to all outcomes:
1. **Halves by quarter Q, not by E:** Q = Jun-2018 … Dec-2021 vs Mar-2022 … Dec-2025 (an E in Jan-2026 belongs to neither half otherwise).
2. **Which filing:** quarter-end SHPs only (31-Mar/30-Jun/30-Sep/31-Dec; event-date filings such as scheme SHPs are ignored). If a quarter has
   several rows (original + revised), use the earliest broadcast (what the market saw first) for both m(Q) and E. Q−1 must be the
   immediately previous quarter-end and parsed, else no d for Q.
3. **E+1:** the first trading day strictly after the broadcast date (broadcasts are often after market hours).
4. **Weighting:** estimate = Σ_Q n_events(Q) × [mean excess(events in Q) − mean excess(controls in Q)] / Σ_Q n_events(Q), over quarters with
   ≥1 event and ≥1 control in that horizon. Bootstrap resamples companies (all their rows in both arms) and recomputes this.
5. **Momentum check:** own excess return over the 126 trading days ending at E (before E+1); terciles cut on the pooled events + controls of
   each horizon. "Effect gone within terciles" = the event-weighted mean of the within-tercile differences has the opposite sign to the
   headline OR is less than half of it in absolute size. Then the label is "momentum, not flows" and the arm is NOT ADOPTED.
6. **Delisted inside a window:** only when a stock's own price series ends before the last index date; then its last price (the prereg rule).
   Otherwise Amendment 1 applies.
