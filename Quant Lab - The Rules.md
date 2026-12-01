# Quant Lab — The Rules

*Set Oct 24, 2026. These are the guardrails for Shravan's quantitative trading project. They exist because the research is unambiguous (see the Research Brief): the activity destroys money when it's improvised, and the only safe version is a slow, tested, firewalled one. Changing a rule requires saying so out loud in this chat and updating this file — never silently, never mid-experiment.*

**Operating model (Oct 24, 2026, Shravan's call):** Remy spearheads Quant Lab. Shravan is busy wrapping up LEAP and starting the ICE position Nov 2 — he checks in when he has time; Remy does the building, testing, and writing, and reports progress in the Quant Lab chat. Discretionary choices (tooling, resources, sequencing) are Remy's to make. **Later Oct 24, he strengthened it: "don't wait for me" — research, backtests, and the paper-trading phase proceed autonomously without waiting for his reviews; he gets updates, not homework. His stated aims: grow financially and build passive income WITHOUT messing up the long-term plan with Sabrina (townhouse, emergency fund) — the firewall is his priority, growth is the objective inside it.** The gates in Rules 1–4 are unchanged: delegation does NOT extend to live money, the money firewall, or the Fidelity policy check — those still require Shravan personally.

## Rule 0 — What this project is

Quant Lab is a **skills and judgment project**. The products are: real Python/data/statistics ability that compounds into your career, one honestly tested strategy, and a journal. It is not an income stream, not a side hustle, and not a shortcut around the savings plan. If it ever starts feeling like a lottery ticket, it stops.

## Rule 1 — No real money until every gate is passed

Live trading of any strategy is locked until ALL of these are true:

1. The strategy passed the honest-backtest protocol (Rule 5) and the write-up was reviewed in this chat.
2. **At least 3 consecutive months** of paper trading the exact frozen system, with a complete journal and **zero unlogged deviations** from the rules. *(Amended Nov 19, 2026 — see Amendments: an early joint review on Dec 26, 2026 is allowed if one full flip cycle has completed by then.)*
3. The paper record shows **positive expectancy after modeled costs** (paper fills flatter you — no slippage is modeled — so a paper record that's merely break-even is a fail).
4. Shravan and Remy review the journal together and both say go.
5. The Fidelity policy gate (Rule 3) is cleared.

One gate fails → no live money. No exceptions for "a really good setup."

## Rule 2 — The money firewall

- The **HYSA emergency fund ($10k floor)** and **townhouse savings are never trading capital.** Not borrowed, not "temporarily," not ever.
- Trading money, if it ever exists, comes only from genuine surplus *after* every existing allocation (rent, bills, the $1,500/mo plan, HYSA path, bank-bonus rotation) is funded.
- Money moves into a trading account only by an explicit decision in chat, never by auto-transfer.

## Rule 3 — Fidelity policy comes before any live trade

You work at an asset manager, on the Investment Compliance Engine team. Before ANY live trading beyond your existing long-term index investing:

- Read Fidelity's Code of Ethics / personal trading policy during onboarding and follow it exactly. Expect the industry-standard machinery: **pre-clearance of trades, disclosure of outside brokerage accounts, minimum holding periods, restricted lists.** The exact terms are Fidelity's internal document, not public — what it says governs, not this file.
- **Pre-scan done Oct 24, 2026 (see `fidelity-policy-scan.md`):** the Fund Access Version of Fidelity's Code of Ethics is public via SEC fund filings and Remy has scanned it. Headlines if his assigned version matches: ETF trades are exempt from pre-clearance; ETFs tracking major indexes (incl. the S&P 500, so SPY) are exempt from the 60-Day gain-surrender rule; but ALL securities accounts must be disclosed within 10 days and covered accounts must sit at Fidelity (a Robinhood account is the problem child); a self-controlled automated schedule does NOT count as an exempt "automatic investment plan." His assigned version must be checked against the scan's 5-point verify list before any live step.
- If a strategy conflicts with the policy, the strategy dies. The job is worth more than any trade.
- When unsure, ask Ethics/Compliance first and keep the answer.

## Rule 4 — If live ever happens: the risk-sleeve terms

Carried over from the framework already agreed in the main chat:

- **Hard cap ~$1,500–$2,000**, surplus only, and only after the HYSA $10k floor is confirmed from a real balance.
- A **written thesis and exit rules** before the first trade: what the system is, why it should work, what result would prove it broken, and the shut-off condition.
- **Half of any profits get swept to the townhouse fund.** Losses are not chased, topped up, or avenged.
- If the sleeve hits its pre-written drawdown limit, it stops. Review happens in this chat, not at 1 AM in the app.

## Rule 5 — The honest-backtest protocol (applies to every test, forever)

1. **Freeze the rule in writing before running it.** Edits after seeing results restart the test from zero.
2. **Charge costs on every trade** (commission + spread + slippage allowance). A strategy that only works at zero cost doesn't work.
3. **No lookahead.** Signals use only data available at the time; today's signal trades tomorrow.
4. **Split the sample.** In-sample for development, out-of-sample for judgment — decided in advance, both reported.
5. **Keep a trial ledger.** Every variant tested gets logged, winners and losers. Finding one good result in 45 tries is expected from pure luck (that's published math, not pessimism) — the ledger is how we know how hard we searched.
6. **Robustness or it fails.** A result that only works at one exact parameter value is overfitting. Neighbors must work too.
7. **Report failures with the same prominence as successes.** A killed strategy is a successful experiment.

## Rule 6 — The journal law

- Every paper or live trade is logged **the same day**: date, instrument, what the system said, what you did, and whether the two matched.
- Any deviation gets one honest sentence about why.
- **An unlogged trade pauses the experiment** until the journal is current. The journal is the project; the trades are just its data.

## Rule 7 — Instruments and leverage

- **No live leveraged futures day trading. Period.** No margin day trading. No options speculation under this project.
- Paper trading may simulate anything for learning, clearly labeled as simulation.
- Any eventual live experiment: **unleveraged ETFs or stocks, daily-or-slower timeframes, system-driven only.** No discretionary overrides — if you override, it's no longer the tested system, and Rule 1's gates reset.

## Rule 8 — Time budget

This runs next to a new job that starts Nov 2, 2026 and matters more. Cap: **~3–4 hours per week**, evenings/weekends. Onboarding, the ICE team, and sleep outrank Quant Lab every time they conflict. Quant Lab has no deadlines that justify stealing from any of them.

## Rule 9 — Kill criteria

- If the 3-month paper review shows negative expectancy after costs, the system is **shelved, not "optimized."** Tweaking a dead system until the backtest smiles is overfitting with extra steps (Rule 5 exists precisely for this moment).
- If the project stops being interesting as *learning*, it can be paused indefinitely with zero guilt. Sunk cost is not a reason to trade.

## Rule 10 — Taxes are real

Any live short-term trading gains are taxed as ordinary income at roughly your ~26% combined marginal rate, and frequent trading generates a paperwork trail to match. Another structural reason this project lives at daily-or-slower frequency if it ever goes live at all.

---

**Decisions — CONFIRMED by Shravan, Oct 24, 2026:**
1. Rules adopted as written. ✅
2. Starter stack confirmed: pandas + backtesting.py + yfinance; Alpaca paper at Stage 6. ✅
3. Weekly time block within the Rule 8 cap (~3–4 hrs/week) confirmed in principle; specific slot at his convenience. ✅

---

**Amendments**

**Amendment 1 — Paper-gate early review (Nov 19, 2026, Shravan's decision in the Quant Lab chat, made the day of the first flip OUT):** The Project 1 paper gate may conclude early with the Rule 1.4 joint review on **Dec 26, 2026**, but only if by then the frozen system has completed **one full flip cycle** — a logged switch out of SPY to cash AND a later logged switch back in to SPY — with the journal complete and zero unlogged deviations. If no full cycle has completed by Dec 26, 2026, the original ~Jan 26, 2027 gate stands unchanged. All other Rule 1 gates (honest backtest, positive expectancy after costs, joint review, Fidelity policy gate) are unchanged, and no live money moves on the early review alone.
