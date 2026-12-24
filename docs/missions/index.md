# Missions

Missions are the core learning units. Each is a self-contained Jupyter notebook that walks students through a concept by having them build, break, and fix a real strategy.

The notebooks live in `missions/` in the repo and can be opened in Google Colab with one click.

**All nine missions** are available in **Python, R, and Julia** — the same mission, scored (or simulated) by the same engine. Look for `notebook.ipynb` (Python), `notebook_r.ipynb` (R), and `notebook_julia.ipynb` (Julia) in each mission folder. (The Arena missions 2/6/7 drive the same live server / simulators from R and Julia via the language's Python bridge.)

| # | Mission | Core concept | Skills |
|---|---|---|---|
| 1 | [Overfitting Game](mission-01.md) | IS vs OOS Sharpe | Grid-search trap, grade report interpretation |
| 2 | [Market Maker](mission-02.md) | Inventory risk | Adverse selection, PnL attribution |
| 3 | [Alpha Discovery](mission-03.md) | Signal validation | IC analysis, FDR correction, walk-forward |
| 4 | [Strategy Library](mission-04.md) | Multi-factor composites | Combining signals, IC-weighting |
| 5 | [Real Data](mission-05.md) | Out-of-sample on real markets | Factor decay, macro regimes, yfinance |
| 6 | [Advanced Agents](mission-06.md) | Optimal market making | Inventory-aware quoting, adverse selection |
| 7 | [Queue Dynamics](mission-07.md) | Realistic microstructure (L3) | Queue position, latency, the cancel race |
| 8 | [Cost of Trading](mission-08.md) | Optimal execution | Market impact vs. timing risk, Almgren-Chriss |
| 9 | [Pairs Trading](mission-09.md) | Statistical arbitrage | Cointegration, mean reversion, spread trading |

After Mission 1, complete [Lab exercise 2 on industry timing](timing.md). It uses fixed historical portfolios. Mission 2 remains the separate market-making exercise.

## Design principles

- Each mission has a **known failure mode** that students are expected to encounter and diagnose.
- Grading uses a **hidden holdout** — students cannot know the OOS period in advance.
- The **AI tutor** is available at `/tutor` for coaching on any mission.
- Missions build on each other: Mission 1 teaches overfitting before Mission 3 tests signal discovery.
