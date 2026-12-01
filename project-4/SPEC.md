# Project 4 — EMA200 Momentum Stock Basket ("the reel strategy")

**Status: SPEC FROZEN — Mon Nov 16, 2026, before any numbers were run.**
Origin: Shravan saw a reel (Nov 16, 2026) of a young swing trader whose method is:
only trade stocks above their 200-day EMA, follow momentum, nothing dead below the
EMAs — concentrated in names like Micron (MU), Marvell (MRVL), SanDisk (SNDK).
Question: can we build a model like that and test it with less money?
This project tests a disciplined, rules-only version of that idea. No parameter
changes after results are seen; any variant is a new project (per The Rules).

## Universe (fixed at freeze time)
Liquid US large-cap momentum names, chosen on liquidity + long price history,
NOT on recent performance. 20 names:
AAPL, MSFT, NVDA, AVGO, AMZN, GOOGL, META, TSLA, NFLX, CRM,
ORCL, QCOM, TXN, AMD, MU, MRVL, LRCX, AMAT, KLAC, SNDK

**Survivorship bias — stated plainly:** this basket was picked in Nov 2026 with
today's knowledge. Every name is a company that survived and mostly thrived.
A trader in 2016 could not have known this list. Backtest results will therefore
be FLATTERED versus any honest point-in-time universe. Treat any win as an
upper bound, not an expectation.

**SNDK data caveat:** SanDisk was acquired by Western Digital in 2016 and only
re-listed as a standalone ticker in Feb 2025. It has no continuous history for
most of the test window, so under the eligibility rule below it simply cannot
enter the portfolio until it has 252+ trading days of its own history
(~2026). That is the honest outcome: the reel's hottest name is untestable
over the full window, and the spec does not bend to include it.

## Frozen rules
1. **Data:** daily closes (split/dividend-adjusted) via yfinance, pulled from
   2014-01-01 for indicator warm-up. **Test window: 2016-01-01 through the
   latest available close (Nov 13, 2026 at freeze time).**
2. **Trend filter (eligibility):** a name is eligible at a rebalance date only
   if its close that day is **above its 200-day EMA** (pandas ewm, span=200,
   adjust=True) — EMA per the reel, NOT the SMA200 used in Project 1.
3. **History requirement:** eligible only with >= 252 trading days of history
   and a computable 126-day momentum (this is what excludes SNDK early on).
4. **Momentum rank:** trailing 126-trading-day total return, highest first.
5. **Portfolio:** hold the **top 5** eligible names, **equal weight (20% each)**.
   If fewer than 5 names are eligible, the unfilled slots stay in **cash (0%)**.
6. **Rebalance:** monthly, on the **last trading day of each month**. Signal
   computed on that day's close; trades execute at that same close (same
   convention as Project 1's paper system).
7. **Exit/fill rule (frozen choice):** the portfolio is fully re-ranked at each
   rebalance. A held name that is below its EMA200 or out of the top 5 is sold;
   proceeds go to the **next-ranked eligible name** (i.e., the new top 5),
   NOT to cash — cash only results from rule 5's unfilled slots.
8. **Costs:** 0.05% of traded notional on every buy and every sell (Project 1's
   convention). Report total turnover and total costs paid.
9. **Cash return:** 0%. Dividends are inside adjusted closes.
10. **Starting capital:** $10,000 hypothetical for comparability with Projects
    1-2 (paper-account size, if it survives, is decided separately at $2,000).

## Benchmarks
- **SPY buy-and-hold**, same window, same $10,000.
- **Basket buy-and-hold:** equal-weight buy-and-hold of the universe names that
  have full-window data from 2016-01-01 (SNDK excluded — no 2016 data exists;
  noted, not hidden). No rebalancing.

## Report (all required, no cherry-picking)
Total return, CAGR, Sharpe (daily returns, rf=0, annualized), max drawdown,
annualized volatility, turnover (x per year), total costs, % of months fully
invested, number of rebalances, and the final holdings. Split the window at
2021-01-01 into in-sample (2016-2020) and out-of-sample (2021-2026) halves and
report the headline metrics for both, like Projects 1-2.
**Verdict language (mandatory):** state plainly whether this is a WEALTH win
(beats benchmarks on return), a SMOOTHNESS win (better Sharpe/drawdown but not
return), or NEITHER — against each benchmark separately.

## Survival bar (set before running)
SURVIVES only if, over the FULL window AND the out-of-sample half:
Sharpe > SPY Sharpe, max drawdown smaller than SPY's, and CAGR no more than
2 percentage points below SPY's CAGR. Anything less = shelved, no rescue tweaks.
If it survives: start a $2,000 hypothetical paper account under these exact
rules alongside Project 1's, first rebalance at the Nov 30, 2026 close,
logged in the paper-trading journal. Real money stays behind ALL existing
gates (backtest + 3 months paper + joint review + Fidelity policy check) and
the Dec 15 single-stock revisit. Nothing in this project changes that.

## Amendment — Nov 16, 2026 (paper-start timing only)
Shravan, same day: do not wait for the Nov 30 rebalance. If the backtest meets
the survival bar, the $2,000 paper account starts immediately at the next
available close, entering the current top-5 per the frozen rules; monthly
rebalances continue from there. The Dec 15 date remains only the separate
real-money single-stock revisit and never gated research/backtest/paper.
No strategy rule or survival-bar term is changed by this amendment.
