# Project 2 — Diversified Time-Series Momentum: Results

*Run Oct 24, 2026, exactly to the frozen spec (the diversified TSMOM design previewed in the Research Brief §7). Script: `project2_tsmom.py` (plain pandas, share accounting; regenerates everything, including the data download). Data: 9 ETFs, daily dividend-adjusted closes via yfinance, aligned on the common calendar — 5,212 trading days, zero rows lost to alignment (all nine share the NYSE calendar once the youngest, DBC, exists).*

## Hypothesis

Project 1 found the single-asset version of trend to be a smoothness win, not a return win. The literature (Moskowitz, Ooi & Pedersen 2012; Hurst, Ooi & Pedersen 2017) says the effect actually lives in the **diversified** version: many imperfectly correlated markets, each following its own trend, sized by volatility. If that's true, a 9-ETF time-series momentum portfolio should deliver balanced-portfolio returns with crash insurance — beating a 60/40 and an always-invested equal-weight portfolio of the *same assets* on a risk-adjusted basis, while cutting the equity drawdown. That is the claim tested here. Not a money printer.

## Frozen rule and protocol

- **Universe (fixed):** SPY, EFA, EEM (equities); IEF, TLT, LQD (bonds); DBC, GLD (commodities/gold); VNQ (real estate).
- **Trading start: 2007-02-28** — the first month-end where every asset has a full 12-month lookback (DBC, the youngest ETF, first trades 2006-02-06).
- **Signal:** at each month-end, per asset: trailing lookback return (adjusted closes) > 0 → long; otherwise cash (0%). **Long/flat only — a deliberate deviation from the original paper**, which is long/short across 58 futures markets with portfolio-level volatility targeting and leverage. This is the unleveraged, retail-realistic variant, and the deviation is stated rather than hidden.
- **Execution:** signal computed on the month-end close; positions are set at that close and earn returns starting the next trading day. No lookahead.
- **Sizing:** weight_i = (1/9) × min(1, 0.15 / σ_i), σ_i = annualized vol of asset i's trailing 63 trading days at the rebalance date. Remainder is cash at 0%. No leverage. Share accounting: holdings drift between monthly rebalances; weights reset only at rebalances.
- **Costs:** 0.05% × turnover at every rebalance, turnover = Σ|Δweight_i| against the drifted pre-trade weights. Benchmarks pay the same cost model at their rebalances (including the initial allocation), for symmetry.
- **Variants:** 12-month lookback (252d) is primary; 6-month (126d) and 10-month (210d) are pre-specified robustness variants, identical in every other respect. Nothing was tuned; these are the only 3 variants that exist.
- **Windows, fixed in advance:** in-sample = trading start (2007-02-28) → 2015-12-31; out-of-sample = 2016-01-01 → 2026-10-23; plus full period.
- **Benchmarks (identical windows):** buy-and-hold SPY; 60/40 SPY/IEF rebalanced monthly; **equal-weight buy-and-hold of the same 9-asset universe, rebalanced monthly** — the control that separates "diversification did it" from "the signal did it."
- **Metrics:** CAGR, annualized volatility, Sharpe ratio (**0% risk-free** assumed, for simplicity), maximum drawdown, average % of capital invested, annual turnover, total costs (summed cost charges as % of window-start value).

## Results

| Strategy | Window | CAGR % | Vol % | Sharpe | Max DD % | Avg invested % | Ann. turnover ×/yr | Total costs % |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **TSMOM-12M** | IS 2007–2015 | 4.49 | 5.58 | 0.82 | −6.58 | 62.3 | 1.36 | 0.77 |
| **TSMOM-12M** | **OOS 2016–2026** | **4.00** | **6.12** | **0.67** | **−14.28** | 61.0 | 1.57 | 0.98 |
| **TSMOM-12M** | Full 2007–2026 | 4.22 | 5.88 | 0.73 | −14.28 | 61.6 | 1.47 | 2.21 |
| TSMOM-6M | IS 2007–2015 | 4.43 | 5.50 | 0.82 | −6.58 | 57.1 | 1.87 | 1.07 |
| TSMOM-6M | OOS 2016–2026 | 4.89 | 5.72 | 0.86 | −13.66 | 60.8 | 2.06 | 1.45 |
| TSMOM-6M | Full 2007–2026 | 4.68 | 5.62 | 0.84 | −13.66 | 59.1 | 1.98 | 3.20 |
| TSMOM-10M | IS 2007–2015 | 4.01 | 5.64 | 0.73 | −6.65 | 60.0 | 1.46 | 0.82 |
| TSMOM-10M | OOS 2016–2026 | 4.12 | 5.69 | 0.74 | −11.16 | 59.9 | 1.85 | 1.19 |
| TSMOM-10M | Full 2007–2026 | 4.07 | 5.66 | 0.73 | −11.16 | 60.0 | 1.67 | 2.50 |
| BH SPY | IS 2007–2015 | 6.49 | 21.66 | 0.40 | −55.19 | 100.0 | 0.11 | 0.05 |
| BH SPY | OOS 2016–2026 | 14.80 | 17.68 | 0.87 | −33.72 | 100.0 | 0.00 | 0.00 |
| BH SPY | Full 2007–2026 | 10.98 | 19.57 | 0.63 | −55.19 | 100.0 | 0.05 | 0.05 |
| 60/40 | IS 2007–2015 | 6.61 | 11.60 | 0.61 | −32.60 | 100.0 | 0.35 | 0.17 |
| 60/40 | OOS 2016–2026 | 9.36 | 10.46 | 0.91 | −21.29 | 100.0 | 0.20 | 0.18 |
| 60/40 | Full 2007–2026 | 8.12 | 10.99 | 0.77 | −32.60 | 100.0 | 0.27 | 0.49 |
| EW universe | IS 2007–2015 | 4.14 | 13.09 | 0.38 | −35.16 | 100.0 | 0.49 | 0.25 |
| EW universe | OOS 2016–2026 | 7.57 | 9.57 | 0.81 | −20.60 | 100.0 | 0.28 | 0.23 |
| EW universe | Full 2007–2026 | 6.01 | 11.29 | 0.57 | −35.16 | 100.0 | 0.38 | 0.58 |

![Equity curves and drawdowns, TSMOM-12M vs the three benchmarks](equity_curves.png)

## Verdict: DOES NOT SURVIVE — the insurance works, the bill is too high

The pre-defined test, out-of-sample, for the 12-month variant — all three prongs must pass:

- **Prong (a): FAIL.** Sharpe **0.67**, below both the 60/40 (**0.91**) and the equal-weight universe control (**0.81**). The second comparison is the damning one: it holds the *same nine assets* with *no signal at all*, and it beat the strategy risk-adjusted out-of-sample. Whatever the timing rule added in this era, it was less than what it cost.
- **Prong (b): PASS, by a mile.** Max drawdown **−14.28%** vs SPY's **−33.72%** — 19.4 points shallower against an 8-point bar.
- **Prong (c): FAIL.** CAGR **4.00%** vs the 60/40's **9.36%** — a 5.37-point give-up against a 2-point allowance.
- **Robustness:** prong (b) holds for every lookback (drawdown cuts of 20.1, 22.6, and 19.4 points for 6M/10M/12M). Prong (a) fails against the 60/40 at every lookback (0.86 / 0.74 / 0.67 vs 0.91); the 6-month variant does edge the EW control (0.86 vs 0.81) while the 10M and 12M do not. Prong (c) fails at every lookback too. Same story in outline — diversification plus trend reliably truncates crashes at all three speeds — and the same failure: in the 2016–2026 regime the truncation wasn't worth its price.
- **Trial count:** exactly 3 variants, all specified before the run, zero post-hoc tuning. All three are logged in `~/workspace/quant-lab/trial-ledger.csv` (trials 4–6).

## Honest observations

1. **2008 is why this strategy family exists.** Calendar 2008: **+0.75%** for TSMOM-12M vs −36.79% (SPY), −18.02% (60/40), −17.39% (EW). Across the full peak-to-trough window (Oct 2007 → Mar 2009) it returned **+2.53%** while SPY lost −54.77%. Equity trends rolled over through 2008 and the rule simply left — into cash and the assets still trending up (bonds, gold). In-sample, its worst drawdown across a window containing the GFC was −6.6%. No benchmark comes close.
2. **2022 is the second exhibit — and the one where bond and equity trends diverged from the 60/40's assumptions.** Stocks and bonds fell *together*; the 60/40 lost −16.66% because its "diversifier" was correlated with the thing it was diversifying. The strategy exited bonds on their own broken trends and lost only **−3.27%**. Note the honest footnote: it still lost money, and with 2022 inflation near 8%, its *real* return was roughly −10% — long/flat can hide in cash, but 0% cash is not a shelter from inflation.
3. **2020 shows the speed limit.** The COVID crash took 23 trading days. A monthly signal with a 12-month lookback was still long when it started (trailing trends were positive in February) and lost **−12.43%** across the crash window — far better than SPY's −33.40%, but a real hit — then exited at the March month-end and missed the V-shaped recovery: calendar 2020 finished **−0.43% vs +18.33%** for SPY. Slow signals truncate slow bears and donate back fast recoveries. That trade is structural, not a bug.
4. **Whipsaw years are the premium payments.** 2018: −6.76%, *worse than buy-and-hold SPY* (−4.57%) — a choppy year of false trend flips (February vol spike, Q4 selloff, partial recoveries). 2015: −0.68% vs +1.23%. Sideways markets make monthly trend rules buy strength and sell weakness repeatedly, a few tenths at a time.
5. **The in-sample → out-of-sample flip is the lesson of the project.** In-sample (2007–2015, GFC-dominated), the strategy beat every benchmark on Sharpe (0.82 vs 0.61 / 0.38 / 0.40) and humiliated them on drawdown. Out-of-sample (2016–2026: one fast crash, one inflation bear, and a long bull market in between), the ranking inverted. Nothing about the rule changed; the regime did. A backtest window anchored by a once-in-a-generation grinding bear will flatter any crash-avoidance system — which is exactly why the split was fixed in advance and the OOS numbers are the verdict.
6. **Costs are not the explanation.** OOS cost drag was ~0.09%/year (turnover ≈ 1.6×/yr). The strategy's problem is opportunity cost — averaging ~39% in 0% cash and being late back in — not friction.
7. **Lower risk alone doesn't rescue it.** The strategy ran at ~6% volatility vs the 60/40's ~10.5% OOS, and much of the CAGR gap is simply smaller exposure. But Sharpe already prices that in, and Sharpe still lost to the 60/40 out-of-sample. Scaled up to 60/40-like risk, the same return stream would still trail on the evidence of this window (with worse drawdowns than shown). The correct summary: in this era, the crash insurance cost more than the crashes.

## Known weaknesses (stated, not buried)

- **ETF-universe survivorship-lite.** These nine ETFs were chosen in 2026 *knowing* they all still exist and matter. The mitigant: every one of them already traded by February 2006, and trading doesn't start until February 2007 — no asset enters on future information. But a 2007 investor choosing nine ETFs would not have known these were the keepers, and failed/merged funds of the era are silently absent.
- **Short in-sample window, one-crisis dominated.** IS is 8.8 years and its story is essentially "the GFC happened." IS results should be read as a case study, not a distribution.
- **Monthly frequency = few independent bets.** ~237 rebalances, but 12-month lookback signals overlap heavily; the number of genuinely independent trend decisions is a few dozen. All Sharpe comparisons carry wide error bars, and this write-up's confident tone about differences of ±0.1 Sharpe should be discounted accordingly.
- **Long/flat ≠ the original paper.** MOP (2012) is long/short — historically, shorts contributed a large share of crisis profits (2008, 2022) — and it volatility-targets the *portfolio* with leverage. This variant can only cap weights *down*, never scale up, and holds cash instead of profiting from downtrends. It is a translation of the idea into an unleveraged brokerage account, not a replication.
- **Cash earns 0%.** Real cash (T-bills) yielded ~0–2% for most of OOS but 4–5% in 2023–2025. Crediting cash at T-bill rates would add roughly half a point of CAGR to the strategy over the OOS window — it narrows prong (c)'s failure but does not flip any prong.
- **Taxes and the investor's actual account are ignored**, as in Project 1; monthly turnover of ~1.6×/yr would generate mostly short-term gains in a taxable account.

**Next step per the Brief:** none automatic. Project 2 is complete and the strategy does not advance: under The Rules, a system that fails its pre-registered survives test does not go to paper trading. The two projects together have produced a clean map of what trend following is and isn't worth in ETF form — drawdown truncation is real (2008, 2022), return enhancement in a bull regime is not (2016–2026). Any Project 3 needs a new hypothesis stated in advance, not a rescue mission for this one.
