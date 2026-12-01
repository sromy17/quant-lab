# Project 4 — EMA200 Momentum Stock Basket: RESULTS

**Spec:** `SPEC.md` (frozen Mon Nov 16, 2026, before any numbers were run — no parameter was changed after seeing results).
**Run:** Nov 16, 2026, via `backtest.py` (data cached in `prices_raw.csv`, metrics in `metrics.json`, trades in `trade_log.csv`).
**Window:** Dec 31, 2015 close → Nov 13, 2026 close (latest available), $10,000 hypothetical.
**Rules as run:** monthly rebalance at month-end close; eligible = close above 200-day EMA + ≥252 days history; hold top 5 by trailing 126-day return, equal weight; unfilled slots in cash at 0%; 0.05% cost on every buy and sell; holdings drift between rebalances.

## Headline results

### Full window (2016 – Nov 2026)

| | Total return | CAGR | Sharpe | Max drawdown | Volatility |
|---|---|---|---|---|---|
| **Strategy** | **+5,189.7%** ($10k → $528,702) | **44.07%** | **1.162** | −47.85% | 37.6% |
| SPY buy-and-hold | +340.0% ($10k → $44,000) | 14.60% | 0.860 | −33.72% | 17.7% |
| Basket buy-and-hold (19 names) | +3,449.1% ($10k → $354,905) | 38.87% | 1.104 | −52.93% | 35.6% |

### In-sample half (2016–2020)

| | Total return | CAGR | Sharpe | Max drawdown |
|---|---|---|---|---|
| **Strategy** | +1,038.9% | 62.63% | 1.603 | −39.62% |
| SPY buy-and-hold | +102.0% | 15.09% | 0.841 | −33.72% |
| Basket buy-and-hold | +580.0% | 46.70% | 1.402 | −34.04% |

### Out-of-sample half (2021 – Nov 2026)

| | Total return | CAGR | Sharpe | Max drawdown |
|---|---|---|---|---|
| **Strategy** | +364.4% | 29.92% | 0.852 | −47.85% |
| SPY buy-and-hold | +117.8% | 14.19% | **0.881** | **−24.50%** |
| Basket buy-and-hold | +422.0% | 32.53% | 0.917 | −52.93% |

## Trading statistics

- **Rebalances:** 131 (monthly, Dec 31, 2015 → Oct 30, 2026)
- **Turnover:** 3.56× per year (average of buys+sells ÷ average equity)
- **Total traded:** $5,316,985 bought / $5,312,300 sold over the window
- **Total costs paid:** $5,315.30 ($631.80 in-sample, $4,683.50 out-of-sample — costs are % of notional, so they grow as the account grows)
- **Months fully invested (5/5 slots filled):** 92.4% (121 of 131). In the other months fewer than 5 names were above their EMA200 and the empty slots sat in cash.
- **Final holdings** (set at the Oct 30, 2026 rebalance; weights drifted to Nov 13): MU 17.9%, AMD 21.5%, MSFT 20.4%, CRM 19.3%, AAPL 21.0%, cash 0.0%.

## Survival bar (set in the frozen spec, applied exactly)

Bar: over the FULL window AND the out-of-sample half — Sharpe > SPY's Sharpe, max drawdown smaller than SPY's, CAGR no more than 2pp below SPY's.

| Prong | Full window | Out-of-sample |
|---|---|---|
| Sharpe > SPY | ✅ 1.162 vs 0.860 | ❌ 0.852 vs 0.881 |
| Max drawdown smaller than SPY | ❌ −47.85% vs −33.72% | ❌ −47.85% vs −24.50% |
| CAGR within 2pp of SPY | ✅ 44.07% vs 14.60% | ✅ 29.92% vs 14.19% |

**Result: the strategy FAILS the survival bar and is SHELVED. No rescue tweaks, no paper account.**

## Verdict (plain language)

- **Against SPY:** a huge **WEALTH win** and nothing else. The strategy turned $10k into ~$529k vs SPY's ~$44k. But it is **not a smoothness win** — it fell almost half (−47.9%) peak-to-trough where SPY's worst was −33.7%, it swings at roughly double SPY's volatility, and out-of-sample its Sharpe (0.852) was actually *below* SPY's (0.881). You got paid a lot for riding it, but the ride was far rougher.
- **Against just owning the basket:** the rules added something in the full window (CAGR 44.1% vs 38.9%, Sharpe 1.162 vs 1.104, drawdown −47.9% vs −52.9%) — but **out-of-sample the overlay subtracted**: basket buy-and-hold returned more (CAGR 32.5% vs 29.9%) with a better Sharpe (0.917 vs 0.852). The EMA filter did soften the basket's worst drawdown, but not enough to pay for itself after 2021.
- **The survivorship-bias caveat is the whole story.** This basket was picked in Nov 2026 with today's knowledge — every name is a company that survived and mostly thrived. Even *passively holding* the basket crushed SPY (38.9% CAGR), which proves most of the strategy's "edge" came from the stock list itself, not the EMA/momentum rules. A trader in 2016 could not have known this list. Treat the headline numbers as an upper bound that a real point-in-time universe would not have delivered.
- **Bottom line:** the reel's method, tested honestly, mostly repackages "own the decade's biggest tech winners." The trend filter did not protect capital the way Project 1's SMA filter did for SPY — drawdowns were *worse* than SPY's in both halves. Per the frozen bar: **shelved**.

## Recent ~3 months: what the model actually did (mid-Aug → Nov 13, 2026)

This was a rough stretch, and it shows exactly how the machine behaves in a momentum reversal.

**Returns over the identical window (Aug 14, 2026 close → Nov 13, 2026 close):**

| | Return |
|---|---|
| **Strategy** | **−20.18%** |
| Basket buy-and-hold | −15.66% |
| SPY buy-and-hold | −2.59% |

**Holdings and every change** (portfolio entering the window was set at the Jul 31, 2026 rebalance):

- **Jul 31, 2026 → held into mid-August:** MRVL, SNDK, MU, AMD, AMAT — a concentrated semiconductor basket, the reel's exact neighborhood. (SNDK had become eligible in early 2026 once it accumulated 252 days of post-relisting history, and the momentum rank put it in.)
- **Aug 31, 2026 rebalance → MRVL, SNDK, AMD, MU, CRM**
  - IN: **CRM** — entered top 5 (momentum rank #5, +34.2% trailing 126d)
  - OUT: **AMAT** — fell out of top 5 (momentum rank slipped to #10; still above its EMA200)
- **Sep 30, 2026 rebalance → MU, AMD, SNDK, MRVL, LRCX**
  - IN: **LRCX** — entered top 5 (rank #5, +54.0% trailing 126d)
  - OUT: **CRM** — fell out of top 5 (rank slid to #14; still above its EMA200)
- **Oct 30, 2026 rebalance → MU, AMD, MSFT, CRM, AAPL** (current holdings)
  - IN: **MSFT** (rank #3, +26.4%), **CRM** back in (rank #4, +25.2%), **AAPL** (rank #5, +23.2%)
  - OUT: **SNDK** — **fell below its EMA200** (the trend filter doing its stated job — the reel's hottest name got cut by its own rule)
  - OUT: **LRCX** — **fell below its EMA200**
  - OUT: **MRVL** — fell out of top 5 (rank #6, still above its EMA200 — one slot short)

**What the portfolio would hold right now:** applying the frozen rules to the latest close (Nov 13, 2026) — i.e., what the Nov month-end rebalance would select if it happened today — gives the **same five names currently held**: CRM (126d momentum +26.1%), AMD (+25.9%), MSFT (+24.7%), AAPL (+18.9%), MU (+7.4%). One flag: MU is barely above its EMA200 ($778.31 vs $769.57) — a small further slide puts it under the filter and out at the next rebalance.

**Read on the window:** the model rode semiconductors all the way down (−20% vs SPY's −2.6%) because the monthly rebalance + 200-day EMA reacts slowly — by the time SNDK and LRCX crossed below their EMAs on Oct 30, most of the damage was done. The October rotation into MSFT/AAPL/CRM is the filter working as designed, just late. This is the strategy's character in one quarter: it does not dodge drawdowns, it re-aims after them.

## Data caveats

- **SNDK:** no data before Feb 13, 2025 (441 trading days total) — exactly as the spec predicted. It is excluded from the basket buy-and-hold benchmark (no 2016 data exists) and could not enter the strategy until it had 252 days of history (~Feb 2026). It *was* held Jul–Oct 2026 once eligible. All other 19 universe names have complete data from Jan 2, 2014.
- Prices are yfinance split/dividend-adjusted closes (`auto_adjust=True`), cached in `prices_raw.csv` so the run is fully reproducible.
- Signal and fill use the same close (the frozen spec's convention, same as Project 1's paper system) — a mild built-in optimism. Costs are 0.05% per side; no slippage, spreads, or taxes modeled.
- The equity base for all three curves is the Dec 31, 2015 close, so the strategy (first rebalance that day) and both benchmarks cover identical ground.

## Files

- `backtest.py` — the backtest (rerunnable; reads `prices_raw.csv` cache)
- `analysis_recent.py` + `recent_window.json` — the recent-3-months analysis
- `metrics.json` — all headline metrics; `trade_log.csv` — every rebalance, holdings chosen, buys/sells/costs
- `equity_strategy.csv`, `equity_spy.csv`, `equity_basket.csv` — daily equity curves
