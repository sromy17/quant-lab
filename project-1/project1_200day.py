#!/usr/bin/env python3
"""
Quant Lab — Project 1: "The 200-Day Question"

Frozen spec (from Quant Lab - Research Brief.md, section 7 — do not tune):
  - Instrument: SPY daily, dividend-adjusted closes.
  - Rule: position for day t is LONG SPY if close at t-1 > SMA(N) computed on
    closes through t-1; otherwise CASH (0% return). Signal strictly lagged
    one day — position series IS the signal series shifted by 1 (no lookahead
    by construction).
  - Variants: N = 200 (primary), 150 and 250 (robustness, identical rules).
  - Costs: 0.05% charged on every switch (into SPY or into cash).
  - Windows (decided in advance): in-sample 2000-01-01..2015-12-31,
    out-of-sample 2016-01-01..end of data, full = 2000-01-01..end of data.
    (1999 data exists only to warm up the 200-day average.)
  - Benchmark: buy-and-hold SPY over identical windows.
  - Metrics: CAGR, annualized volatility, Sharpe (0% risk-free, stated),
    max drawdown, % days invested, number of switches, total costs paid.

Inputs:  ../data/spy_daily.csv  (cached yfinance download, auto_adjust=True)
Outputs: project1_results.csv, equity_curves.png (in this folder)

Run: ~/workspace/quant-lab/.venv/bin/python project1_200day.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA_CSV = HERE.parent / "data" / "spy_daily.csv"

COST_PER_SWITCH = 0.0005  # 0.05% on every switch, in or out
TRADING_DAYS = 252

WINDOWS = {
    "IS 2000-2015": ("2000-01-01", "2015-12-31"),
    "OOS 2016-2026": ("2016-01-01", None),  # None = end of data
    "Full 2000-2026": ("2000-01-01", None),
}
VARIANTS = [150, 200, 250]


def load_prices() -> pd.Series:
    """Load adjusted SPY closes from the cached yfinance CSV.

    The cache was saved straight from yfinance, so it carries a 3-row
    header (Price / Ticker / Date). We keep the 'Price' row as the header
    and drop the other two.
    """
    df = pd.read_csv(DATA_CSV, header=0, skiprows=[1, 2], index_col=0)
    df.index = pd.to_datetime(df.index)
    df = df.sort_index()
    close = df["Close"].astype(float)
    close.name = "Close"
    return close


def build_strategy(close: pd.Series, lookback: int) -> pd.DataFrame:
    """Return daily frame with position, strategy return, and cost columns.

    No-lookahead construction: the signal decided at close of day t-1 is
    `signal`; the position that earns day t's return is signal.shift(1).
    """
    sma = close.rolling(lookback).mean()
    signal = (close > sma).astype(float)  # decided at close of day t
    signal[sma.isna()] = np.nan  # no signal until the average exists
    position = signal.shift(1).fillna(0.0)  # earns NEXT day's return

    asset_ret = close.pct_change().fillna(0.0)
    switches = position.diff().abs().fillna(0.0)  # 1.0 on a switch day
    cost = switches * COST_PER_SWITCH
    strat_ret = position * asset_ret - cost

    return pd.DataFrame(
        {
            "close": close,
            "position": position,
            "asset_ret": asset_ret,
            "strat_ret": strat_ret,
            "switch": switches,
            "cost": cost,
        }
    )


def window_metrics(frame: pd.DataFrame, ret_col: str, start: str, end) -> dict:
    """Compute the frozen metric set for one window of a daily return frame."""
    if end is None:
        w = frame.loc[start:]
    else:
        w = frame.loc[start:end]
    r = w[ret_col]
    n = len(r)

    equity = (1.0 + r).cumprod()
    total_return = equity.iloc[-1] - 1.0
    cagr = (1.0 + total_return) ** (TRADING_DAYS / n) - 1.0
    vol = r.std(ddof=1) * np.sqrt(TRADING_DAYS)
    sharpe = (r.mean() / r.std(ddof=1)) * np.sqrt(TRADING_DAYS) if r.std(ddof=1) > 0 else np.nan

    curve = pd.concat([pd.Series([1.0], index=[w.index[0]]), equity])
    max_dd = (curve / curve.cummax() - 1.0).min()

    return {
        "CAGR %": 100 * cagr,
        "Vol %": 100 * vol,
        "Sharpe": sharpe,
        "MaxDD %": 100 * max_dd,
        "% invested": 100 * w["position"].mean(),
        "Switches": int(w["switch"].sum()),
        "Costs paid %": 100 * w["cost"].sum(),  # summed daily cost charges
    }


def main() -> None:
    close = load_prices()
    print(f"Data: {close.index[0].date()} to {close.index[-1].date()} "
          f"({len(close)} rows)")

    rows = []
    frames = {}

    # Benchmark: always invested, no costs.
    bh = pd.DataFrame(
        {
            "close": close,
            "position": 1.0,
            "asset_ret": close.pct_change().fillna(0.0),
            "switch": 0.0,
            "cost": 0.0,
        }
    )
    bh["strat_ret"] = bh["asset_ret"]
    frames["Buy & Hold"] = bh

    for n in VARIANTS:
        frames[f"SMA{n}"] = build_strategy(close, n)

    for name, frame in frames.items():
        for wname, (start, end) in WINDOWS.items():
            m = window_metrics(frame, "strat_ret", start, end)
            m = {"Strategy": name, "Window": wname, **m}
            rows.append(m)

    results = pd.DataFrame(rows)
    results.to_csv(HERE / "project1_results.csv", index=False)
    pd.set_option("display.width", 200)
    print(results.to_string(index=False, float_format=lambda x: f"{x:,.2f}"))

    # ---- Episode checks (for honest observations in the write-up) ----
    s200 = frames["SMA200"]
    print("\nEpisode check — total return within window (SMA200 vs Buy & Hold):")
    for label, (s, e) in {
        "2008 (GFC year)": ("2008-01-01", "2008-12-31"),
        "2020 (COVID)": ("2020-01-01", "2020-12-31"),
        "2022 (bear year)": ("2022-01-01", "2022-12-31"),
        "2015-2016 (whipsaw)": ("2015-01-01", "2016-12-31"),
    }.items():
        a = (1 + s200.loc[s:e, "strat_ret"]).prod() - 1
        b = (1 + bh.loc[s:e, "strat_ret"]).prod() - 1
        print(f"  {label}: SMA200 {100*a:+.1f}%  vs  B&H {100*b:+.1f}%")

    # ---- Chart: equity curves (log) + drawdown panel, full period ----
    full_start = WINDOWS["Full 2000-2026"][0]
    eq200 = (1 + s200.loc[full_start:, "strat_ret"]).cumprod()
    eqbh = (1 + bh.loc[full_start:, "strat_ret"]).cumprod()
    dd200 = eq200 / eq200.cummax() - 1
    ddbh = eqbh / eqbh.cummax() - 1

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(11, 7), sharex=True,
        gridspec_kw={"height_ratios": [2, 1]},
    )
    ax1.plot(eq200.index, eq200.values, label="SMA200 trend filter (after costs)", lw=1.2)
    ax1.plot(eqbh.index, eqbh.values, label="Buy & Hold SPY", lw=1.2)
    ax1.set_yscale("log")
    ax1.set_ylabel("Growth of $1 (log scale)")
    ax1.set_title("Project 1 — The 200-Day Question: SPY trend filter vs buy-and-hold, 2000-2026")
    ax1.legend(loc="upper left")
    ax1.grid(True, which="both", alpha=0.3)

    ax2.fill_between(dd200.index, 100 * dd200.values, 0, alpha=0.4, label="SMA200 drawdown")
    ax2.fill_between(ddbh.index, 100 * ddbh.values, 0, alpha=0.4, label="Buy & Hold drawdown")
    ax2.set_ylabel("Drawdown %")
    ax2.legend(loc="lower left")
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(HERE / "equity_curves.png", dpi=150)
    print(f"\nSaved {HERE / 'project1_results.csv'} and {HERE / 'equity_curves.png'}")


if __name__ == "__main__":
    main()
