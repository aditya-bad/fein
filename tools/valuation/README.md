# tools/valuation: the standard valuation worksheet (roadmap stage 5)

`worksheet.py` turns one small input file of company figures into one Markdown section with the same five
blocks for every company, so deep dives produce comparable valuation outputs. It uses only the standard
library and runs on a Raspberry Pi (Python 3.7+).

Guide, worked examples, design choices and known limits: `research_notes/Templates/valuation_and_decision.md`.

## Run
```bash
python3 tools/valuation/worksheet.py --template > my_company.json     # blank input
python3 tools/valuation/worksheet.py my_company.json                  # Markdown to stdout
python3 tools/valuation/worksheet.py my_company.json -o section.md --json results.json
```
The input is JSON. Lines that start with `#` or `//` are comments. `--json` dumps every computed number, and
`tools/decision/decision_card.py` uses it as stage-5 input.

## What it outputs
| Block | What it answers |
|---|---|
| Snapshot | Market cap, EV, P/E, EV/EBITDA, P/FCF, FCF yield, NOPAT margin |
| (a) Reverse DCF | The revenue CAGR the price implies (margin flat, or moving to the base-case margin); the year-1 growth that fades to terminal; the margin needed on the base-case growth path; the IRR the price offers if the base case happens; a Gordon check on trailing FCF; the implied path year by year; and a **feasibility flag** when the path needs reinvestment above 100% of NOPAT |
| (b) Scenario DCF | Bear/base/bull (+ blow-up) DCF values, a probability-weighted value, the bear downside, P(value < price); 5-year multiples from each scenario's exit P/E next to the **DCF-consistent P/E at year 5**, and an exit-multiple gap warning; P(≥2x/3x/5x), P(≤0.5x), P(blow-up), the EV of the 5-year multiple, the median and the hurdle; **v1.3: the exit-multiple bet table** (exit P/E used vs DCF-consistent vs own median, and the EV of the 5-year multiple under each) |
| (c) Twin engine | EPS CAGR needed for 2x/3x/5x in N years at each exit P/E, and the share of the return that has to come from re-rating |
| (d) Temperature | P/E against the stock's own history (needs n ≥ 5), the sector median and the market (Nifty bands from `insight:india-valuation-forward-returns`) |
| (e) Sensitivity | Cost of equity × growth shift, and terminal growth × end margin |

## Model (one line each)
- `g_t` fades linearly from `growth` (year 1) to `growth_end` (year N). The NOPAT margin moves linearly from today's to `margin_end`.
- `FCF = NOPAT × (1 − g / ROIIC)`: growth has to be paid for (value-driver formula; `insight:flag-high-pe-context`).
- `TV = NOPAT_N × (1+tg) × (1 − tg/ROIC_T) / (r − tg)`. Equity = PV + recurring non-operating income perpetuity + non-operating assets − net debt.
- `EPS_t` scales with operating NOPAT + recurring other income. Treasury income on net cash is held flat.
- 5-year multiple = (EPS₅ × exit P/E + distributed FCF per share) ÷ price. Set `"exit_pe": "dcf"` to use the DCF-consistent multiple instead.
- 5-year probabilities: each scenario gets a lognormal spread (σ = `dispersion`, default 0.30) and the blow-up is a point mass.

## Defaults
| | India | US |
|---|---|---|
| Cost of equity | 12.5% (range 12–13%) | 9.5% (range 9–10%) |
| Terminal growth | 5.0% | 3.0% |
| Hurdle (index CAGR) | 12% | 8% |

## Input rules that matter
- `shares` must use the same scale as the money units: ₹ cr goes with shares in crore, $M with shares in millions.
- `net_debt` is negative for net cash. Leave out lease liabilities when rent sits inside the margin you use (Indian pre-Ind AS 116 EBITDA; US retailers with occupancy in COGS).
- Use the **economic** margin: pre-Ind AS 116 for Indian retailers, core (ex other income) for cash-rich companies, and after SBC.
- Every input needs a source tag or an `[EST]` with its method in `notes` (stock-research-analyst rule).
- **Holdco-like stocks (v1.2, 2026-11-23):** put a listed stake (post-tax, after any discount you assume) in `non_operating_value` and set `non_operating_growth` (or per-scenario `nonop_growth`). The 5-year multiple then adds the stake at year 5 to EPS₅ × exit P/E, and the DCF-consistent P/E leaves the stake out. Without the key, behaviour is unchanged. Example: `live/SUNFLAG.json` (plus the steel-only stub `live/SUNFLAG_stub.json`).

## v1.3 (2026-11-23, lesson L34): cash tax, reinvestment realism, exit-multiple bet
All three are optional or display-only. With no new inputs, every number is unchanged: all 9 example and live files
were regression-tested, and the Markdown is identical except for the version string and the new exit-bet table,
while the JSON keeps every old key with the same value.
- **Cash tax.** `cash_tax_rate`, or `deferred_tax_share` (deferred tax ÷ total tax expense, so cash = book × (1 − share)),
  plus an optional `cash_tax_rate_end` (year N and the terminal value; defaults to the year-1 rate).
  - FCF_t += NOPAT_t × (t_book − t_cash,t) ÷ (1 − t_book), and the terminal value carries the same term at the end rate.
  - EPS stays on book tax. The cash benefit therefore reaches the 5-year multiple only through `payout_of_fcf`.
  - Use it for capex-heavy filers with accelerated or bonus depreciation. Remember that the annual deferral shrinks once
    capex ≈ D&A and stops growing, so fade it unless you can show otherwise.
- **Reinvestment realism.** `incremental_roic_5y`, or `roic_history` `[{fy, nopat, invested_capital}]` (ΔNOPAT ÷ ΔIC
  over the last ≤6 points).
  - The worksheet then solves the **ROIIC the price implies** on the base path and flags any ROIIC used or implied
    that is more than 5 pts from history.
  - For cyclicals, use a full-cycle window and add impairments back: Kirby's 2022→25 window gives 128%, the
    cross-cycle window 11.7%.
- **Exit-multiple bet (always on, L21).** For each scenario it shows the exit P/E used, the DCF-consistent P/E at
  year 5 and the own median P/E (n ≥ 5), plus the EV of the 5-year multiple at each of the three. It is display only:
  the decision card's EV gate still uses the stated exit.
- Example: `tools/decision/calibration_2026-11-23/US-KEX_v13.json`.

### v1.3.1 additions (2026-11-25, L44) — display only; old inputs give identical numbers (`tests/test_worksheet.py`)
- **Core EPS (optional).** `base.core_eps`, or `base.exceptional_items_cr` / `base.other_income_cr` (pre-tax, money
  units, gains positive; top-level keys also accepted). Core PAT = PAT − (exceptional + other income) × (1 −
  `core_adj_tax_rate`, default `tax_rate`); PAT is already after interest. Block (d) adds a core-EPS P/E row and a
  "Trailing P/E vs core P/E" line, with a **warning when they differ by more than 25%**. Valuation, twin engine and
  card inputs are unchanged.
- **DCF value below net debt.** When a scenario's equity DCF is ≤ 0 (today, or at year 5 via the DCF-consistent
  P/E), the worksheet prints in plain words "DCF value below net debt — EV above 1x is an exit-multiple bet (L21,
  L44)" next to the negative values / n/a cells, and the JSON carries `scenarios.dcf_below_net_debt`.

## v1.4 (2026-12-03, backlog #15; L53, L64, L68): per-year EPS/cash path, capex step, basis warning
All optional. Old inputs give the same numbers and the same Markdown/JSON apart from the version string; the only
other change is the new basis warning, which fires on 4 stored live files (AUTOAXLES, HARSHA, INDIACEM, SHK: base EPS
>25% from `eps_normalised`). Regression fixtures made by v1.3.1 before the change: `tests/fixtures/v131_baseline/`
(`tests/test_worksheet_v14.py`). Example (illustrative, TEST MATERIAL): `examples/CHENNPETRO_v14_path.json`.
- **`eps_path`** (per scenario, or `base_case`; an explicit `base_case` inherits the `base` scenario's v1.4 keys unless
  it sets its own): EPS for years 1..L (L ≤ `years`), e.g. `[230, 150, 125]`. In those years NOPAT is backed out with
  the model's own EPS↔NOPAT ratio `(NOPAT₀ + OI₀) ÷ (EPS₀ − treasury/share)`, so the EPS you type is the EPS shown.
  After year L the margin moves linearly from the path's year-L margin to `margin_end` by year N (revenue keeps the
  growth path), and the terminal value follows as before. Use it for abnormal start years (cycle peaks, one-off cost
  bridges such as L53's ESOP/intangible costs) with base EPS and `nopat_margin` on the **normalised** basis.
- **`excess_cash_path`** (per case): per-share cash beyond normal earnings in years 1..L (a peak-year windfall, a one-off
  true-up; negative = a one-off outflow). Added to FCF in the DCF. In years 1–5 it counts **1:1 per share in the 5-year
  multiple** (whether paid out or held), never multiplied by the exit P/E, and it is left out of the retained FCF behind
  the DCF-consistent P/E so it is not counted twice. EPS is unchanged.
- **`capex_step`** (per case, or top level = default for every case; `null` in a case opts out; a list is allowed):
  `{"year": 1, "years": 3, "per_share": 50.9, "eps_uplift": 10, "uplift_from": 4}` = extra capex of 50.9/share in each
  of years 1–3 (on top of the growth reinvestment g ÷ ROIIC), counted like negative excess cash (FCF and 1:1 in the
  5-year multiple). Optional `eps_uplift` adds that EPS per share from `uplift_from` (default: the year after the
  step) to year N and the terminal value; it is not applied inside `eps_path` years. The window must fit inside N.
- **Basis check (warning only):** `nopat_margin_basis` (top level) and `base.eps_basis`: `"trailing"` or
  `"normalised"`. When not given they are inferred (margin from `base.ebit` = trailing; a given margin >25% from the
  trailing EBIT margin = normalised; base EPS within 5% of PAT/shares or price/`pe_trailing` = trailing, else within
  5% of `eps_normalised` = normalised). The Input-notes section prints **"Warning (v1.4, L68): normalised margin ≠ base
  EPS basis — check L68"** when the two bases differ, or when base EPS is >25% from `eps_normalised`; the JSON carries
  `basis_check`. CHENNPETRO's run 1 (normalised 2% margin with TTM EPS 384.5) would have been caught.
- Rows (a)4–5 (margin needed, IRR) and the implied ROIIC, the base projection and the sensitivity tables use the base
  case's per-year inputs; the three growth questions in (a) do not. A "Per-year inputs" table under (b) shows each
  case's explicit years. Known limit (unchanged since v1.0): with a stated exit P/E, retained normal FCF is not in the
  5-year multiple, so above-normal EPS in path years reaches it only through `payout_of_fcf`.

## Bank / NBFC mode (v1.1, 2026-11-22)
Lenders are valued on book and ROE, not revenue/EBIT/FCF. Put `"mode": "bank"` in the input
(`worksheet.py --template --mode bank` prints the template); `bank.py` does the work and returns the same result
keys, so `decision_card.py` reads it unchanged.
- Book is **fully diluted** first (`dilution`: warrant/QIP shares and the cash still to come; `book_adjustments`:
  money already in reserves, e.g. warrant subscriptions).
- (a) ROE needed forever `g + P/B × (CoE − g)`; ROE needed for N years then only CoE; **implied CoE at today's ROE**
  `g + (ROE − g) ÷ P/B`; justified P/B on the base case; base-case IRR.
- (b) Residual-income scenarios: ROE fades linearly `roe_start → roe_end`; `B_t = B_(t-1)(1 + ROE_t(1 − payout))`;
  `TV = (ROE_T − CoE)·B_N ÷ (CoE − g)`; 5-yr multiple = (BVPS₅ × exit P/B + dividends) ÷ price, next to the
  RIM-consistent P/B at year 5 (`"exit_pb": "rim"` uses it).
- (c) twin engine on book; (d) P/B vs own history (`pb_history`, n ≥ 5) and peers (`sector_pbs`); (e) book stress
  (+1/2/3/5% loan loss as % of book, leverage); (f) CoE × long-run ROE grid and justified P/B.
- Example: `examples/FEDERALBNK.json` (dry run, TEST MATERIAL).

### Bank mode v1.2 (2026-11-25, L41) — all optional; old inputs give identical results (`tests/test_bank.py`)
- `cet1_book` (per share; CET1 capital from Pillar 3 DF-11 ÷ shares = net worth less DTA, intangibles, other
  deductions): P/CET1, the ROE required forever on CET1 book, today's ROE and implied CoE on that basis, and a
  side-by-side table of 5-year multiples with the exit multiple applied to CET1 book (`exit_p_cet1` per scenario, a
  number or `"rim"`; default = the scenario's exit P/B, which is harsh and labelled so). The deduction gap per share
  is constant unless `cet1_gap_runoff_years` is set. RIM value is basis-independent (clean surplus); a bound "value
  if the deductions are worth nothing" is printed. `book_basis: "cet1"` makes the CET1 multiples the primary outputs
  that the decision card reads.
- Scenario-only dilution: a `dilution` entry with `"scenarios": ["bear"]`, `"year": k` and `shares` (or `cash_in` +
  `issue_price`) is applied only in those cases, at the end of year k, per existing share; the book change enters
  the per-share RIM value as a dirty-surplus term. Entries without `scenarios` stay up-front (v1.1).
- Non-linear ROE path: `roe_path: {"shape": "j", "trough": -0.04, "trough_year": 2, "recover_by": 6, "power": 0.6}`
  (power < 1 fast early recovery, > 1 slow start) or an explicit yearly list (later years interpolate to `roe_end`).
  Terminal ROE is always `roe_end`.
- Tests: `python3 -m unittest discover -s tools/valuation/tests`.

## Examples (TEST MATERIAL, no verdict)
`examples/VMM.json`, `examples/CUMMINSIND.json` and `examples/FIVE.json` take their figures from the three practice deep dives. Their outputs are `examples/*_worksheet.md` and `*_worksheet.json`. `examples/SYNTHETIC.json` is a **fictional** company that only exists to test the code path where every gate clears.
