# My Memory — everything we've learned and decided

*Your plain-language copy. Claude updates this at the end of every session.*
*Last updated: 25 Nov 2026.*

---

## 1. Where we are right now (22 Nov 2026)

We're building a **7-stage stock-selection machine** (see `memory/roadmap.md`) and testing every part honestly
before trusting it. Your branch is the default, so every new session loads this memory.

| Stage | What exists now |
|---|---|
| 1 Universe | NSE/BSE/SEC fetch tools; lists of failed Indian companies. Full scale waits for your Pi / Kite / Screener. |
| 2 Hard filters | Fraud & governance rules **tested**: catch frauds, miss debt blow-ups → solvency flags added. **Promoter pledge >50% = strongest red flag** (2.4× failure risk, 5× liquidation risk) once failed companies are included. |
| 3 Signals | **Earnings-miss "avoid" signal proven in two periods.** Insider buying: no edge (US & India). Promise tracker across 3 sectors + 2 markets. |
| 4 Deep dive | "Security-guard depth" protocol v1.4 (one-page checklist). 4 live dives on randomly drawn stocks; latest: Indraprastha Apollo Hospitals — its cheap price hides an expired government land lease the annual report never mentions. |
| 5 Valuation | Worksheet: what the price assumes, scenarios, how much growth a 3×/5× needs. |
| 6 Decision | Card v1.3: gates, probabilities, kill criteria, position size by rule. **New (tested 24 Nov):** any company with promoter pledge >25% or weak interest cover gets at most a tiny starter position — they halve 2.5× more often, though some do triple. |
| 7 Scorekeeping | **115 dated predictions** open; automatic resolver + scoreboard; first results from 31 Jan 2027. |

**What 7 honest tests showed:** rules for *picking winners* from public data have all failed (0 of 6).
Rules for *avoiding losers* work: skip stocks after a big earnings miss; be very careful with high promoter pledges
and weak interest cover. So our real edge has to come from **depth** — reading what others skip, tracking what
management promised vs delivered, and your ground checks. Full review: `memory/strategy_review.md`.

**No proven edge yet for picking winners.** The bar: ≥50 resolved predictions that clearly beat base rates.
**No stock recommendations** until then.

---

## 2. The 10 biggest truths we learned

1. **Almost all stock-market wealth comes from very few stocks.** About 4% of US stocks
   created *all* the market's net wealth over 90 years. Most stocks lose to a bank FD.
   So we're hunting for rare winners, and most of our picks will be ordinary.
2. **F&O is a trap for individuals.** 88–93% of individual F&O traders in India lose
   money every year. In FY26, 82% were losing even *before* costs. Prop firms and
   foreign funds with algorithms took the other side. → **We don't do F&O.**
3. **Every legend had an unfair advantage, not just knowledge.**
   - Buffett: started at 11 in a market nobody studied; later used cheap insurance
     money (about 1.7x leverage); 99% of his wealth came after age 60–65.
   - Lynch: read ~700 annual reports and visited 200+ companies a year. Burned out at 46.
   - Damani: most of his wealth comes from *building* D-Mart, not trading.
   - Jhunjhunwala: started with "₹5,000" but borrowed his brother's clients' money; his
     biggest wealth came from a 1992 bet *against* the market; Titan was ~1/3 of his wealth.
4. **Myths we busted:** Titan wasn't bought at ₹3 (that's split-adjusted; he paid ₹30–50).
   The "Fidelity study of best investors being dead" never existed. Your Radico story
   was off: the 120 → 4,600 move started in **2016–17** (premium brands + debt falling),
   not from a 2008 UBL issue. UBL is a beer company.
5. **Multibaggers have "two engines":** profits grow *and* the market pays a higher P/E.
   Radico ≈ profit ×7.5 × P/E ×5 ≈ 38x.
6. **Winners fall hard along the way.** Amazon −94%, NVIDIA −50% twice, Radico −74%.
   You only get the reward if you can hold through that.
7. **Knowledge isn't the edge.** Millions read the same books. Edge = seeing what others
   don't, plus patience, plus never getting wiped out.
8. **AI doesn't pick winning stocks by itself.** AI trading contests mostly lost money;
   the oldest AI-run ETF trails the S&P 500. AI is great for *reading* and *checking*.
9. **Instant disqualifiers**, no matter how cheap the stock: promoter pledging shares,
   auditor qualifying the accounts, profits jumping with no real reason, growth funded
   by debt while cash flow is negative.
10. **Time and capital matter.** ₹25,000/month at 12% for 30 years ≈ ₹7.7 crore —
    more than ₹10,000/month at 15% (≈ ₹5.6 crore). Saving more beats chasing returns.

---

## 3. What OUR edge will be — "Lynch at scale" (proposed)

| Claude does | You do |
|---|---|
| Reads every annual report, earnings call, rating report and SEBI order for ~1,500 small companies, every quarter | Check things in the real world: shops, dealers, factories, customers, people in the trade |
| Tracks what each management **promised** vs what they **delivered**, over years — a credibility score nobody else keeps for small companies | Bring knowledge from your own work, industry and city |
| Spots changes early: margins jumping, promoters buying, pledges, guidance misses | Make the final call, and hold through bad patches |
| Enforces discipline: kill criteria, "how could this fail?", a decision journal | Stay out of F&O and leverage |

Our advantages over big funds: we can buy small companies they can't, we can wait
years without being fired, and nobody tracks small-company management this closely.

---

## 4. Mistakes Claude made (so it doesn't repeat them)

- **Jumped to a stock list without an edge.** The 13 stocks came from public screens
  thousands of people use. You called it an amateur move — correctly.
- New rule: **edge first, stocks later.** And: answer what you actually asked.

---

## 5. Stocks we've looked at (learning watchlist — NOT buy advice)

Prices from 19 Nov 2026. Each has "kill criteria" — if one triggers, the idea is dead.

- **Looked strongest:** Uniparts (72/100), Sandur Manganese (68), Bajaj Consumer (66), Skipper (now watchlist — see 5a).
  Uniparts, Bajaj Consumer, MPS and IOL: **zero promoter pledge confirmed from NSE**.
- **Watch, wait for a lower price:** MPS, IOL Chemicals, Prudent, Techno Electric.
- **Downgraded to avoid on 19 Nov after checking NSE pledge data:** Transrail (promoter pledged 5.97%,
  even though the company declared "no pledge" in April), Rolex Rings (5.13%), Honasa (4.15%), Birla Cable (6.28%).
- **Avoid:** Indo Tech (promoter pledged 57.9% on 12 Nov), Jayaswal Neco (99.9% pledged),
  Genus Power, Syncom, gold jewellers.
- Next check: **Feb 2027** results.

Full details: `memory/watchlist.md` and the published report.

---

## 5a. The promise tracker works (first real edge, 20 Nov 2026)
We read 10 earnings calls each for Uniparts and Skipper and checked every promise against what happened.
- **Uniparts:** credibility +0.28. Numbers guidance reliable under the new CEO (78% hit), but execution
  promises keep slipping (Mexico plant ~10 months late, promised acquisition never happened). Stays 72/100.
- **Skipper:** only ~41% of promises delivered; capacity date moved 5 times; promised "no more equity"
  then raised ₹433.5 cr. **Downgraded from buy-zone to watchlist (66 → 55).**
- New rule: no stock goes in the buy zone without this credibility check.

Also added: governance history of **43 Indian business groups** (clean → severe), **29 lessons straight
from Buffett's letters and Howard Marks' memos**, and **Indian base rates** (about half of IPOs trade below
issue price; ~3 in 4 active funds lag the index over 10 years; momentum and value factors have worked in
India, small size by itself has not).

## 5c. Tested on real data (Nov 2026) — what holds and what doesn't
- **US insider buying clusters:** no edge vs similar random stocks (12-month excess 0.0%).
- **Indian promoter buying:** not reliable — a few big winners make the average look good; the typical case lags.
- **Indian post-earnings drift: REAL.** Stocks with the biggest earnings surprise beat the biggest disappointments
  by ~4.2% over the next 3 months, and it held in a fresh 2022–25 test. After trading costs, buying only the winners
  is borderline. **The clearest use: don't hold (or don't buy) a stock right after a big earnings miss.**
  **Confirmed again on fresh 2026 data (21 Nov):** big misses kept falling (~−2.7% vs similar stocks over 3 months);
  big beats were only slightly ahead after costs — not reliable. A live tracker starts with the Jan–Feb 2027 results.
- **Blind historical drills don't work for an AI** (it recognised 19/20 companies). So we test skill with
  dated predictions about the future instead: 42+ open, scored from Jan 2027.

## 5e. What we learned 25 Nov 2026
- **Indian banks/lenders are a worse bet on average than other companies:** over 5 years about 11% tripled (vs 21%),
  25% halved (vs 11%) and 27% blew up (vs 15%). No mid-size private bank tripled. The card now uses these numbers for lenders.
- **High pledge vs weak interest cover:** neither is reliably worse — it depends on the period. **Both together** is clearly the worst.
- **Pi setup is on hold** (your call); I'll remind you before the Jan–Feb results season.
- 8 live deep dives so far (latest: Harsha Engineers, S H Kelkar, Uttam Sugar), all "size 0" — expected for random stocks, but we check in Jan–Feb whether the card is too strict.

- **Ready for scoring:** 191 dated predictions open; 153 resolve Jan–Jul 2027 (81 automatically). First results 31 Jan 2027.

## 5f. Gold, bonds and your wealth plan (tested 26 Nov 2026, 2006–2026, after fees and taxes)
| ₹10 lakh in Apr-2006 | Became | Worst fall | Time to get back to the old peak |
|---|---|---|---|
| 100% Nifty | ₹71.8 lakh (10.1%/yr) | −55% (−₹9.6 lakh) | ~6 years |
| 70% stocks / 20% gold / 10% bonds, reset every January | ₹83.3 lakh (10.9%/yr) | −38% | ~2 years |
- Adding gold and bonds cut the worst crash a lot and didn't cost return over these 20 years — but gold was unusually strong
  (rupee falling, 2025 jump). Even assuming gold earns only 7%/yr, the split costs ~0.4%/yr and still softens crashes.
- For SIPs: putting each month's money into whatever is below its target (never selling) did slightly better and paid no tax.
- "Timing" by market valuation did NOT beat simply holding a fixed split. Insurance, not extra return. Research, not advice.

## 5g. Gold — full study (28 Nov 2026)
- Gold is ~$3,640, about −32% from its Jan-2026 record (best close $5,318). Since 1968, big gold falls averaged ~−39% and took
  ~3.5 years (median) to recover — 1980's took 26 years.
- What drives it: **real interest rates** (US 10-yr ~2.8% now). When they're above 2%, gold has gone nowhere over the next year
  about half the time. Recoveries started when real rates fell.
- Next 12 months (from history, not opinion): ~9% chance of a strong rebound (>+25%), ~52% roughly flat-to-up, ~34% another
  5–25% fall, ~5% a crash. "Fund houses buying below $3,500–3,600" — couldn't find any named fund saying it.
- In India the 15% import duty adds to the price; if the government cuts it to 6%, Indian gold falls ~8% overnight.
- Our rule: keep gold at a fixed share (e.g., 20%), top it up only at the January rebalance or with new money — no lump-sum bets.
- **Correction 29 Nov:** the "5 signs of an uncrowded bottom" checklist FAILED when tested on 2008–2026. Waiting for real
  interest rates to turn down means buying AFTER the low (gold bottomed first in 2015, 2018, 2022). The only clean sign so far:
  hedge funds turning net short on gold (happened near all 3 lows, no false alarms) — today they are still clearly net long.

## 5h. What we learned 1–5 Dec 2026 (plain language)

**Four honest tests — three said "no edge here", and that is useful:**
- **Lender red flags in annual reports (L69): failed.** Bad-loan %, funding gaps, CP borrowing and top-20 concentration did not predict which of
  107 lenders blew up. Only *low capital* held up (45% of thin-capital lenders blew up vs 20%). The card keeps its simple base rate for lenders.
- **"Management that kept promises keeps the next ones" (L71): not shown.** With 9 companies the result was noise (even slightly negative).
  A promise score is now descriptive only. The forward test (to ~Jun-2027) decides.
- **Is our decision card too strict? (L73): no — but it isn't an edge either.** On 205 past cases it says yes about 1 in 9, but its yeses did no
  better than its nos at finding 3-baggers. So the card is a *price discipline* (don't overpay), not a stock picker. Any edge must come from what
  a formula can't see: governance, capital allocation, where the cycle is. That's what the deep dives are for. Also fixed a bug: the valuation
  sheet crashed on turnaround companies (the very names that often triple).
- **13 live deep dives, all size 0.** Statistically that happens ~1 time in 4 by chance with this card; it is not proof the card is broken.

**Live deep dives this week (calls are dated and will be scored):**
- **CHENNPETRO** (refiner): 3.3x trailing P/E is a mirage — 10.6x on normal earnings; Indian Oil takes value via pricing. Size 0.
- **JKPAPER** (paper): a merger moved value to promoters (7% new shares for an investment that cost them ₹63 cr); management kept 43% of 69
  promises and stopped holding earnings calls in May-2024. Size 0.
- **SYMPHONY** (air coolers): a brilliant Indian business, but shareholders' money keeps going into a loss-making Australian unit (₹217 cr
  after 34.5% of non-promoter shareholders voted against). Size 0.

**Things that moved our open calls:** UP raised the cane price ₹40–50/qtl (bad for Uttam Sugar's margin calls unless sugar prices rise ₹4–5/kg,
which the market expects). RBI raised the repo rate 0.5% to 6.00% on 4-Dec (inflation 6.1%); we tilted our macro view toward "inflation sticks".

**The Pi was down 4–5 Dec:** the cloud ran the daily jobs itself (collect, alerts, news, scoreboard) and did the dives without Antigravity.

## 5d. Your Raspberry Pi is ready to set up (24 Nov 2026)
When you have the Pi: follow `deploy/pi/README.md` — run `install.sh`, then `healthcheck.sh`. It schedules all the nightly checks.
Nothing on the Pi accepts incoming connections, passwords stay only on the Pi, and it never pushes to GitHub unless you turn that on.

## 5b. New things we learned in the knowledge scout
- **Valuation timing matters.** Since 2004, every negative 5-year Nifty return started at P/E ≥ 24.5;
  starting below P/E 12 gave ~29%/yr.
- **Indian winners mostly grew profits;** only ~37% of the median gain came from a higher P/E. Stocks
  that ended their run at P/E 70+ are mostly lower today (median −48%).
- **Small caps fall >20% about every 2 years** and spent 36% of days (2004–26) >30% below their peak.
- **Tone isn't an edge in India** — optimistic concall language moves prices short-term but doesn't
  predict results. Checking promises vs delivery is the edge.
- **Never trust a company's own "no pledge" statement** — check the exchange data.

## 5i. 6 Dec 2026 (plain language)
- **Minority-dissent idea tested and rejected (L74).** When outside shareholders voted heavily against related-party, loan or pay
  resolutions (2017–21, 129 companies), those stocks did *not* do worse later. We keep it as a reading habit in deep dives, not a score.
- **The decision card's fixes for after the season are ready and tested.** One fix also corrects a hidden error (scenarios worth less
  than zero were pulling the average below what limited liability allows). No live card was affected; all 14 stay "size 0".
- **Live dive #14: Pearl Global (PGIL, textiles).** Card: size 0 — expected 1.14x over 5 years vs the 1.76x needed. The stock doubled
  in 2026 to 36x earnings vs its own usual ~14x; cash from operations nearly vanished in H1 FY27 after it stopped factoring receivables.
  9 calls added (319 on the scoreboard).
- **Solvency screen** (weekly, run in the cloud): same 66 red names. SEPC's lenders declared its loans bad on 04-Dec — the screen
  missed it (its year-end numbers looked fine). Logged as a miss.

## 5j. 7 Dec 2026 (plain language)
- **Live dive #15: BBOX** — card size 0, 9 paper calls added. This week's "1 dive" target is met.
- **Antigravity as a second reader works for finding facts, not for odds.** On JKPAPER, PGIL and BBOX, every new fact it flagged
  checked out when we verified it, but its "chance of 3x" mostly repeats the base rate. We use it to find things, not to score.
- **Promise extraction by Antigravity:** it found 19/20 (ENDURANCE) and 19/19 (HAPPYFORGE) of the promises we had picked out by
  hand, but it lists about 10–15x more items, so we still filter for what matters.
- **Gemini web app (your separate limit):** we use it by hand — Claude writes a prompt pack, you paste it in (Deep Research for
  open-ended digging). No automation of the web app.
- **Fund-selling test (#22)** is pre-registered and frozen; it waits for the Pi to finish downloading shareholding data (~1–1.5 days).
- **New rule L75:** the cloud session must never run the Antigravity queue script (it ran one job by mistake today; undone).

## 5k. 10 Dec 2026 (plain language)
- **Live dive #16: Shoppers Stop (SHOPERSTOP)** — done early from the cloud while the Pi rests. The card says size 0 (not cheap enough by our numbers).
- **The key finding:** the reported profit margin (~15%) leaves out store rent because of an accounting rule (Ind AS 116). After paying rent,
  the business earned about **3%** in FY26 and roughly zero profit. The share price already assumes that margin roughly doubles.
- **Management's record:** promises about debt were kept (3 of 3); promises about growth, margins and the INTUNE value stores were missed (0 of 6).
  The next clean test: they say they will be debt-free by March 2027.
- **New habit:** for any company that rents most of its space (retail, restaurants, hotels, hospitals), we rebuild the profit with rent counted as a cost.

## 5l. 12 Dec 2026 (plain language)
- All 34 Capital Growth YouTube transcripts are stored (research_notes/YouTube/CapitalGrowthJT/). Your hand-copied video 034 matched 99.2%.
- His method, in short: buy good businesses when people hate them; pay a P/E about equal to growth (at most 1.5x); start each stock at 1-7% of the portfolio; always keep 4-20% cash plus "safe" stocks to swap in a crash; buy and sell in small steps; never sell just because the price fell.
- What we take: his sizing, cash and selling discipline, and his habit of naming "the case against me" plus one number to watch at the next results. What we don't take blindly: his +82% claim (self-reported, risky stocks, mostly one 2025 rebound) and his P/E-equals-growth rule, which rarely fits Indian quality stocks.
- Full write-up: research_notes/YouTube/CapitalGrowthJT/analysis.md. Ideas to add to our system wait for your OK.
- Price check (trade_check.md): 89 of his 90 stated prices were real, and his S&P numbers are honest. But he shows his best trades (AMD rose another 44% after he sold), and his public video picks were very mixed (big wins like AMD and Intel, big losses like HIMS and SoFi). As you said, we can't rebuild his true return because not all trades are shown.
- Quality dip test, India (results_india_v1.md): the simple rule "good company + 30% below its high + cheap against its own past" does NOT reliably work in India. Over 2022-25 it was slightly ahead of the index (+4 points a year), but that could easily be luck: in 2019-21 it lost, with 25% or 40% drops instead of 30% it lost, and the typical pick still trailed the market by about 11 points. Stocks that have fallen in India tend to keep falling for months. The business usually stays healthy (64% still growing next quarter), so the next question is WHEN to buy such a dip, not which one. The US test runs next with the same rules.
- Quality dip test, US (results_us_v1.md): same verdict as India - no reliable edge. US dips roughly matched the S&P 500 (+3 points a year, could be luck) and, unlike India, did slightly better than similar-size stocks, so in the US a healthy dip behaves like a normal market bet with an extra ~20% drop to sit through first. The 'healthy business' label held up even better (76% still growing next quarter). Next step I suggest: a new pre-set test on WHEN to buy a healthy dip.
- Your rule from now on (12 Dec): Claude doesn't ask permission for research steps it thinks are worth it. It does them and reports back. If Claude isn't sure about an idea, it still records it, but as a side idea. Claude still asks you first for anything involving passwords or keys, installing things, broker or money actions, or anything unusual.
- So the 'when to buy' test (v2) has started. Its rules are written down before any result is looked at, and it is checked on companies we haven't used yet.
- Result of the 'when to buy' test: none of the 5 waiting rules (wait for next result, wait for price above its average, wait for a bounce, buy in 3 steps, result + trend) worked in both countries and both periods. Waiting didn't even reduce the further fall much. So no formula on prices and reported numbers finds good dips. If there is an edge, it's in the judgement a formula can't make (why it fell, what's expected next, whether management keeps its word). Next: test that judgement going forward, with written predictions scored later.
- How much is foresight worth? If we had known a dipped company's next 4 quarters of profit, the ones whose profit held up beat the ones whose profit broke by about 42 points a year in India and 20 in the US. Nearly half of 'healthy-looking' dips had profits break within a year. So the whole game in his method is predicting the next year's profit correctly. That is what our 'dip-ready bench' calls will try to do, and we'll score them.
- HIMS and SoFi: as his own trades they were big wins (bought cheap, sold in steps on the way up, cut HIMS as growth slowed). They only lost for people who bought when he mentioned them in Aug 2025.
- Which fallen companies keep their profits? Of 9 things we checked, only one helped: if a stock still isn't cheap against its own past P/E after the fall, its profit held up more often (India 49% vs 19%, US 46% vs 30%). A stock that suddenly looks very cheap is often cheap because its profit is about to drop. But this didn't translate into better returns, so it's a warning sign for our cards, not a buy signal.
- The dip-ready bench v1 is built (research_notes/Bench/): India - Laurus Labs, Polycab, Marico, Titan, KPIL; US - Watts Water, Microsoft, Mastercard. Each has a card with thesis, what would break it, profit odds for the next year, a buy zone from its own past P/E, and a step plan. A weekly price check flags any name 20%+ off its high. Polycab (-26%) and Microsoft (-21%) are flagged now, so dated 'has the business changed?' calls are due on them. This is research for learning, not buy advice.
- PARKED (12 Dec, your call): the quality-dip and bench work is saved as it is. We'll pick it up when you say.
- Step 1 done (12 Dec night): of 1,547 Indian companies, 477 passed our safety and quality checks (research_notes/Universe/step1_shortlist_2026-12.md). 211 have no warning marks at all. This is a reading list for deep study, not a buy list. Next: the same for US companies, then deep study with Aggie.
- US step done (13 Dec): of 2,439 US companies worth $1bn+, 394 passed the same checks; 213 have no warning marks. Foreign companies like TSMC and ASML couldn't be checked (no quarterly US filings). Next: deep study, India and US, about 10 at a time.

## 6. Our rules

1. No F&O, no day trading, no borrowed money that could force us to sell.
2. Every number checked against two sources.
3. Write down why we buy and what would make us sell — *before* buying.
4. Small positions, so being wrong never hurts badly. A few big winners pay for the rest.
5. Think in probabilities, never "sure shot".
6. This is research, not SEBI-registered advice.

---

## 7. What Claude needs from you next

1. What's your work or industry? Which businesses do you understand from the inside?
2. Which city, and what can you physically check (markets, dealers, factories, people)?
3. Time horizon, rough capital, and do you have separate income?
4. How many hours a week can you give this?
5. Access you can give: Screener.in login, Zerodha Kite connector, Trendlyne, a YouTube
   transcript API key.

---

## 8. Where everything is

| What | Where |
|---|---|
| This summary | `MY_MEMORY.md` |
| Claude's detailed memory | `memory/` folder (start with `memory/00_index.md`) |
| Claude's auto-loaded instructions | `CLAUDE.md` |
| Report 1: How people pick stocks, A–Z | `reports/AI stock picking playbook.md` |
| Report 2: What separated the real winners | `reports/What separated real market winners.md` |
| Report 3: 13-stock pipeline | `reports/Multibagger idea pipeline.html` · https://claude.ai/artifact/VbL4pGdvUHLEnS4oKskvX3 |
| Raw research with sources | `research_notes/` |

## Standing approval for the Pi (28-Nov-2026, until you say otherwise)
Tasks from the cloud session that stay inside FEIN work (running/checking FEIN jobs and tools, fixing repo code and pushing to our branch, Antigravity on public documents in agy-work, fetching public NSE/BSE/news data) run without asking you. Claude still asks you first for: sudo, system/network/firewall changes, installing/removing software, passwords or keys, any broker action, deleting data outside the repo, force-pushes or other branches, and anything unusual.
