# Quality dip finder: finding "good company, crashed for no business reason" opportunities

*12-Dec-2026, Claude (cloud). The user's main goal (12-Dec): "not to think like him… to find such opportunities". Template: Capital Growth (`research_notes/YouTube/CapitalGrowthJT/`).*
*Roadmap: a **new stage-3 signal**. It feeds stage 4 (deep dive) and stage 5 (valuation), which already exist. Research only: infrastructure stays frozen until 20-Jan-2027 and pre-registered calls are untouched.*

## What his buys actually look like (measured, 18 buys, Feb-2025 to Nov-2026)
- Every buy came **after a 25–70% fall from the 52-week high**.
- The median buy was **about 10% above the 90-day low**. Six buys were within 4% of it: AVGO, GOOGL, META, OUST and HOOD (×2).
- He buys in steps, so the low gets covered by the set of buys, not by one buy.
- 16 of 18 are up or flat today.
- Caveat: these are buys he disclosed, but the Nov-2026 ones were announced at the time, not only afterwards.

## His "connect the dots" sequence, as a checklist we can run
1. **Trigger:** a quality stock down ≥ 25% from its 52-week high, often during a market-wide sell-off.
2. **Why did it fall?** He separates the *price* story from the *business* story:
   - Market or sector-wide fall (the stock moved with its index) = likely no business reason.
   - One headline that doesn't change the numbers = likely overreaction.
   - Guidance cut, falling revenue or profit, management exit or scandal, accounting = a real reason. Walk away.
3. **Business still intact?** Latest 1–2 quarters of revenue and profit growth; guidance kept; management credible (does it hit its own forecasts?).
4. **Valuation reset:** forward P/E now below the stock's own 5–10-year median, and P/E against growth reasonable. If earnings estimates have *not* fallen while the price has, the P/E drop is "free" re-rating.
5. **Entry:** buy in 3–4 steps as it falls; never all at once; keep cash.
6. **Kill criteria:** written down before buying (the numbers that would prove "no reason" wrong).

## What FEIN adds (our possible edge; the screen alone is public, so no edge there)
- **Promise ledgers:** 21 companies have measured guidance credibility (kept / missed). They tell whether to trust "guidance kept".
- **Detectors:** pledges, insider/SAST, solvency, governance, announcements. They rule out the hidden real reasons.
- **Temperament as a system:** the screen fires exactly when people panic. Writing rules in advance is the edge he has and most people don't.

## The risk we must test first (honest)
In India **momentum is strong**: stocks near their 52-week lows tend to keep underperforming for 3–12 months. Buying the falls blindly fights that. So "crashed for no reason" only works if the business-intact filter really separates the bounce-backs from the falling knives. **We test this before using it.**

## Plan
| Step | What | Data | Output |
|---|---|---|---|
| 1. Backtest (India 2018–2025) | Quality names (stage-2 filters) that fell ≥ 25–30% from the 52-week high. Split into "earnings intact" vs "earnings falling" vs "market-wide fall". Forward 6/12-month returns vs Nifty and size-matched controls | Prices (1,548 symbols already local) + quarterly results (re-fetch NSE XBRL with `india_pead/s3_results.py`) | Base rates: does "intact + cheap vs own history" beat the market and beat the falling knives? |
| 2. Pre-register the rule | Thresholds fixed from training years, tested on held-out years | — | `strategy:` record + prereg file |
| 3. Live scan | Weekly list of triggered quality names, each with the steps 2–4 checklist filled in | Prices + results + promise ledgers + detectors | Candidates for deep dives (stage 4), never auto-buys |
| 4. US version | Same, for US quality names (his hunting ground) | Yahoo + SEC | Later |
