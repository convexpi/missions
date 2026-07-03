# Mission 9: Pairs Trading · advanced elective

**Notebooks** — pick your language; the grader scores all of them identically:

| Language | Notebook |
|---|---|
| Python | `missions/mission_09_pairs_trading/notebook.ipynb` |
| R | `missions/mission_09_pairs_trading/notebook_r.ipynb` |
| Julia | `missions/mission_09_pairs_trading/notebook_julia.ipynb` |

## Learning objectives

- Distinguish **correlation** from **cointegration** — and why only the latter gives a tradeable spread
- Test for cointegration (OLS hedge ratio + ADF / Engle–Granger) and form a stationary spread
- Trade the spread with a **z-score** entry/exit rule and evaluate it
- See **spurious cointegration**: how scanning many pairs manufactures false equilibria that break out of sample
