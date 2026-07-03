# Lectures

Short, self-contained explainers behind the missions — each builds a single idea from scratch in a
runnable notebook. They're also first-class on the platform at
[convexpi.ai/lectures](https://www.convexpi.ai/lectures).

| Lecture | What it builds | Notebook |
|---|---|---|
| **Evaluating a Factor: the Information Coefficient** | Rank IC, IC information ratio, signal decay — measure predictive power before you backtest | `lectures/factor_evaluation.ipynb` |
| **p-Hacking & the Multiple-Comparisons Trap** | Why searching many signals inflates false positives; Bonferroni/FDR; out-of-sample as the judge | `lectures/p_hacking.ipynb` |
| **Do Our Markets Look Real? Stylized Facts** | Heavy tails, volatility clustering, return autocorrelation — Gaussian vs GARCH via `finmlsim` | `lectures/stylized_facts.ipynb` |
| **Optimal Execution: the Almgren-Chriss Frontier** | Market impact vs. timing risk; the execution efficient frontier via `finmlsim` | `lectures/optimal_execution.ipynb` |

Each notebook has an *Open in Colab* badge at the top. The IC and p-hacking lectures underpin
Missions 1 & 3; stylized facts and optimal execution connect to Mission 8 (the cost of trading).
