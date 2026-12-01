#!/usr/bin/env python
"""Recent-window analysis for Project 4 RESULTS.md (Shravan's addition):
mid-Aug 2026 -> latest close. Reads cached prices + trade log; applies the
frozen rules' eligibility/ranking to explain every entry/exit."""
import json
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
UNIVERSE = ["AAPL", "MSFT", "NVDA", "AVGO", "AMZN", "GOOGL", "META", "TSLA",
            "NFLX", "CRM", "ORCL", "QCOM", "TXN", "AMD", "MU", "MRVL",
            "LRCX", "AMAT", "KLAC", "SNDK"]

px = pd.read_csv(os.path.join(HERE, "prices_raw.csv"), index_col=0, parse_dates=True)
px.index = pd.to_datetime(px.index)
px = px.sort_index()
cal = px.index[px["SPY"].notna()]
pxv = px.reindex(cal)
ema = pxv.ewm(span=200, adjust=True).mean()
mom = pxv / pxv.shift(126) - 1.0
hist_n = pxv.notna().cumsum()

tl = pd.read_csv(os.path.join(HERE, "trade_log.csv"), parse_dates=["date"])
tl["chosen"] = tl["chosen"].apply(lambda s: tuple(x.strip().strip("'") for x in s.strip("()").split(",") if x.strip()))

latest = cal[-1]
win_start = pd.Timestamp("2026-08-14")   # ~3 months before latest close

def elig_table(d):
    rows = []
    for t in UNIVERSE:
        c = pxv.loc[d, t]
        if np.isnan(c) or hist_n.loc[d, t] < 252 or np.isnan(ema.loc[d, t]) or np.isnan(mom.loc[d, t]):
            rows.append((t, c, np.nan, np.nan, False))
        else:
            rows.append((t, c, ema.loc[d, t], mom.loc[d, t], c > ema.loc[d, t]))
    el = sorted([r for r in rows if r[4]], key=lambda r: r[3], reverse=True)
    rank = {r[0]: i + 1 for i, r in enumerate(el)}
    return {r[0]: {"close": r[1], "ema": r[2], "mom126": r[3], "above_ema": r[4],
                   "rank": rank.get(r[0])} for r in rows}

# rebalances whose holdings cover the window: last one before win_start + all inside
tlw = tl[(tl.date >= pd.Timestamp("2026-07-01")) & (tl.date <= latest)]
events = []
prev = None
for _, row in tlw.iterrows():
    d, chosen = row["date"], list(row["chosen"])
    tab = elig_table(d)
    ev = {"date": str(d.date()), "holdings": chosen, "entries": [], "exits": []}
    if prev is not None:
        for t in chosen:
            if t not in prev:
                ev["entries"].append({"name": t, "rank": tab[t]["rank"],
                                      "mom126_pct": round(tab[t]["mom126"] * 100, 1)})
        for t in prev:
            if t not in chosen:
                if not tab[t]["above_ema"]:
                    reason = "fell below EMA200"
                else:
                    reason = f"fell out of top 5 (momentum rank #{tab[t]['rank']})"
                ev["exits"].append({"name": t, "reason": reason})
    events.append(ev)
    prev = chosen

# window returns from equity curves
def window_ret(fname, col):
    s = pd.read_csv(os.path.join(HERE, fname), index_col=0, parse_dates=True)[col]
    return round(float(s.loc[latest] / s.loc[win_start] - 1) * 100, 2)

# current top-5 as of latest close (hypothetical rebalance at latest close)
tab_now = elig_table(latest)
ranked_now = sorted([(t, v) for t, v in tab_now.items() if v["above_ema"]],
                    key=lambda kv: kv[1]["mom126"], reverse=True)
current_top5 = [{"name": t, "mom126_pct": round(v["mom126"] * 100, 1),
                 "close": round(v["close"], 2), "ema200": round(v["ema"], 2)}
                for t, v in ranked_now[:5]]

out = {
    "window": {"start": str(win_start.date()), "end": str(latest.date())},
    "strategy_ret_pct": window_ret("equity_strategy.csv", "strategy"),
    "spy_ret_pct": window_ret("equity_spy.csv", "spy"),
    "basket_ret_pct": window_ret("equity_basket.csv", "basket"),
    "events": events,
    "current_top5_asof_latest_close": current_top5,
    "sndk_ever_held": bool(any("SNDK" in c for c in tl["chosen"])),
    "sndk_first_eligible_note": "SNDK first valid price 2025-02-13; 252-day history reached ~Feb 2026",
}
with open(os.path.join(HERE, "recent_window.json"), "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
