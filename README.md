# Quant Lab

A quantitative / systematic trading **learning** project: research,
backtests, and a strictly paper-traded journal. No real money — the
standing rules (see `Quant Lab - The Rules.md`) require a completed
backtest, 3 months of logged paper trading, a joint review, and a
Fidelity policy check before any live capital is even discussed.

## Contents

- `Quant Lab - Research Brief.md` / `Quant Lab - The Rules.md` —
  project charter and the binding rules.
- `project-1/` — SMA-200 trend strategy on SPY (`project1_200day.py`,
  results + equity curves). Paper-traded from Oct 26, 2026.
- `project-2/` — time-series momentum variant (`project2_tsmom.py`).
- `project-4/` — basket strategy backtest (`backtest.py`, trade log,
  metrics).
- `paper-trading/journal.md` — the paper-trading journal.
- `data/` — price data (SPY daily).
- `fidelity-policy-scan.md`, `policy-verification-capture-2026-11-02.md`
  — employer policy research.

## Run a backtest

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install pandas numpy curl_cffi
python project-1/project1_200day.py
```
