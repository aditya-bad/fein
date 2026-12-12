# Bench card: Mastercard (NYSE: MA)

**As of:** 12-Dec-2026 (prices: close 11-Dec-2026) · **Author:** Claude (cloud subagent) · **Bench v1** · Research, not investment advice.
**Stages:** 4 (light) → 5 → 6. **Status:** on the bench, **IN ZONE** (just above the bottom of a narrow band). The price is only
2.4% below its high: this is a steady de-rating as EPS grew, not a dip.

**No promise ledger** (not required for US names in v1). **Why MA and not Visa:** Visa reports EPS by share class, which is not
in the SEC companyfacts feed, so a two-source EPS history was not possible. Mastercard has one share class and clean GAAP EPS.

## 1. Thesis
Mastercard runs one of the two global card networks. It earns a small fee on a very large flow of payments: domestic, and
higher-margin cross-border. It also sells value-added services (fraud, data, loyalty) that grow faster than the network.

The thesis has three legs:
- the shift from cash to electronic payments still has decades to run outside the US;
- the network effect makes the Visa/Mastercard duopoly very hard to displace;
- operating leverage keeps margins in the high 50s (2025 operating margin 57.6%) while EPS compounds in the high teens
  (2022–2025: $10.22 → $16.52, about 17% a year).

## 2. Three things that would break it
1. **Regulation hits US economics.** A law or ruling forces routing competition on credit cards or caps interchange-linked fees,
   and US net revenue growth falls below 5%.
2. **Disintermediation shows up in the numbers.** Account-to-account or stablecoin rails take enough volume that switched
   transaction growth falls below 5% for two quarters.
3. **Cross-border collapses.** A travel or trade shock takes cross-border volume growth negative for two quarters, as in 2020.

## 3. Earnings path
**Last 8 quarters.** Source: SEC XBRL; Q4 is derived as FY minus 9M. Yahoo trailing EPS of $19.11 confirms our TTM of $19.12.

| Quarter end | Diluted EPS (GAAP) | Net revenue $bn | Net income $bn |
|---|---|---|---|
| Dec-2024 | 3.64 (derived) | n/a in this pull | n/a |
| Mar-2025 | 3.59 | 7.25 | 3.28 |
| Jun-2025 | 4.07 | 8.13 | 3.70 |
| Sep-2025 | 4.34 | 8.60 | 3.93 |
| Dec-2025 | 4.52 (derived) | 8.81 (derived) | 4.06 (derived) |
| Mar-2026 | 4.35 | 8.40 | 3.88 |
| Jun-2026 | 4.97 | 9.28 | 4.39 |
| Sep-2026 | 5.28 | 9.81 | 4.63 |

TTM EPS **$19.12**, against $15.64 a year earlier (+22%). No company-quantified one-offs were removed in this pass. Mastercard
occasionally books litigation provisions; check the 8-Ks at the next refresh.

**Forward 4-quarter view** (TTM to Sep-2027): about **$22.9** (+20%).
- Built as consensus Q4-2026 (FY2026E $20.06 minus 9M $14.60 = $5.46), plus three-quarters of FY2027E $23.20.
- Consensus is Yahoo, 41–42 analysts, single source, likely on an adjusted basis.

| Outcome (vs $19.12) | Probability |
|---|---|
| Held (≥ $21.03) | **0.75** |
| Flat | 0.20 |
| Broke (≤ $17.21) | 0.05 |

**Evidence:**
- **EPS history:** annual diluted EPS grew 16–19% a year in 2023–2025 ($10.22 → $11.83 → $13.89 → $16.52, SEC).
- **v3 tercile: middle-to-top.** P/E ÷ own median = 0.94, so neither point applies strongly.
- **Broke needs a shock.** It would take a 2020-style cross-border shock or a legal loss.

## 4. Own-history P/E band (5 years, 1,255 trading days)
| Measure | P/E |
|---|---|
| 25th percentile | 34.3 |
| **Median** | **36.8** |
| 75th percentile | 39.1 |
| Range | 27.3 – 48.9 |
| **Trailing ($661.33 ÷ $19.12)** | **34.6** |
| Forward (Yahoo, single source, ~$23.16 NTM) | 28.6 |

## 5. Buy zone
- **Zone: $656 – $704.** Price $661.33 is **inside, about 1% above the bottom**.
- **v3: no warning.** A close below $656 would be "cheap vs history". With EPS growing ~20%, the zone itself rises about 5% a
  quarter, so a flat price drifts into and then below it.
- **"Below zone" can arrive without any fall.** That is the mechanical case the v3 report warned about. The monitor will flag it;
  judge it on the EPS trend, not the flag alone.

## 6. Staged plan (pre-commitment; satellite cap 4%)
| Step | Trigger | Size |
|---|---|---|
| 0 | Judgement-log entry + stage-6 decision card | 0 |
| 1 | In zone now: only after step 0, and only if the Q4-2026 result (late Jan-2027) shows net revenue growth ≥ 12% | ~1 pt |
| 2 | Close ≤ $620 (≈ 32x TTM) | ~1 pt |
| 3 | A ≥ 20% fall from the high (≤ $542) → judgement-log call, then a step if "business unchanged" P ≥ 0.7 | ~1 pt |
| 4 | Two results with no break condition | ~1 pt (cap 4%) |

## 7. One number to watch at the next result (Q4 2026, late Jan-2027)
**Cross-border volume growth** (local currency). It is the highest-margin flow and the first to show a travel/trade shock.

## 8. Case against
- **A great business, widely known, at 35x trailing.** The return is roughly EPS growth minus any de-rating. The 5-year range
  bottoms at 27x, which would be a −22% move on today's EPS.
- **Regulatory risk is real and binary** (US routing legislation, EU fee caps, litigation settlements).
- **New rails** (real-time payments, stablecoins) are a slow-burn threat that may not show in the numbers until it is priced.
- **No promise ledger, no informational edge.** This is a discipline-only slot, as with MSFT.

## 9. Sources (accessed 11–12 Dec 2026)
- SEC XBRL companyfacts (Mastercard) via `tools/sec_fetch.py`, 12-Dec-2026 (annual and quarterly tables).
- Price: Yahoo v8 close $661.33 = Nasdaq.com historical close $661.33 for 11-Dec-2026 (two sources). 52-w high close $677.43 on
  08-Dec-2026 (both sources).
- Consensus: Yahoo via `tools/valuation/consensus.py`, 12-Dec-2026 (single source).
