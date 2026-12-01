# Project 1 — "The 200-Day Question": Results

*Run Oct 24, 2026, exactly to the frozen spec in the Research Brief (§7). Script: `project1_200day.py` (plain pandas, regenerates everything from `../data/spy_daily.csv`). Data: SPY daily, dividend-adjusted, 2000-01-01 to 2026-10-23 for evaluation; 1999 used only to warm up the moving averages.*

## Hypothesis

Trend following's documented value is mostly **drawdown reduction**, not extra return: sit out the worst declines, give up some return in choppy markets as the price of that insurance. We tested that claim — not a money printer.

## Frozen rule and protocol

- **Rule:** hold SPY on day *t* if the close on day *t−1* was above its SMA(*N*) through *t−1*; otherwise hold cash at 0%. Signal strictly lagged one day (position = signal shifted by 1 — no lookahead by construction).
- **Variants:** *N* = 200 (primary), 150 and 250 (robustness, identical rules). Nothing was tuned; these are the only 3 variants that exist.
- **Costs:** 0.05% charged on every switch, in or out.
- **Windows, fixed in advance:** in-sample 2000–2015, out-of-sample 2016–2026, plus full period. Benchmark is buy-and-hold SPY on identical windows.
- **Metrics:** CAGR, annualized volatility, Sharpe ratio (**0% risk-free** assumed, for simplicity), maximum drawdown, % of days invested, switch count, total costs (summed daily cost charges, % of equity).

## Results

| Strategy | Window | CAGR % | Vol % | Sharpe | Max DD % | % invested | Switches | Costs % |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Buy & Hold | IS 2000–2015 | 3.99 | 20.21 | 0.29 | −55.19 | 100.0 | 0 | 0.00 |
| Buy & Hold | OOS 2016–2026 | 14.80 | 17.68 | 0.87 | −33.72 | 100.0 | 0 | 0.00 |
| Buy & Hold | Full 2000–2026 | 8.22 | 19.23 | 0.51 | −55.19 | 100.0 | 0 | 0.00 |
| SMA150 | IS 2000–2015 | 2.10 | 11.14 | 0.24 | −34.19 | 67.0 | 180 | 9.00 |
| SMA150 | OOS 2016–2026 | 10.35 | 11.75 | 0.90 | −21.65 | 82.9 | 70 | 3.50 |
| SMA150 | Full 2000–2026 | 5.35 | 11.39 | 0.51 | −34.19 | 73.4 | 250 | 12.50 |
| **SMA200** | IS 2000–2015 | 2.94 | 11.28 | 0.31 | −28.45 | 68.3 | 130 | 6.50 |
| **SMA200** | **OOS 2016–2026** | **11.29** | **11.83** | **0.96** | **−20.68** | 83.4 | 54 | 2.70 |
| **SMA200** | Full 2000–2026 | 6.23 | 11.51 | 0.58 | −28.45 | 74.4 | 184 | 9.20 |
| SMA250 | IS 2000–2015 | 3.72 | 11.48 | 0.38 | −23.91 | 69.4 | 94 | 4.70 |
| SMA250 | OOS 2016–2026 | 10.76 | 12.25 | 0.90 | −22.46 | 84.9 | 56 | 2.80 |
| SMA250 | Full 2000–2026 | 6.50 | 11.80 | 0.59 | −23.91 | 75.6 | 150 | 7.50 |

![Equity curves and drawdowns, SMA200 vs buy-and-hold](equity_curves.png)

## Verdict: SURVIVES — on the Sharpe prong, with eyes open about the trade

The pre-defined test, out-of-sample: the filter passes if **(a)** its Sharpe matches/beats buy-and-hold's, **or (b)** it cuts max drawdown by ≥15 points while giving up ≤2 points of CAGR — **and** the story is broadly the same at 150 and 250 days.

- **Prong (a): PASS.** SMA200 OOS Sharpe **0.96 vs 0.87** for buy-and-hold. The 150 and 250 variants also pass (0.90 and 0.90) — the robustness condition holds; this is not a magic-parameter artifact.
- **Prong (b): FAIL, stated plainly.** The OOS drawdown cut is 13.0 points (−20.7% vs −33.7%), short of the 15-point bar, and the CAGR give-up is 3.5 points, over the 2-point bar. The filter survives on risk-adjusted return, not on the drawdown test as written.
- **Trial count:** exactly 3 variants, all specified before the run, zero post-hoc tuning. All three are logged in `~/workspace/quant-lab/trial-ledger.csv`.

## Honest observations

1. **The insurance pays in real crashes.** In calendar 2008 the filter lost **−4.1%** while buy-and-hold lost **−36.8%**; across the IS window it cut max drawdown from −55% to −28%. That is the entire case for the strategy, and it's real.
2. **The premium is paid in whipsaws and V-recoveries.** 2015–2016: filter +5.2% vs buy-and-hold +13.4%. COVID 2020: +9.6% vs +18.3% — it exited during the crash but the recovery was so fast it re-entered late and missed much of the rebound. Choppy, sideways markets are where this rule bleeds slowly.
3. **The Sharpe win is a smoothness win, not a wealth win.** Out-of-sample the filter gave up ~3.5 points of CAGR *every year* (11.3% vs 14.8%) in exchange for roughly two-thirds the volatility. Compounded over a decade, buy-and-hold ends far richer; the filter ends far calmer. Which is "better" is a question about the investor's drawdown tolerance, not about the backtest. Note also that the OOS era (2016–2026) was a mostly-bull market with short, sharp crashes — a relatively kind regime for a trend exit; a long sideways grind would tax it harder.
4. **Slower is cleaner.** SMA150 switched 250 times over the full period (12.5% in cumulative cost charges) for a *worse* result than SMA200 (184 switches). More sensitivity bought nothing.

## Caveats

- Cash earns 0% by design (the spec's v1 choice); parking cash in T-bills would flatter the strategy slightly.
- Costs are a flat 0.05%/switch assumption — realistic for SPY spreads plus slippage, but an assumption, not a measurement.
- Environment note: the project venv was missing matplotlib despite the setup notes; it was installed into the venv before the run. No spec or methodology change resulted.

**Next step per the Brief:** Project 2 — time-series momentum across a diversified ETF basket, the form the literature actually supports. Not started; Project 1 review comes first.
