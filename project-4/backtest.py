#!/usr/bin/env python
"""
Quant Lab Project 4 — EMA200 Momentum Stock Basket backtest.
Implements ~/workspace/quant-lab/project-4/SPEC.md EXACTLY as frozen (Nov 16, 2026).
No parameter changes. Run with the quant-lab venv python.
"""
import json
import os
import numpy as np
import pandas as pd
import yfinance as yf

HERE = os.path.dirname(os.path.abspath(__file__))
UNIVERSE = ["AAPL", "MSFT", "NVDA", "AVGO", "AMZN", "GOOGL", "META", "TSLA",
            "NFLX", "CRM", "ORCL", "QCOM", "TXN", "AMD", "MU", "MRVL",
            "LRCX", "AMAT", "KLAC", "SNDK"]
BENCH = "SPY"
START_PULL = "2014-01-01"
WINDOW_START = pd.Timestamp("2016-01-01")
SPLIT = pd.Timestamp("2021-01-01")
CAPITAL = 10_000.0
COST_RATE = 0.0005          # 0.05% per buy and per sell (spec rule 8)
EMA_SPAN = 200              # spec rule 2
MOM_LAG = 126               # spec rule 4
MIN_HIST = 252              # spec rule 3
TOP_N = 5                   # spec rule 5

# ---------------------------------------------------------------- data pull
cache = os.path.join(HERE, "prices_raw.csv")
if os.path.exists(cache):
    px = pd.read_csv(cache, index_col=0, parse_dates=True)
    print(f"loaded cache {cache}: {px.shape}")
else:
    raw = yf.download(UNIVERSE + [BENCH], start=START_PULL, auto_adjust=True,
                      progress=False, group_by="column")
    close = raw["Close"] if isinstance(raw.columns, pd.MultiIndex) else raw
    px = close.copy()
    px.to_csv(cache)
    print(f"downloaded and cached: {px.shape}")

px.index = pd.to_datetime(px.index)
px = px.sort_index()
latest = px[BENCH].last_valid_index()
print(f"latest SPY close date: {latest.date()}  SPY={px.loc[latest, BENCH]:.2f}")

# data-quality report (no silent drops)
print("\n--- data availability (first valid / last valid / #obs) ---")
for t in UNIVERSE + [BENCH]:
    s = px[t].dropna()
    print(f"{t:6s} first={s.index.min().date()} last={s.index.max().date()} n={len(s)}")

# master calendar = SPY trading days
cal = px.index[px[BENCH].notna()]
pxv = px.reindex(cal)                      # prices on SPY calendar
pxv_ff = pxv.ffill()                       # valuation only (never for eligibility)

# indicators on RAW closes (no ffill for eligibility)
ema = pxv.ewm(span=EMA_SPAN, adjust=True).mean()
mom = pxv / pxv.shift(MOM_LAG) - 1.0
hist_n = pxv.notna().cumsum()

# ------------------------------------------------------- rebalance schedule
# last SPY trading day of each month, from Dec 2015 (so the strategy is
# invested from the start of the 2016 window) through the last full month-end.
months = {}
for d in cal:
    months[(d.year, d.month)] = d
last_day = cal[-1]
# last trading day of each month from Dec 2015 on; the month containing the
# final close (Nov 2026, partial) is excluded — its "month-end" is not real.
rebal_dates = sorted(d for (y, m), d in months.items()
                     if (y, m) >= (2015, 12)
                     and not (y == last_day.year and m == last_day.month))
rebal_set = set(rebal_dates)
print(f"\nrebalance dates: {len(rebal_dates)}  first={rebal_dates[0].date()}  last={rebal_dates[-1].date()}")

# ------------------------------------------------------------- simulation
shares = {t: 0.0 for t in UNIVERSE}
cash = CAPITAL
equity_rows = []
trade_log = []          # (date, buys, sells, cost, n_held_after)
total_buys = total_sells = total_costs = 0.0
full_months = 0

sim_days = [d for d in cal if d >= rebal_dates[0]]
for d in sim_days:
    prices = pxv_ff.loc[d]
    equity = cash + sum(shares[t] * prices[t] for t in UNIVERSE
                        if shares[t] != 0 and not np.isnan(prices[t]))
    if d in rebal_set:
        raw = pxv.loc[d]
        elig = []
        for t in UNIVERSE:
            if np.isnan(raw[t]):
                continue
            if hist_n.loc[d, t] < MIN_HIST:
                continue
            if np.isnan(ema.loc[d, t]) or np.isnan(mom.loc[d, t]):
                continue
            if raw[t] > ema.loc[d, t]:
                elig.append((t, mom.loc[d, t]))
        elig.sort(key=lambda x: x[1], reverse=True)
        chosen = [t for t, _ in elig[:TOP_N]]
        if len(chosen) == TOP_N:
            full_months += 1
        target = {t: (equity / TOP_N if t in chosen else 0.0) for t in UNIVERSE}
        # guard: 0 shares x NaN price (e.g. SNDK pre-2025) must be 0, not NaN
        current = {t: (shares[t] * prices[t] if not np.isnan(prices[t]) else 0.0)
                   for t in UNIVERSE}
        traded = sum(abs(target[t] - current[t]) for t in UNIVERSE)
        cost = COST_RATE * traded
        scale = (equity - cost) / equity if equity > 0 else 0.0
        buys = sells = 0.0
        for t in UNIVERSE:
            delta = target[t] * scale - current[t]
            if delta > 0:
                buys += delta
            else:
                sells += -delta
            shares[t] = (target[t] * scale) / prices[t] if prices[t] > 0 else 0.0
        cash = equity - cost - sum(target[t] * scale for t in UNIVERSE)
        total_buys += buys
        total_sells += sells
        total_costs += cost
        trade_log.append((d, buys, sells, cost, len(chosen), tuple(chosen)))
        equity = cash + sum(shares[t] * prices[t] for t in UNIVERSE
                            if shares[t] != 0 and not np.isnan(prices[t]))
    equity_rows.append((d, equity))

eq = pd.Series(dict(equity_rows)).sort_index()
eq.name = "strategy"
eq.to_csv(os.path.join(HERE, "equity_strategy.csv"))

# ------------------------------------------------------------- benchmarks
base_date = rebal_dates[0]                       # Dec 31, 2015 close
spy_eq = CAPITAL * pxv_ff[BENCH] / pxv_ff.loc[base_date, BENCH]
spy_eq = spy_eq[spy_eq.index >= base_date].rename("spy")

basket_names, basket_excluded = [], []
for t in UNIVERSE:
    s = pxv[t]
    first_ok = (not np.isnan(s.loc[base_date])) and s.first_valid_index() <= cal[cal >= pd.Timestamp("2015-06-01")][0]
    gap_free = s.loc[base_date:latest].notna().mean() > 0.999
    if first_ok and gap_free:
        basket_names.append(t)
    else:
        basket_excluded.append(t)
basket_eq = sum(CAPITAL / len(basket_names) * pxv_ff[t] / pxv_ff.loc[base_date, t]
                for t in basket_names)
basket_eq = basket_eq[basket_eq.index >= base_date].rename("basket")
print(f"\nbasket B&H names ({len(basket_names)}): {basket_names}")
print(f"basket B&H excluded: {basket_excluded}")

spy_eq.to_csv(os.path.join(HERE, "equity_spy.csv"))
basket_eq.to_csv(os.path.join(HERE, "equity_basket.csv"))

# --------------------------------------------------------------- metrics
def metrics(series, start=None, end=None):
    s = series.copy()
    if start is not None:
        s = s[s.index >= start]
    if end is not None:
        s = s[s.index <= end]
    s = s.dropna()
    rets = s.pct_change().dropna()
    years = (s.index[-1] - s.index[0]).days / 365.25
    total = s.iloc[-1] / s.iloc[0] - 1
    cagr = (s.iloc[-1] / s.iloc[0]) ** (1 / years) - 1
    sharpe = rets.mean() / rets.std() * np.sqrt(252) if rets.std() > 0 else np.nan
    vol = rets.std() * np.sqrt(252)
    dd = (s / s.cummax() - 1).min()
    return {"start": str(s.index[0].date()), "end": str(s.index[-1].date()),
            "final_value": round(float(s.iloc[-1]), 2),
            "total_return_pct": round(float(total) * 100, 2),
            "cagr_pct": round(float(cagr) * 100, 2),
            "sharpe": round(float(sharpe), 3),
            "max_dd_pct": round(float(dd) * 100, 2),
            "vol_pct": round(float(vol) * 100, 2)}

is_end = cal[cal < SPLIT][-1]
out = {
    "window": {"start": str(eq.index[0].date()), "end": str(eq.index[-1].date())},
    "strategy_full": metrics(eq),
    "strategy_is": metrics(eq, end=is_end),
    "strategy_oos": metrics(eq, start=is_end),
    "spy_full": metrics(spy_eq),
    "spy_is": metrics(spy_eq, end=is_end),
    "spy_oos": metrics(spy_eq, start=is_end),
    "basket_full": metrics(basket_eq),
    "basket_is": metrics(basket_eq, end=is_end),
    "basket_oos": metrics(basket_eq, start=is_end),
}
# strategy segment costs / turnover
tl = pd.DataFrame(trade_log, columns=["date", "buys", "sells", "cost", "n_held", "chosen"])
tl.to_csv(os.path.join(HERE, "trade_log.csv"), index=False)
years_full = (eq.index[-1] - eq.index[0]).days / 365.25
avg_eq = float(eq.mean())
out["trading"] = {
    "n_rebalances": int(len(tl)),
    "total_buys": round(float(tl.buys.sum()), 2),
    "total_sells": round(float(tl.sells.sum()), 2),
    "total_costs": round(float(tl.cost.sum()), 2),
    "costs_is": round(float(tl.loc[tl.date < SPLIT, "cost"].sum()), 2),
    "costs_oos": round(float(tl.loc[tl.date >= SPLIT, "cost"].sum()), 2),
    "avg_equity": round(avg_eq, 2),
    "turnover_per_year": round(float((tl.buys.sum() + tl.sells.sum()) / 2 / avg_eq / years_full), 3),
    "pct_months_fully_invested": round(100 * full_months / len(tl), 1),
    "final_holdings": list(tl.iloc[-1]["chosen"]),
    "last_rebalance": str(tl.iloc[-1]["date"].date()),
}
# final holdings with weights at latest close
lp = pxv_ff.loc[eq.index[-1]]
wts = {}
for t in out["trading"]["final_holdings"]:
    wts[t] = round(float(shares[t] * lp[t] / eq.iloc[-1]) * 100, 1)
out["trading"]["final_weights_pct"] = wts
out["trading"]["final_cash_pct"] = round(float(cash / eq.iloc[-1]) * 100, 1)
out["basket_names"] = basket_names
out["basket_excluded"] = basket_excluded

# survival bar (spec, applied exactly)
def bar(m_strat, m_spy):
    return {
        "sharpe_gt_spy": bool(m_strat["sharpe"] > m_spy["sharpe"]),
        "maxdd_smaller_than_spy": bool(abs(m_strat["max_dd_pct"]) < abs(m_spy["max_dd_pct"])),
        "cagr_within_2pp_of_spy": bool(m_strat["cagr_pct"] >= m_spy["cagr_pct"] - 2.0),
    }
out["survival_full"] = bar(out["strategy_full"], out["spy_full"])
out["survival_oos"] = bar(out["strategy_oos"], out["spy_oos"])
out["survives"] = all(out["survival_full"].values()) and all(out["survival_oos"].values())

with open(os.path.join(HERE, "metrics.json"), "w") as f:
    json.dump(out, f, indent=2)
print("\n" + json.dumps(out, indent=2))
