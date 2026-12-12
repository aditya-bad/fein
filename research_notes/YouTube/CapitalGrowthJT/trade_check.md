# Capital Growth: dated trades checked against real prices

*12-Dec-2026, Claude (cloud). Requested by the user after reading `analysis.md` (proposal d).*
*Data: Yahoo Finance v8 daily prices (split-adjusted, price only), fetched 12-Dec-2026.*
*Tool: `tools/youtube/check_trades.py`. Inputs and outputs are in `_analysis/`:*
- *`trade_ledger.json`: 90 stated prices, each with its video and the date window his words allow*
- *`trade_check_table.md`: the result row by row*
- *`public_calls_scored.md`: 25 video calls*

## The limit (the user's point, agreed)

**He did not show all his trades, so his real return cannot be rebuilt.** We don't know:
- the full trade list
- his position sizes over time
- deposits and withdrawals
- how "+82%" is calculated

What we *can* test is three things:
1. **Were his stated prices real?** Did the stock actually trade at that price in the period he names?
2. **Are his claims about the market and his gains arithmetically true?**
3. **The calls he could not cherry-pick later.** Every stock he named on video is public. We score each from the video date to 10-Dec-2026, losers included.

## Test 1: were the stated prices real? Yes: 89 of 90

| Strength of the test | Prices checked | Examples (all pass) |
|---|---|---|
| Single day (1–5 days) | 6 | AMD $107.70 on 5-Feb-2025 (range $106.50–112.09). SEZL $292 pre-split ($48.67) on 26-Feb-2025. McDonald's $243.10 on 16-Oct-2026. Google $267.80 on 20-Nov-2026. Ouster $24.76 on 24/25-Nov-2026 |
| One month | 25 | AMD $524 in June 2026, $456.84 in early Sept 2026. Alphabet $335.70 in Jan-2026. SEZL $160 in July 2025, $55.73 in Nov 2025. Meta $544 in July 2026 |
| 2–6 months | 22 | SoFi buys at $11–13 in Mar–Apr 2025 (April low was $8.60) |
| Wide (> 6 months) | 34 | Most trims where he gave no date. These are weak tests: almost any price inside the range passes |
| Claims about highs and lows | 3 | Meta "close to $780" (actual $779.82) and AMD "touched $76" pass. **The one miss:** SEZL "highs of $180" was really $186.74 (rounding, not a problem) |

**Verdict:** he does not invent prices. Every price with a tight date window checks out, often to the day.

## Test 2: are his claims true?

| Claim | Real data | Verdict |
|---|---|---|
| S&P 500 return since 6-Sep-2024, quoted in 10 videos | Within −4 to +5 points of the real figure. In 034 he says ~35% when it was 30.3%, which flatters the market, not him | Honest benchmark |
| "6-Apr-2025 maximum-fear message, the bottom came two days later, then +35% in 6 months" | S&P lowest close 8-Apr-2025; +35.5% six months later | True |
| AMD "+387%" | $107.70 → $524 is +387%, but only from his lowest lot. His three early-2025 buys ($121.32 / $115 / $107.70) average about $115, which makes it **+357%** | True but flattering |
| AMD: sold the last at $456.84 in September as discipline | True (1–3 Sept 2026). **AMD then hit $658.52 on 6-Oct-2026, 44% above his exit.** He never mentions this | Selective telling |
| Amazon trim at $276.82 "within a few dollars of the year high" | 2026 high was $287.20 (3-Aug); the gap is $10, or 3.6% | Slightly exaggerated |
| Ouster trim at $61.88 | The all-time high was $63.79 (30-Jun-2026), so this was within 3% of the top | True, and this is the kind of trade he chooses to show |
| SoFi "+160% since the April lows" (28-Aug-2025) | Actually +190% | Understated |
| Caesars "fell another 40%" after he sold | It fell 49% | True |

## Test 3: the public video calls (no cherry-picking possible)

Each call is scored from the closing price on the video date to the close on 10-Dec-2026, against the S&P over the same period. All 25 calls are in `_analysis/public_calls_scored.md`.

| Group | n | Beat S&P | Median excess | Big wins | Big losses |
|---|---|---|---|---|---|
| Owns / buy + headline picks | 13 | 8 / 13 | **+24 pts** | META (2023) +366%, AMD (005) +236%, GOOG (2023) +199%, INTC (013) +115% | HIMS (Aug-2025) −68%, SOFI (Aug-2025) −44%, ASTS (014, "will make millionaires") −40%, PYPL (2023) −31% |
| "Watch" only | 9 | 3 / 9 | −35 pts | FTG.TO +191% | LAC −84%, MP −53%, CEG −29% |
| "Avoid" | 1 | — | — | OPEN −71% (a correct avoid) | — |

What this says:
1. **His buy calls beat the market, but with huge spread.** 8 of 13 beat it, and a few giant winners (Meta, AMD, Google, Intel) carry the average. The 2023 Mag-7 calls had nearly four years in a Mag-7 bull market.
2. **His filter between "buy" and "only watch" worked on this small sample.** The names he only watched did much worse than the names he bought.
3. **A viewer who bought on the video date and held did much worse than he says he did.** SoFi and HIMS were near their highs when he showcased them in Aug-2025 and have since fallen 44% and 68%. His own results on those names depend on trimming near the tops and buying back lower. That is skill if it can be repeated, but it is exactly the part we can't audit. His HIMS buy-back at $24.70 (early 2026) is down about 46% at $13.32.

## Survivorship: the channel has gaps

- **Public videos by date:** 4 (Jan-2023), 1 (Jan-2025), 10 (Aug–Sep-2025), then 19 (Oct–Dec-2026).
- **Missing:** nothing is public for Feb-2023 to Jan-2025, or for 26-Sep-2025 to 27-Oct-2026 (13 months).
- **What falls inside the gaps:** many trades he brags about, including Ouster, Robinhood, Meta 2026, Waste Management and his AMD trims. These exist only in videos he made afterwards.
- **His start date:** the record begins Sept-2024, after he says he "lost all gains and more in 2022" (022). We can't tell whether the gap videos were deleted or never made.

## Bottom line

- **Honest about prices and benchmarks:** yes. He does not fabricate numbers.
- **His track record is plausible but unproven.** The trades he shows are chosen to put him in a good light: best exits, lowest-lot returns, and nothing about AMD's run after his exit. His public calls are good on average but very uneven. That fits the earlier read: any edge he has is in **process** (trimming in euphoria, re-buying in panics, sizing), not in the picks themselves.
- **For FEIN:** copy his **rules** (sizing, cash band, staged trims, five sell reasons), not his **picks**. Do not trust any creator's returns without a dated, complete record.
- The method we used here (`check_trades.py` + scoring every public call) is now reusable for the next creator.
- **Optional extra step (user's call; it costs money and I don't recommend it now):** his paid Discord claims to post every trade with date, price and size. Only that full log could verify the "+82%".
