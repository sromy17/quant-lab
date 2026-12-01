# Quant Lab — Research Brief

*Prepared Oct 24, 2026. The evidence base, the map, the tooling, and the first project. The companion file "Quant Lab - The Rules.md" holds the guardrails — read it before touching anything.*

## The verdict up front

Discretionary day trading (the Robinhood futures content) is a negative-expectation game for essentially everyone who tries it — that's not opinion, it's what full-population regulator and exchange data shows. Quantitative/systematic trading is a different activity: you write a rule, you test it against history with the costs charged and the cheating removed, and you only ever risk money after the rule survives testing and months of paper trading. Done this way it's a legitimate skills project that compounds into a Fidelity Asset Management career. Done the social-media way, it's a way to donate your townhouse fund to faster people. This brief is the case for the first version.

## 1. What quantitative analysis actually is

**Discretionary trading:** a human watches charts and makes in-the-moment decisions. The "strategy" lives in someone's head, changes with their mood, and can never be tested — you can't re-run last Tuesday with a different feeling. This is what the outcome studies below measure, and it's what the futures influencers sell.

**Systematic/quantitative trading:** every decision is a written rule that code executes identically every time.

- A *hypothesis* ("assets in an uptrend tend to keep drifting up for a while") stated before testing.
- A *rule* precise enough that two people coding it independently get the same trades.
- A *backtest*: the rule run over historical data, with commissions, spread, and slippage charged, and with the information set restricted to what was knowable at the time.
- *Risk rules* decided in advance: position size, maximum drawdown tolerance, when the system gets shut off.
- *Forward validation*: paper trading (simulated, real-time) before any real money, because a backtest only proves the rule fit the past.

The quant's edge, when one exists, is never a secret pattern. It's a small statistical tilt, harvested boringly, plus the discipline not to override the system. If a strategy can't survive being written down and tested, it isn't a strategy.

## 2. The evidence on retail trading outcomes

These are the strongest datasets that exist — complete exchange/regulator populations, not surveys of volunteers.

**Brazil — futures day trading (the exact product in the videos).** Chague, De-Losso & Giovannetti, *"Day Trading for a Living?"* (Univ. of São Paulo / FGV working papers, 2019–2020). They obtained regulator data on **all 19,646 individuals who began day trading Brazilian equity-index futures between 2013 and 2015** (then the world's third-largest such market). Of the 1,551 who persisted for more than 300 trading days — the committed ones, not the tourists — **97% lost money**. Only 1.1% earned more than the Brazilian minimum wage; only ~0.5% earned more than a bank teller's starting salary, and they did so with violent daily swings (the single best trader averaged ~$310/day with a standard deviation of ~$2,560). The authors' killer finding: **no evidence of learning**. Performance did not improve with experience, and the longer people persisted, the *worse* the success rate got.

**Taiwan — the complete stock exchange, 1992–2006.** Barber, Lee, Liu & Odean, *"The Cross-Section of Speculator Skill"* (Journal of Financial Markets, 2014). Roughly 450,000 day traders per year. In a typical six-month period, **more than 80% of day traders lost money**. In aggregate, day traders' returns were negative after fees. A genuinely skilled minority exists — but it is **fewer than 1% of all day traders** (about 4,000 people) who could predictably and reliably earn positive abnormal returns net of fees, identifiable only in hindsight from years of records.

**United States — household brokerage accounts.** Barber & Odean (2000) found the most active households underperformed the market by roughly **6.5 percentage points per year** — the more they traded, the worse they did. The UK's FCA (2021) similarly found **82% of retail CFD accounts lost money**.

**What this means for you:** the base rate for "young guy day trades futures on Robinhood" is a ~97% loss rate among the ones who stick with it longest, *before* counting the opportunity cost. Anyone selling that life is selling the course, not living the trading.

## 3. What a realistic edge looks like (and why most strategies are fake)

Real, documented edges in the academic literature share a profile: **small, boring, widely replicated, and slowly decaying.**

- **Time-series momentum (trend following)** is the most replicated example: Moskowitz, Ooi & Pedersen (*Journal of Financial Economics*, 2012) found that an asset's own past 12-month return predicted its next month's return across 58 liquid futures markets. Hurst, Ooi & Pedersen (2017, *"A Century of Evidence on Trend-Following Investing"*) extended it back to 1880 and found the effect positive in every decade, across asset classes and countries. Note the honest asterisks: the effect is strongest *diversified across many markets* and *volatility-scaled*; on a single asset like the S&P 500 alone, later studies (e.g., Huang et al., 2020) find much weaker evidence. Trend following's realistic pitch is **drawdown control** — sidestepping the worst crashes — not magic returns.
- Edges **decay** once published and crowded, and they come with long flat or losing stretches that break undisciplined traders.

Why most "strategies" you see (and most first backtests) are illusions:

- **Overfitting / data snooping.** Bailey, Borwein, López de Prado & Zhu (2014) showed that with just **45 trials of a zero-skill strategy, you can find a version with a Sharpe ratio of 2.0 by pure chance**. Try enough moving-average lengths and one will look brilliant on the past and be worthless on the future. Their fixes, in plain language: log *every* variant you test (a "trial ledger"), and mentally haircut any Sharpe by how hard you searched for it (the formal version is the Deflated Sharpe Ratio, Bailey & López de Prado, 2014; the Probability of Backtest Overfitting asks how often your in-sample winner turns into an out-of-sample dud).
- **Lookahead bias.** Using information in the test that you couldn't have had live — e.g., acting on a close price *at* that same close, or using today's revised data. The most common beginner backtest bug, and it always flatters the results.
- **Survivorship bias.** Testing on today's list of stocks/ETFs silently deletes everything that went bankrupt or got delisted — i.e., deletes the losers from history.
- **Costs.** Spread + slippage + fees are a constant headwind. Taiwan's traders were ~40% profitable *before* costs and 80%+ losers *after*. A strategy that trades often has to clear a much higher bar.
- **Regime change.** A rule fitted to a bull market may be a rule for a world that no longer exists.

## 4. The skills this genuinely requires

1. **Data handling in Python** — pandas/NumPy fluency, clean time-series handling (calendars, corporate actions, alignment). Your backend base covers the coding; the data hygiene is the new part.
2. **Probability & statistics** — distributions, expected value, standard error, hypothesis testing, and above all multiple-testing awareness (why trying 50 ideas and reporting the best one is lying).
3. **Market mechanics** — order types, bid/ask spread, slippage, how ETFs and futures actually trade, margin, taxes (frequent trading = short-term gains).
4. **Backtesting methodology** — the biases in §3 and the protocol in The Rules.
5. **Risk mathematics** — Sharpe and Sortino ratios, maximum drawdown, volatility targeting, position sizing (why professionals risk a small fixed fraction per position).
6. **Process discipline** — a journal, frozen rules, and reviews. The Taiwan top-1% weren't secret-genius pattern readers; persistence of *process* is the visible difference.

## 5. THE MAP — your staged roadmap

Fitted to you: strong Python/Java, CS degree, near-zero stats-for-markets so far, ~3–4 hours/week next to a brand-new job. Free resources first, in order. Do not skip stages — each one is the filter that kills a specific beginner failure mode.

**Stage 0 — Setup and the data stack (weeks 1–2).**
Python + Jupyter, pandas, NumPy, matplotlib. Learn to load daily price data (yfinance), handle dates, compute returns, plot an equity curve. Resource: *Python for Data Analysis* (Wes McKinney, free online edition); pandas' own tutorials.

**Stage 1 — Probability and statistics (weeks 2–5, overlaps Stage 0).**
*Think Stats* by Allen Downey (free PDF) — written for programmers. Core targets: distributions, expected value, variance/standard deviation, sampling error, what a p-value does and doesn't say, and the multiple-comparisons trap. Khan Academy for any gaps.

**Stage 2 — Market mechanics (week 3–4, reading only).**
How orders fill, what the spread is and who earns it, slippage, ETF structure, futures contracts and margin (know the machine even though you won't day trade it), short-term vs long-term tax treatment. Resources: Alpaca's and Interactive Brokers' free education pages; your own ICE work will quietly teach you the institutional side.

**Stage 3 — Backtesting honestly (weeks 4–6).**
The biases from §3, in-sample vs out-of-sample splits, walk-forward testing, the trial ledger habit, Deflated Sharpe in plain terms. Build Project 1 (§7) at the end of this stage — it's designed to teach all of it on one small strategy.

**Stage 4 — The classic strategy families (weeks 6–10, reading + replication).**
Read the actual papers (free PDFs): Moskowitz, Ooi & Pedersen (2012) on time-series momentum; Hurst, Ooi & Pedersen (2017) for the century of trend evidence; then skim cross-sectional momentum and mean reversion so you know the zoo. Replicating a published result on your own data teaches more than inventing a "new" strategy.

**Stage 5 — Risk and position sizing (weeks 8–10).**
Sharpe/Sortino, drawdown anatomy, volatility targeting, fixed-fractional sizing, portfolio-level thinking. Resource: Robert Carver's *Systematic Trading* (book, cheap used) — a practitioner who sizes positions by volatility and preaches diversification over cleverness.

**Stage 6 — Paper trading and the journal (month 3 onward).**
Run the frozen system on a paper account (Alpaca, §6) with the journal law from The Rules. Minimum 3 months and a full review before the live-money conversation is even allowed to start — and that conversation also requires the Fidelity policy check (The Rules, Rule 3).

Realistic total: ~3 months of evenings to reach "competent beginner who has honestly tested one strategy." That's the honest version of "getting into quant."

## 6. Tooling — the starter stack

Prices change; statuses below verified Oct 2026.

- **Backtest engine for Project 1: `backtesting.py`** (free, open source, AGPL) — the gentlest serious option: one instrument, clean API, interactive charts, actively released (0.6.5, July 2025). Perfect for a single-ETF trend rule. *Not* for multi-asset portfolios later.
- **Data: yfinance** (free Yahoo Finance daily data) — fine for daily ETF backtests; use dividend-adjusted closes. **Alpaca's free tier** is the upgrade: 2+ years of daily bars via API.
- **Paper trading: Alpaca paper account** (free for all users, no deposit) — the paper environment uses the *same API and order types* as live, so code you write now carries over unchanged. Honest limitation, from Alpaca's own docs: paper fills don't model slippage, market impact, or queue position — treat paper results as an upper bound.
- **Alternative all-in-one: QuantConnect (LEAN)** — free cloud tier, research + backtest + paper trading in one place, steep learning curve. Good second platform, not the starter.
- **Know the traps:** `vectorbt`'s open-source version has effectively stalled (development moved to a ~$150/month Pro), and `backtrader` is in maintenance mode (last release April 2023). Both still *work* and backtrader is a fine second engine for event-driven realism — just don't build your foundation on a dead-end or pay for Pro as a beginner.
- **Recommendation:** pandas + backtesting.py + yfinance now; Alpaca paper when Stage 6 starts; revisit engines only when a project actually outgrows them.

## 7. FIRST PROJECT SPEC — "The 200-Day Question"

One strategy, tested end to end, designed so the *process* is the lesson.

**The question.** Does a dead-simple trend filter on the S&P 500 beat just holding it — after costs — on a risk-adjusted basis?

**The hypothesis (from the literature, not from vibes).** Trend following's documented value is mostly drawdown reduction: you sit out the worst declines and give up some return in choppy markets for it. We are testing *that* claim, not hunting for a money printer.

**The rule — frozen before the backtest is run, no edits after seeing results:**
- Instrument: SPY, daily data, dividend-adjusted closes, longest clean sample available (2000–present via yfinance).
- Each day, compute the 200-day simple moving average of closes.
- If yesterday's close > yesterday's 200-day average → hold SPY today. Otherwise → hold cash (0% return; optionally SHY later, not in v1).
- Signal uses data through close of day *t−1*; the position earns day *t*'s return. No exceptions — this is the no-lookahead discipline.
- Costs: **0.05% charged on every switch** in or out (spread + slippage allowance). Count the switches.

**The protocol:**
- Split decided in advance: **in-sample 2000–2015, out-of-sample 2016–present.** Report both, separately, always.
- Benchmark: buy-and-hold SPY over the identical windows.
- Robustness check (mandatory): also run the 150-day and 250-day versions and report **all three**. Parameters that only work at exactly 200 are a fail, not a discovery.
- Trial ledger: every variant run gets logged, including the ugly ones.
- Metrics: CAGR, annualized volatility, Sharpe ratio, maximum drawdown, % of days invested, number of switches, total costs paid.

**What "survives" means (defined now, not after we see numbers):** Out-of-sample, the filter either (a) matches or beats buy-and-hold's Sharpe, **or** (b) cuts maximum drawdown by at least 15 percentage points while giving up no more than 2 points of CAGR — **and** the story is broadly the same for the 150- and 250-day versions. Anything else is a verdict of "doesn't survive," which is a *successful* project outcome: you will have honestly killed a famous strategy with your own hands, which is the core skill.

**Deliverable:** one notebook + a one-page write-up: hypothesis, frozen rule, protocol, results table, verdict, and what surprised you. We review it together in this chat.

**Preview of Project 2 (only after Project 1's write-up):** the version of trend the literature actually supports — time-series momentum across a *diversified basket* of ETFs (equities, bonds, commodities, real estate), 12-month lookback, monthly rebalance, volatility-aware sizing. Diversification is where the published effect lives.

## Sources

- Chague, De-Losso & Giovannetti, *Day Trading for a Living?* — abstract and findings: https://ideas.repec.org/p/spa/wpaper/2019wpecon47.html and https://ideas.repec.org/p/fgv/eesptd/525.html
- Barber, Lee, Liu & Odean (2014) Taiwan day-trading skill study — summary of findings: https://www.currentmarketvaluation.com/posts/the-data-on-day-trading.php
- Day-trading statistics roundup (Brazil/Taiwan/US figures cross-checked): https://walnutinvest.com/stats/day-trading-statistics
- Bailey & López de Prado, Deflated Sharpe Ratio; Bailey et al., Probability of Backtest Overfitting — plain-language treatment: https://fortraders.com/blog/how-to-avoid-bias-in-backtesting and https://halleytech.substack.com/p/overfitting-purged-cv-deflated-sharpe-quant-research
- Moskowitz, Ooi & Pedersen (2012) and Hurst, Ooi & Pedersen (2017), time-series momentum / trend evidence — review: https://alphaarchitect.com/cross-asset-signals-and-time-series-momentum/ and the AQR paper: https://www.trendfollowing.com/whitepaper/Century_Evidence_Trend_Following.pdf
- Backtesting library status (vectorbt open-source stall, backtrader maintenance mode, current release versions): https://dev.to/abed_builds/what-the-2026-python-backtesting-lists-are-missing-432c and https://www.quantvps.com/blog/best-python-backtesting-libraries-for-trading
- Alpaca paper trading specification and its stated limitations: https://docs.alpaca.markets/us/docs/paper-trading
