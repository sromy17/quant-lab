# Quant Lab — Paper Trading Journal

**System under test:** Project 1's SPY 200-day trend filter (the only system that passed its pre-set survives test; Project 2's diversified TSMOM failed its test on Oct 24, 2026 and was shelved per Rule 9 — it does not paper trade).

**Frozen rule (identical to the Project 1 backtest):** hold SPY when yesterday's close > yesterday's 200-day SMA; otherwise hold cash. Signal from close t−1, position earns day t. Cost of 0.05% charged on every switch.

**Paper account mechanics (declared before start):**
- Hypothetical capital: $10,000. No real money anywhere near this.
- Start: Monday, Oct 26, 2026. Initial position set from Friday Oct 23's signal (IN) — paper position enters SPY at Monday Oct 26's close.
- Tracking: daily, maintained by Remy from yfinance closes. Fills assumed at the close; 0.05% cost on switches.
- Benchmark tracked alongside: buy-and-hold SPY on the same $10,000 from the same start.
- Gate (Rule 1): minimum 3 consecutive months (through ~Jan 26, 2027), complete journal, zero unlogged deviations, positive expectancy after costs vs the benchmark on a risk-adjusted basis — then the joint review. Paper results are an upper bound (no slippage beyond the modeled cost).
- Journal law (Rule 6): every switch logged the day it happens, with the signal that caused it.

## Entries

### 2026-10-24 — Account opened (effective Mon Oct 26, 2026)
- **System signal (Fri Oct 23 close):** IN. SPY 759.97 vs 200-day SMA 724.00 (+4.97%). Signal has been IN continuously since Apr 8, 2026.
- **Action taken:** none yet — first paper position takes effect at Mon Oct 26's close per the declared mechanics.
- **Match?** n/a (setup entry).
- **Position after:** $10,000 cash, pending Monday's entry.
- **Notes:** Paper phase starts on the Project 1 system because it earned it under the pre-set test. Project 2's failure is recorded in its results.md; no parameter rescue will be attempted.

### 2026-10-26 — Day 1: entry into SPY at the close
- **SPY close:** $765.37
- **200-day SMA (Oct 26):** $724.41 — close is +5.65% above the SMA.
- **Signal for next day (Oct 27):** IN (Oct 26 close $765.37 > 200-day SMA $724.41).
- **Switch occurred:** YES — cash → SPY at the Oct 26 close. Signal that caused it: Fri Oct 23's IN signal (SPY $759.97 vs 200-day SMA $724.00), per the declared start mechanics. Switches so far: 1.
- **Cost charged:** 0.05% switch cost on entry = $5.00 on $10,000.
- **Position held after close:** SPY (entered at $765.37).
- **Paper account value:** $9,995.00 ($10,000 − $5.00 entry cost; no SPY return earned yet — entry was at today's close).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $10,000.00 (entry point at today's close, no return yet, no cost per the backtest benchmark).
- **Notes:** First trading day of the 3-month paper gate (runs to ~Jan 26, 2027). Data refreshed from yfinance (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-10-26). No signal flip — the IN signal is unchanged.

### 2026-10-27 — Day 2: holding SPY, no switch
- **SPY close:** $769.66
- **200-day SMA (Oct 27):** $724.81 — close is +6.19% above the SMA.
- **Signal for next day (Oct 28):** IN (Oct 27 close $769.66 > 200-day SMA $724.81).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Oct 27 per Oct 26's IN signal; earned Oct 27's return).
- **Day return:** +0.56% (SPY $765.37 → $769.66).
- **Paper account value:** $10,051.02 ($9,995.00 × 769.66/765.37).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $10,056.05 ($10,000 × 769.66/765.37).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $5.03, which is the Oct 26 entry cost ($5.00) plus its forgone growth. Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-10-27); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41 — both reproduced exactly).

### 2026-10-28 — Day 3: holding SPY, no switch
- **SPY close:** $772.31
- **200-day SMA (Oct 28):** $725.23 — close is +6.49% above the SMA.
- **Signal for next day (Oct 29):** IN (Oct 28 close $772.31 > 200-day SMA $725.23).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Oct 28 per Oct 27's IN signal; earned Oct 28's return).
- **Day return:** +0.34% (SPY $769.66 → $772.31).
- **Paper account value:** $10,085.63 ($10,051.02 × 772.31/769.66).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $10,090.68 ($10,000 × 772.31/765.37).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $5.05, which is the Oct 26 entry cost ($5.00) plus its forgone growth. Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-10-28); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81 — all reproduced exactly).

### 2026-10-29 — Day 4: holding SPY, no switch
- **SPY close:** $769.36
- **200-day SMA (Oct 29):** $725.63 — close is +6.03% above the SMA.
- **Signal for next day (Oct 30):** IN (Oct 29 close $769.36 > 200-day SMA $725.63).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Oct 29 per Oct 28's IN signal; earned Oct 29's return).
- **Day return:** -0.38% (SPY $772.31 → $769.36).
- **Paper account value:** $10,047.11 ($10,085.63 × 769.36/772.31).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $10,052.14 ($10,090.68 × 769.36/772.31).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $5.03, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks slightly on a down day). Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-10-29); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23 — all reproduced exactly).

### 2026-10-30 — Day 5: holding SPY, no switch
- **SPY close:** $755.72
- **200-day SMA (Oct 30):** $725.98 — close is +4.10% above the SMA.
- **Signal for next day (Mon Nov 2):** IN (Oct 30 close $755.72 > 200-day SMA $725.98).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Oct 30 per Oct 29's IN signal; earned Oct 30's return).
- **Day return:** -1.77% (SPY $769.36 → $755.72).
- **Paper account value:** $9,868.98 ($10,047.11 × 755.72/769.36).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,873.93 ($10,052.14 × 755.72/769.36).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $4.95, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks slightly on a down day). Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-10-30); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23, Oct 29 $725.63 — all reproduced exactly).

### 2026-11-02 — Day 6: holding SPY, no switch
- **SPY close:** $752.10
- **200-day SMA (Nov 2):** $726.31 — close is +3.55% above the SMA.
- **Signal for next day (Nov 3):** IN (Nov 2 close $752.10 > 200-day SMA $726.31).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 2 per Oct 30's IN signal; earned Nov 2's return).
- **Day return:** -0.48% (SPY $755.72 → $752.10).
- **Paper account value:** $9,821.71 ($9,868.98 × 752.10/755.72).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,826.63 ($9,873.93 × 752.10/755.72).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $4.92, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks slightly on a down day). Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-02); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23, Oct 29 $725.63, Oct 30 $725.98 — all reproduced exactly). No trading days Oct 31–Nov 1 (weekend).

### 2026-11-03 — Day 7: holding SPY, no switch
- **SPY close:** $754.35
- **200-day SMA (Nov 3):** $726.65 — close is +3.81% above the SMA.
- **Signal for next day (Nov 4):** IN (Nov 3 close $754.35 > 200-day SMA $726.65).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 3 per Nov 2's IN signal; earned Nov 3's return).
- **Day return:** +0.30% (SPY $752.10 → $754.35).
- **Paper account value:** $9,851.09 ($9,821.71 × 754.35/752.10).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,856.03 ($9,826.63 × 754.35/752.10).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $4.94, which is the Oct 26 entry cost ($5.00) plus its forgone growth. Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-03); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23, Oct 29 $725.63, Oct 30 $725.98, Nov 2 $726.31 — all reproduced exactly).

### 2026-11-04 — Day 8: holding SPY, no switch
- **SPY close:** $766.81
- **200-day SMA (Nov 4):** $727.12 — close is +5.46% above the SMA.
- **Signal for next day (Nov 5):** IN (Nov 4 close $766.81 > 200-day SMA $727.12).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 4 per Nov 3's IN signal; earned Nov 4's return).
- **Day return:** +1.65% (SPY $754.35 → $766.81).
- **Paper account value:** $10,013.81 ($9,851.09 × 766.81/754.35).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $10,018.83 ($9,856.03 × 766.81/754.35).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $5.02, which is the Oct 26 entry cost ($5.00) plus its forgone growth. Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-04); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23, Oct 29 $725.63, Oct 30 $725.98, Nov 2 $726.31, Nov 3 $726.65 — all reproduced exactly).

### 2026-11-05 — Day 9: holding SPY, no switch
- **SPY close:** $733.00
- **200-day SMA (Nov 5):** $727.39 — close is +0.77% above the SMA.
- **Signal for next day (Nov 6):** IN (Nov 5 close $733.00 > 200-day SMA $727.39).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 5 per Nov 4's IN signal; earned Nov 5's return).
- **Day return:** -4.41% (SPY $766.81 → $733.00).
- **Paper account value:** $9,572.28 ($10,013.81 × 733.00/766.81).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,577.08 ($10,018.83 × 733.00/766.81).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026, though the cushion narrowed sharply to +0.77% after today's -4.41% drop. Paper trails the benchmark by $4.80, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks on a down day). Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-05); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23, Oct 29 $725.63, Oct 30 $725.98, Nov 2 $726.31, Nov 3 $726.65, Nov 4 $727.12 — all reproduced exactly).

### 2026-11-06 — Day 10: holding SPY, no switch
- **SPY close:** $735.29
- **200-day SMA (Nov 6):** $727.65 — close is +1.05% above the SMA.
- **Signal for next day (Mon Nov 9):** IN (Nov 6 close $735.29 > 200-day SMA $727.65).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 6 per Nov 5's IN signal; earned Nov 6's return).
- **Day return:** +0.31% (SPY $733.00 → $735.29).
- **Paper account value:** $9,602.18 ($9,572.28 × 735.29/733.00).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,607.00 ($9,577.08 × 735.29/733.00).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Cushion widened slightly to +1.05% after Nov 5's sharp narrowing. Paper trails the benchmark by $4.82, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks/grows with market direction). Data refreshed from yfinance with auto_adjust=True to match the Project 1 cache format (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-06); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23, Oct 29 $725.63, Oct 30 $725.98, Nov 2 $726.31, Nov 3 $726.65, Nov 4 $727.12, Nov 5 $727.39 — all reproduced exactly).

### 2026-11-09 — Day 11: holding SPY, no switch
- **SPY close:** $752.69
- **200-day SMA (Nov 9):** $727.99 — close is +3.39% above the SMA.
- **Signal for next day (Nov 10):** IN (Nov 9 close $752.69 > 200-day SMA $727.99).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 9 per Nov 6's IN signal; earned Nov 9's return).
- **Day return:** +2.37% (SPY $735.29 → $752.69).
- **Paper account value:** $9,829.41 ($9,602.18 × 752.69/735.29).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,834.34 ($9,607.00 × 752.69/735.29).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Cushion recovered to +3.39% after Nov 5's sharp drop. Paper trails the benchmark by $4.93, which is the Oct 26 entry cost ($5.00) plus its forgone growth. Data refreshed from yfinance with auto_adjust=True (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-09, re-flattened to the prior single-header format after yfinance wrote multi-level headers; close values unchanged); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Oct 27 $724.81, Oct 28 $725.23, Oct 29 $725.63, Oct 30 $725.98, Nov 2 $726.31, Nov 3 $726.65, Nov 4 $727.12, Nov 5 $727.39, Nov 6 $727.65 — all reproduced exactly). No trading days Nov 7–8 (weekend).

### 2026-11-10 — Day 12: holding SPY, no switch
- **SPY close:** $749.92
- **200-day SMA (Nov 10):** $728.30 — close is +2.97% above the SMA.
- **Signal for next day (Nov 11):** IN (Nov 10 close $749.92 > 200-day SMA $728.30).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 10 per Nov 9's IN signal; earned Nov 10's return).
- **Day return:** -0.37% (SPY $752.69 → $749.92).
- **Paper account value:** $9,793.24 ($9,829.41 × 749.92/752.69).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,798.15 ($9,834.34 × 749.92/752.69).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $4.91, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks slightly on a down day). Data refreshed from yfinance with auto_adjust=True (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-10); SMA verified against prior journal values (Oct 23 $724.00, Nov 9 $727.99 — both reproduced exactly).

### 2026-11-11 — Day 13: holding SPY, no switch
- **SPY close:** $759.81
- **200-day SMA (Nov 11):** $728.65 — close is +4.28% above the SMA.
- **Signal for next day (Nov 12):** IN (Nov 11 close $759.81 > 200-day SMA $728.65).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 11 per Nov 10's IN signal; earned Nov 11's return).
- **Day return:** +1.32% (SPY $749.92 → $759.81).
- **Paper account value:** $9,922.39 ($9,793.24 × 759.81/749.92).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,927.37 ($9,798.15 × 759.81/749.92).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $4.98, which is the Oct 26 entry cost ($5.00) plus its forgone growth. Data refreshed from yfinance with auto_adjust=True (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-11); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 9 $727.99, Nov 10 $728.30 — all reproduced exactly).

### 2026-11-12 — Day 14: holding SPY, no switch
- **SPY close:** $757.12
- **200-day SMA (Nov 12):** $728.99 — close is +3.86% above the SMA.
- **Signal for next day (Nov 13):** IN (Nov 12 close $757.12 > 200-day SMA $728.99).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 12 per Nov 11's IN signal; earned Nov 12's return).
- **Day return:** -0.35% (SPY $759.81 → $757.12).
- **Paper account value:** $9,887.26 ($9,922.39 × 757.12/759.81).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,892.22 ($9,927.37 × 757.12/759.81).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $4.96, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks slightly on a down day). Data refreshed from yfinance with auto_adjust=True (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-12); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 9 $727.99, Nov 10 $728.30, Nov 11 $728.65 — all reproduced exactly).

### 2026-11-13 — Day 15: holding SPY, no switch
- **SPY close:** $754.37
- **200-day SMA (Nov 13):** $729.32 — close is +3.44% above the SMA.
- **Signal for next day (Mon Nov 16):** IN (Nov 13 close $754.37 > 200-day SMA $729.32).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 13 per Nov 12's IN signal; earned Nov 13's return).
- **Day return:** -0.36% (SPY $757.12 → $754.37).
- **Paper account value:** $9,851.35 ($9,887.26 × 754.37/757.12).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,856.29 ($9,892.22 × 754.37/757.12).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Paper trails the benchmark by $4.94, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks slightly on a down day). Data refreshed from yfinance with auto_adjust=True (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-13); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 9 $727.99, Nov 10 $728.30, Nov 11 $728.65, Nov 12 $728.99 — all reproduced exactly).

### 2026-11-16 — Day 16: holding SPY, no switch
- **SPY close:** $739.95
- **200-day SMA (Nov 16):** $729.58 — close is +1.42% above the SMA.
- **Signal for next day (Nov 17):** IN (Nov 16 close $739.95 > 200-day SMA $729.58).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 16 per Nov 13's IN signal; earned Nov 16's return).
- **Day return:** -1.91% (SPY $754.37 → $739.95).
- **Paper account value:** $9,663.04 ($9,851.35 × 739.95/754.37).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,667.88 ($9,856.29 × 739.95/754.37).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Cushion narrowed to +1.42% after today's -1.91% drop. Paper trails the benchmark by $4.84, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks on a down day). Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-16, 8,508 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 13 $729.32 — all reproduced exactly). No trading days Nov 14–15 (weekend).

### 2026-11-17 — Day 17: holding SPY, no switch
- **SPY close:** $732.44
- **200-day SMA (Nov 17):** $729.79 — close is +0.36% above the SMA.
- **Signal for next day (Nov 18):** IN (Nov 17 close $732.44 > 200-day SMA $729.79).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 17 per Nov 16's IN signal; earned Nov 17's return).
- **Day return:** -1.01% (SPY $739.95 → $732.44).
- **Paper account value:** $9,564.97 ($9,663.04 × 732.44/739.95).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,569.76 ($9,667.88 × 732.44/739.95).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Cushion narrowed sharply to +0.36% after today's -1.01% drop, the closest to the SMA since Nov 5. Paper trails the benchmark by $4.79, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks on a down day). Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-17, 8,509 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 13 $729.32, Nov 16 $729.58 — all reproduced exactly).

### 2026-11-18 — Day 18: holding SPY, no switch
- **SPY close:** $730.20
- **200-day SMA (Nov 18):** $730.02 — close is +0.02% above the SMA.
- **Signal for next day (Nov 19):** IN (Nov 18 close $730.20 > 200-day SMA $730.02).
- **Switch occurred:** NO — position unchanged. Switches so far: 1 (the Oct 26 entry).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** SPY (held through Nov 18 per Nov 17's IN signal; earned Nov 18's return).
- **Day return:** -0.31% (SPY $732.44 → $730.20).
- **Paper account value:** $9,535.72 ($9,564.97 × 730.20/732.44).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,540.49 ($9,569.76 × 730.20/732.44).
- **Notes:** No signal flip — IN continuously since Apr 8, 2026. Cushion narrowed to +0.02%, the closest to the SMA yet — close is only $0.18 above the SMA, so a further down day could flip the signal. Paper trails the benchmark by $4.77, which is the Oct 26 entry cost ($5.00) plus its forgone growth (shrinks on a down day). Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-18, 8,510 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 13 $729.32, Nov 16 $729.58, Nov 17 $729.79 — all reproduced exactly).

### 2026-11-19 — Day 19: SIGNAL FLIP — holding SPY through the day, switch SPY → cash at the close
- **SPY close:** $715.87
- **200-day SMA (Nov 19):** $730.20 — close is -1.96% below the SMA.
- **Signal for next day (Nov 20):** OUT (Nov 19 close $715.87 < 200-day SMA $730.20).
- **Switch occurred:** YES — SPY → cash at the Nov 19 close. Signal that caused it: Nov 19's OUT signal (SPY $715.87 vs 200-day SMA $730.20), the first close below the SMA after IN continuously since Apr 8, 2026. Switches so far: 2 (the Oct 26 entry and this Nov 19 exit).
- **Cost charged:** 0.05% switch cost on exit = $4.67 on $9,348.58.
- **Position held:** SPY (held through Nov 19 per Nov 18's IN signal; earned Nov 19's return). Position after close: CASH.
- **Day return:** -1.96% (SPY $730.20 → $715.87).
- **Paper account value:** $9,343.91 ($9,535.72 × 715.87/730.20 = $9,348.58, minus $4.67 exit cost).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,353.26 ($9,540.49 × 715.87/730.20).
- **Notes:** FIRST SIGNAL FLIP of the paper phase — the IN streak since Apr 8, 2026 ended after Nov 18's cushion had narrowed to +0.02%. Paper trails the benchmark by $9.35, which is the two switch costs ($5.00 entry + $4.67 exit) minus forgone-growth effects. From Nov 20 the paper account holds cash and earns 0% until a close above the 200-day SMA flips the signal back IN. Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-19, 8,511 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 13 $729.32, Nov 16 $729.58, Nov 17 $729.79, Nov 18 $730.02 — all reproduced exactly).

### 2026-11-20 — Day 20: holding cash, no switch
- **SPY close:** $689.81
- **200-day SMA (Nov 20):** $730.29 — close is -5.54% below the SMA.
- **Signal for next day (Mon Nov 23):** OUT (Nov 20 close $689.81 < 200-day SMA $730.29).
- **Switch occurred:** NO — position unchanged. Switches so far: 2 (the Oct 26 entry and the Nov 19 exit).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** CASH (held through Nov 20 per Nov 19's OUT signal; earned 0% today).
- **Day return:** 0.00% for the paper account (in cash). SPY day return: -3.64% (SPY $715.87 → $689.81).
- **Paper account value:** $9,343.91 (unchanged — in cash).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,012.77 ($9,353.26 × 689.81/715.87).
- **Notes:** No signal flip — signal remains OUT after yesterday's first flip. Staying in cash avoided today's -3.64% SPY drop, so the paper account now leads the benchmark by $331.14 ($9,343.91 vs $9,012.77), versus trailing by $9.35 yesterday. Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-20, 8,512 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 18 $730.02, Nov 19 $730.20 — all reproduced exactly).

### 2026-11-23 — Day 21: holding cash, no switch
- **SPY close:** $722.29
- **200-day SMA (Nov 23):** $730.47 — close is -1.12% below the SMA.
- **Signal for next day (Nov 24):** OUT (Nov 23 close $722.29 < 200-day SMA $730.47).
- **Switch occurred:** NO — position unchanged. Switches so far: 2 (the Oct 26 entry and the Nov 19 exit).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** CASH (held through Nov 23 per Nov 20's OUT signal; earned 0% today).
- **Day return:** 0.00% for the paper account (in cash). SPY day return: +4.71% (SPY $689.81 → $722.29).
- **Paper account value:** $9,343.91 (unchanged — in cash).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,437.14 ($9,012.77 × 722.29/689.81).
- **Notes:** No signal flip — signal remains OUT. SPY rebounded +4.71% today while the paper account was in cash, so the paper account now trails the benchmark by $93.23 ($9,343.91 vs $9,437.14), versus leading by $331.14 on Nov 20. No full flip cycle yet — an OUT switch occurred Nov 19, but no later switch back IN has occurred. Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-23, 8,513 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 18 $730.02, Nov 19 $730.20, Nov 20 $730.29 — all reproduced exactly). No trading days Nov 21–22 (weekend).

### 2026-11-24 — Day 22: holding cash, no switch
- **SPY close:** $718.78
- **200-day SMA (Nov 24):** $730.62 — close is -1.62% below the SMA.
- **Signal for next day (Nov 25):** OUT (Nov 24 close $718.78 < 200-day SMA $730.62).
- **Switch occurred:** NO — position unchanged. Switches so far: 2 (the Oct 26 entry and the Nov 19 exit).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** CASH (held through Nov 24 per Nov 23's OUT signal; earned 0% today).
- **Day return:** 0.00% for the paper account (in cash). SPY day return: -0.49% (SPY $722.29 → $718.78).
- **Paper account value:** $9,343.91 (unchanged — in cash).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,391.28 ($9,437.14 × 718.78/722.29).
- **Notes:** No signal flip — signal remains OUT. Paper trails the benchmark by $47.37 ($9,343.91 vs $9,391.28), versus trailing by $93.23 on Nov 23. No full flip cycle yet — an OUT switch occurred Nov 19, but no later switch back IN has occurred. Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-24, 8,514 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 18 $730.02, Nov 19 $730.20, Nov 20 $730.29, Nov 23 $730.47 — all reproduced exactly).

### 2026-11-25 — Day 23: holding cash, no switch
- **SPY close:** $716.70
- **200-day SMA (Nov 25):** $730.77 — close is -1.93% below the SMA.
- **Signal for next day (Fri Nov 27):** OUT (Nov 25 close $716.70 < 200-day SMA $730.77).
- **Switch occurred:** NO — position unchanged. Switches so far: 2 (the Oct 26 entry and the Nov 19 exit).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** CASH (held through Nov 25 per Nov 24's OUT signal; earned 0% today).
- **Day return:** 0.00% for the paper account (in cash). SPY day return: -0.29% (SPY $718.78 → $716.70).
- **Paper account value:** $9,343.91 (unchanged — in cash).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,364.10 ($9,391.28 × 716.70/718.78).
- **Notes:** No signal flip — signal remains OUT. Paper trails the benchmark by $20.19 ($9,343.91 vs $9,364.10), versus trailing by $47.37 on Nov 24. No full flip cycle yet — an OUT switch occurred Nov 19, but no later switch back IN has occurred. Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-25, 8,515 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 18 $730.02, Nov 19 $730.20, Nov 20 $730.29, Nov 23 $730.47, Nov 24 $730.62 — all reproduced exactly). Nov 26 is Thanksgiving (market closed).

### 2026-11-26 — No trading day (Thanksgiving, market closed)
- No new SPY close — data refreshed from yfinance (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-25, 8,515 rows); position unchanged in CASH at $9,343.91, benchmark $9,364.10, signal remains OUT, switches so far: 2.

### 2026-11-27 — Day 24: holding cash, no switch
- **SPY close:** $728.32
- **200-day SMA (Nov 27):** $730.98 — close is -0.36% below the SMA.
- **Signal for next day (Mon Nov 30):** OUT (Nov 27 close $728.32 < 200-day SMA $730.98).
- **Switch occurred:** NO — position unchanged. Switches so far: 2 (the Oct 26 entry and the Nov 19 exit).
- **Cost charged:** $0.00 (no switch today).
- **Position held:** CASH (held through Nov 27 per Nov 25's OUT signal; earned 0% today).
- **Day return:** 0.00% for the paper account (in cash). SPY day return: +1.62% (SPY $716.70 → $728.32).
- **Paper account value:** $9,343.91 (unchanged — in cash).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,515.92 ($9,364.10 × 728.32/716.70).
- **Notes:** No signal flip — signal remains OUT. SPY rebounded +1.62% today while the paper account was in cash, so the paper account now trails the benchmark by $172.01 ($9,343.91 vs $9,515.92), versus trailing by $20.19 on Nov 25. No full flip cycle yet — an OUT switch occurred Nov 19, but no later switch back IN has occurred. Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-27, 8,516 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 18 $730.02, Nov 19 $730.20, Nov 20 $730.29, Nov 23 $730.47, Nov 24 $730.62, Nov 25 $730.77 — all reproduced exactly). Nov 26 was Thanksgiving (market closed, logged separately).

### 2026-11-30 — Day 25: SIGNAL FLIP — holding cash through the day, switch cash → SPY at the close
- **SPY close:** $732.92
- **200-day SMA (Nov 30):** $731.27 — close is +0.23% above the SMA.
- **Signal for next day (Dec 1):** IN (Nov 30 close $732.92 > 200-day SMA $731.27).
- **Switch occurred:** YES — cash → SPY at the Nov 30 close. Signal that caused it: Nov 30's IN signal (SPY $732.92 vs 200-day SMA $731.27), the first close above the SMA after the Nov 19 OUT flip. Switches so far: 3 (the Oct 26 entry, the Nov 19 exit, and this Nov 30 re-entry).
- **Cost charged:** 0.05% switch cost on entry = $4.67 on $9,343.91.
- **Position held:** CASH (held through Nov 30 per Nov 27's OUT signal; earned 0% today). Position after close: SPY (entered at $732.92).
- **Day return:** 0.00% for the paper account (in cash). SPY day return: +0.63% (SPY $728.32 → $732.92).
- **Paper account value:** $9,339.24 ($9,343.91 minus $4.67 entry cost; no SPY return earned yet — entry was at today's close).
- **Benchmark value (buy-and-hold SPY, same $10,000, same start):** $9,576.02 ($9,515.92 × 732.92/728.32).
- **Notes:** SECOND SIGNAL FLIP of the paper phase and the first switch back IN — this completes a full flip cycle (OUT switch Nov 19, 2026 followed by a later IN switch Nov 30, 2026), which is the condition to be checked at the Dec 26, 2026 early-review gate; the gate itself is not triggered until the first run on or after Dec 26. Paper trails the benchmark by $236.78 ($9,339.24 vs $9,576.02). Data refreshed from yfinance with auto_adjust=True and period="max" (cache: ~/workspace/quant-lab/data/spy_daily.csv, last row 2026-11-30, 8,517 rows); SMA verified against prior journal values (Oct 23 $724.00, Oct 26 $724.41, Nov 18 $730.02, Nov 19 $730.20, Nov 20 $730.29, Nov 23 $730.47, Nov 24 $730.62, Nov 25 $730.77, Nov 27 $730.98 — all reproduced exactly). No trading days Nov 28–29 (weekend).
