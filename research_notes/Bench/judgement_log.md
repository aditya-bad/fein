# Bench judgement log

**Started:** 12-Dec-2026 · **Owner:** FEIN (written by Claude sessions) · Research, not SEBI-registered advice.
**Purpose:** `connect_the_dots.md` §4.3. This is the only way FEIN can measure the "business unchanged" foresight that the
quality-dip method depends on. Every call is written and committed **before** the outcome is known, and none is ever edited
afterwards. A correction is a new, dated entry that names the old one.

## Rules
1. **When a call is due:**
   - a bench name closes ≥ 20% below its 52-week high close (`tools/bench/monitor.py` flags it);
   - or a non-bench name with a promise ledger falls that far and we want to judge it (label it "off-bench").
2. **Write within 5 trading days of the flag,** and before any staged buy. Use the template below; every field is required, and
   "unknown" is an allowed answer.
3. **Probabilities are ours, in steps of 0.05.** Name the base rate next to each (`../Quality dip finder/` results).
4. **Score at 6 and 12 months from the call date:**
   - price return vs (a) the bench names that were *not* called in the same window, equal-weighted, and (b) the index (Nifty 500
     TRI / S&P 500);
   - the "business changed" call vs the next 2–4 results (the card's break conditions hit or not; guidance kept or cut);
   - Brier score on held/flat/broke at the 12-month score.
5. **After 20 calls** compare our "unchanged, P ≥ 0.7" calls with the rest (`README.md` §3).

## Template (copy for each call)
```
### <TICKER> - call <YYYY-MM-DD> - <market-wide | stock-specific> fall
- Trigger: close <price> on <date>, <x>% below 52-w high close <price> (<date>). Monitor file: <monitor_YYYY-MM-DD.md>
- Index context: Nifty 500 / S&P 500 <x>% from its high (market-wide if index <= -10%)
- Why it fell (sourced, dated; mark unverified): ...
- Business changed? yes / no  P(changed) = 0.xx
  - What changed or not: guidance (kept/cut/withdrawn), management execution (ledger hits since last card), competition, regulation
- Earnings path, scored EPS basis per card, TTM four quarters after the latest reported:
  held (>= +10%) 0.xx | flat 0.xx | broke (<= -10%) 0.xx   (base rate: <v3 tercile or side-foresight share>)
- P/E vs own 5-y median now: <x> (v3: top / middle / bottom tercile); if below zone: the written reason the market is wrong
- What would prove us wrong (observable, dated): ...
- Action under the card's staged plan: none / step <n> (size) / wait for <result date>
- Score dates: 6 m = <date>, 12 m = <date>. Comparison set: bench names not called between <date> and <date>
- Signed: <session>
```

## Calls due (not yet written)
| Ticker | Flag date | Close | From 52-w high | Bench? | Note |
|---|---|---|---|---|---|
| POLYCAB | 12-Dec-2026 (monitor) | ₹7,428.00 (11-Dec) | −26.3% | yes | Also below zone (v3). The cause of the fall is not verified; the card lists candidates |
| MSFT | 12-Dec-2026 (monitor) | $439.91 (11-Dec) | −20.9% | yes | Also below zone (v3). Fell from $555.80 on 04-Nov-2026 |
| KPITTECH | 12-Dec-2026 (bench build) | ₹558.50 (11-Dec, NSE bhavcopy = Yahoo) | about −55% (Yahoo 52-w high ₹1,242.7, intraday) | off-bench (watch list) | Ledger exists (20 kept / 15 partly / 11 missed of 46). H1 FY27 EBITDA 17.2–17.8% vs a 20.5–21.2% guide. Open paper calls `thesis:paper-call:KPITTECH:*` |

These calls should be written in the next session that has the time to do them properly. This bench-build session deliberately
did not write them: a rushed call with an unverified cause would weaken the log.

## Calls
*(none yet)*
