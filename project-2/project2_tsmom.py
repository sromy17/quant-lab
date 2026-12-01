#!/usr/bin/env python3
"""
Project 2 — Diversified Time-Series Momentum (long/flat ETF version of
Moskowitz, Ooi & Pedersen 2012, "Time Series Momentum", J. Financial Economics).

FROZEN SPEC — implemented exactly as written, no tuning:
  Universe (9 ETFs): SPY, EFA, EEM (equities); IEF, TLT, LQD (bonds);
                    DBC, GLD (commodities / gold); VNQ (real estate).
  Data: daily dividend-adjusted closes, yfinance, from 2006-01-01.
  Trading starts at the first month-end where EVERY asset has a full
  12-month (252-trading-day) lookback.
  Signal (monthly, at month-end close): trailing lookback return > 0 -> long,
  otherwise cash. Long/flat only — the original paper is long/short; this is
  the unleveraged, retail-realistic variant.
  Execution: signal computed on month-end close; positions are set at that
  close and earn returns starting the NEXT trading day. No lookahead.
  Sizing (vol-capped equal weight, no leverage):
      weight_i = (1/9) * min(1, 0.15 / sigma_i)
  where sigma_i is asset i's annualized volatility from its trailing 63
  trading days of daily returns at the rebalance date. Remainder is cash @ 0%.
  Holdings drift between monthly rebalances (share accounting); weights reset
  only at rebalances.
  Costs: 0.05% x turnover at every rebalance, turnover = sum |delta weight_i|
  measured against the drifted (pre-trade) weights.
  Lookbacks: 12 months (252d) = primary; 10 months (210d) and 6 months (126d)
  = pre-specified robustness variants, identical everything else.
  Windows: IS = trading start -> 2015-12-31; OOS = 2016-01-01 -> data end.
  Benchmarks on identical windows: buy-and-hold SPY; 60/40 SPY/IEF rebalanced
  monthly; equal-weight (1/9) buy-and-hold of the same universe, rebalanced
  monthly. Benchmarks are charged the same 0.05% x turnover cost model at
  their rebalances (including the initial allocation), for symmetry.
  Metrics: CAGR, annualized vol, Sharpe (0% risk-free), max drawdown,
  average % invested, annual turnover, total costs.

Regenerates: project2_results.csv, equity_curves.png, and prints diagnostics.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf

HERE = Path(__file__).resolve().parent

TICKERS = ["SPY", "EFA", "EEM", "IEF", "TLT", "LQD", "DBC", "GLD", "VNQ"]
DATA_START = "2006-01-01"
COST_RATE = 0.0005          # 0.05% per unit of turnover
VOL_CAP = 0.15              # per-asset vol cap in the sizing rule
VOL_WINDOW = 63             # trading days for sigma_i
TD = 252                    # trading days per year
LOOKBACKS = {"TSMOM-6M": 126, "TSMOM-10M": 210, "TSMOM-12M": 252}
IS_END = pd.Timestamp("2015-12-31")
OOS_START = pd.Timestamp("2016-01-01")


# ---------------------------------------------------------------- data ----
def load_prices() -> pd.DataFrame:
    """Daily adjusted closes for the 9-ETF universe, aligned on the common
    calendar (rows kept only where every asset has a price)."""
    raw = yf.download(TICKERS, start=DATA_START, auto_adjust=True, progress=False)
    if isinstance(raw.columns, pd.MultiIndex):
        px = raw["Close"].copy()
    else:  # pragma: no cover - older yfinance layouts
        px = raw.copy()
    px = px.reindex(columns=TICKERS)
    first_valid = {t: px[t].first_valid_index() for t in TICKERS}
    px = px.dropna(how="any")
    px = px[(px > 0).all(axis=1)]
    print("Per-ticker first valid date (pre-alignment):")
    for t, d in first_valid.items():
        print(f"  {t}: {d.date() if d is not None else None}")
    print(f"Aligned price frame: {len(px)} rows, "
          f"{px.index[0].date()} -> {px.index[-1].date()}")
    return px


def month_end_positions(index: pd.DatetimeIndex) -> np.ndarray:
    """Positional indices of the last trading day of each calendar month."""
    months = index.to_period("M")
    is_last = np.ones(len(index), dtype=bool)
    is_last[:-1] = np.asarray(months[:-1]) != np.asarray(months[1:])
    return np.where(is_last)[0]


# -------------------------------------------------------------- engine ----
def run_engine(px: pd.DataFrame, rebalance_pos: np.ndarray, target_fn):
    """Share-accounting portfolio engine.

    target_fn(i) returns the target weight vector at the close of day i
    (positional index). At a rebalance, weights are reset at that close
    (positions then earn returns from the next trading day on), turnover is
    measured vs the drifted pre-trade weights, and cost = COST_RATE x
    turnover x portfolio value is deducted. Between rebalances, share counts
    are fixed so weights drift with prices; uninvested weight is cash at 0%.

    Returns (values, invested_fraction, events) where events is a list of
    (date, turnover, cost_amount). Portfolio starts as $1.00 cash before the
    first rebalance."""
    P = px.to_numpy(dtype=float)
    n_days, n_assets = P.shape
    rebalance_set = set(int(i) for i in rebalance_pos)
    shares = np.zeros(n_assets)
    cash = 1.0
    start = int(rebalance_pos[0])
    values, invfrac, events = {}, {}, []
    for i in range(start, n_days):
        v_assets = float(shares @ P[i])
        v_total = v_assets + cash
        if i in rebalance_set:
            w_cur = (shares * P[i]) / v_total
            w_tgt = np.asarray(target_fn(i), dtype=float)
            turnover = float(np.abs(w_tgt - w_cur).sum())
            cost = COST_RATE * turnover * v_total
            v_post = v_total - cost
            shares = w_tgt * v_post / P[i]
            cash = v_post * (1.0 - float(w_tgt.sum()))
            events.append((px.index[i], turnover, cost))
            v_assets = float(shares @ P[i])
            v_total = v_assets + cash
        values[px.index[i]] = v_total
        invfrac[px.index[i]] = v_assets / v_total if v_total > 0 else 0.0
    return pd.Series(values), pd.Series(invfrac), events


def make_tsmom_fn(px: pd.DataFrame, lookback: int):
    P = px.to_numpy(dtype=float)
    R = px.pct_change().to_numpy(dtype=float)  # R[i] = return realized on day i
    n_assets = P.shape[1]

    def fn(i: int) -> np.ndarray:
        trailing = P[i] / P[i - lookback] - 1.0
        vol = R[i - VOL_WINDOW + 1: i + 1].std(axis=0, ddof=1) * np.sqrt(TD)
        scale = np.minimum(1.0, VOL_CAP / vol)
        return np.where(trailing > 0, (1.0 / n_assets) * scale, 0.0)

    return fn


# -------------------------------------------------------------- metrics ---
def window_stats(values: pd.Series, invfrac: pd.Series, events,
                 w_start: pd.Timestamp, w_end: pd.Timestamp) -> dict:
    """Metrics for one window. Daily returns are taken from the full value
    series, so the first return of a window is measured against the value at
    the close just before the window (for IS / full, against the $1.00
    starting cash, which books the initial allocation cost)."""
    r_full = values.pct_change()
    r_full.iloc[0] = values.iloc[0] / 1.0 - 1.0  # anchor: $1.00 pre-start cash
    mask = (values.index >= w_start) & (values.index <= w_end)
    r = r_full[mask]
    n = len(r)
    growth = float((1.0 + r).prod())
    cagr = growth ** (TD / n) - 1.0
    vol = float(r.std(ddof=1)) * np.sqrt(TD)
    sharpe = float(r.mean()) / float(r.std(ddof=1)) * np.sqrt(TD)
    path = (1.0 + r).cumprod()
    max_dd = float((path / path.cummax() - 1.0).min())
    anchor_value = 1.0 if w_start <= values.index[0] else float(
        values.loc[:w_start - pd.Timedelta(days=1)].iloc[-1])
    ev = [(d, t, c) for (d, t, c) in events if w_start <= d <= w_end]
    total_turnover = sum(t for _, t, _ in ev)
    total_costs = sum(c for _, _, c in ev)
    years = n / TD
    return {
        "CAGR %": 100 * cagr,
        "Vol %": 100 * vol,
        "Sharpe": sharpe,
        "Max DD %": 100 * max_dd,
        "Avg invested %": 100 * float(invfrac[mask].mean()),
        "Annual turnover": total_turnover / years,
        "Total costs %": 100 * total_costs / anchor_value,
    }


# ----------------------------------------------------------------- main ---
def main() -> None:
    px = load_prices()
    me_pos = month_end_positions(px.index)

    # Trading start: first month-end where every asset has a full 12-month
    # lookback (positional index >= 252 on the aligned calendar).
    eligible = me_pos[me_pos >= LOOKBACKS["TSMOM-12M"]]
    start_pos = int(eligible[0])
    start_date = px.index[start_pos]
    end_date = px.index[-1]
    rebal_pos = me_pos[me_pos >= start_pos]
    print(f"Trading start (first month-end with full 12M lookback for all "
          f"9 assets): {start_date.date()}  (positional index {start_pos})")

    portfolios = {}
    for name, lb in LOOKBACKS.items():
        portfolios[name] = run_engine(px, rebal_pos, make_tsmom_fn(px, lb))

    idx = {t: j for j, t in enumerate(TICKERS)}

    def fixed_fn(weights: dict):
        w = np.zeros(len(TICKERS))
        for t, x in weights.items():
            w[idx[t]] = x
        return lambda i: w.copy()

    portfolios["BH SPY"] = run_engine(px, np.array([start_pos]),
                                      fixed_fn({"SPY": 1.0}))
    portfolios["60/40"] = run_engine(px, rebal_pos,
                                     fixed_fn({"SPY": 0.6, "IEF": 0.4}))
    portfolios["EW universe"] = run_engine(
        px, rebal_pos, fixed_fn({t: 1.0 / 9 for t in TICKERS}))

    windows = {
        "IS": (start_date, IS_END),
        "OOS": (OOS_START, end_date),
        "Full": (start_date, end_date),
    }

    rows = []
    for name, (values, invfrac, events) in portfolios.items():
        for wname, (ws, we) in windows.items():
            s = window_stats(values, invfrac, events, ws, we)
            rows.append({"Strategy": name, "Window": wname, **s})
    res = pd.DataFrame(rows)
    res.to_csv(HERE / "project2_results.csv", index=False)

    pd.set_option("display.width", 200)
    print("\n=== RESULTS (all strategies x windows) ===")
    print(res.round(3).to_string(index=False))

    # Crisis / notable calendar-year returns (strategy + benchmarks).
    print("\n=== Calendar-year returns % (for honest observations) ===")
    year_rows = {}
    for name in ["TSMOM-12M", "BH SPY", "60/40", "EW universe"]:
        values = portfolios[name][0]
        r = values.pct_change()
        r.iloc[0] = values.iloc[0] / 1.0 - 1.0
        year_rows[name] = (1.0 + r).groupby(r.index.year).prod() - 1.0
    yrs = pd.DataFrame(year_rows) * 100
    print(yrs.loc[[2008, 2009, 2011, 2015, 2018, 2020, 2022, 2025]].round(2)
          .to_string())

    # What the main variant held through the big episodes (context checks).
    strat_values, _, strat_events = portfolios["TSMOM-12M"]
    r = strat_values.pct_change()
    r.iloc[0] = strat_values.iloc[0] / 1.0 - 1.0
    for label, a, b in [("GFC trough window 2007-10-09..2009-03-09",
                         "2007-10-09", "2009-03-09"),
                        ("COVID crash 2020-02-19..2020-03-23",
                         "2020-02-19", "2020-03-23"),
                        ("2022 bear year 2021-12-31..2022-12-30",
                         "2021-12-31", "2022-12-30")]:
        seg = r.loc[a:b]
        print(f"{label}: TSMOM-12M {(100 * ((1 + seg).prod() - 1)):+.2f}%  |  "
              f"SPY {(100 * ((1 + px['SPY'].pct_change().loc[a:b]).prod() - 1)):+.2f}%")

    # ---------------------------------------------------------------- chart
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(11, 7), sharex=True,
        gridspec_kw={"height_ratios": [3, 1.2]})
    for name in ["TSMOM-12M", "BH SPY", "60/40", "EW universe"]:
        values = portfolios[name][0]
        rr = values.pct_change()
        rr.iloc[0] = values.iloc[0] / 1.0 - 1.0
        path = (1.0 + rr).cumprod()
        ax1.plot(path.index, path.values, label=name, linewidth=1.2)
        dd = path / path.cummax() - 1.0
        ax2.plot(dd.index, 100 * dd.values, linewidth=0.9)
    ax1.set_yscale("log")
    ax1.set_ylabel("Growth of $1 (log scale)")
    ax1.set_title("Project 2 — Diversified TSMOM (12M) vs benchmarks")
    ax1.legend(loc="upper left")
    ax1.grid(True, which="both", alpha=0.25)
    ax2.set_ylabel("Drawdown %")
    ax2.grid(True, alpha=0.25)
    fig.tight_layout()
    fig.savefig(HERE / "equity_curves.png", dpi=130)
    print(f"\nWrote {HERE / 'project2_results.csv'} and "
          f"{HERE / 'equity_curves.png'}")


if __name__ == "__main__":
    main()
