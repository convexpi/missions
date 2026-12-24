# Industry momentum timing

**Lab exercise 2 · 15–20 minutes · after Mission 1**

Two analysts choose the same three industries to buy and three to short every month. Their rule says the new weights take effect on the first trading day after month-end. One implementation shifts a monthly row and carries it forward. The other looks up the latest target dated strictly before each trading day.

**Hypothesis.** The two implementations earn identical daily returns. Test this even if your own prediction is different.

## Run the comparison

1. Open the [timing exercise](https://convexpi.ai/research/timing). Record your prediction before running either rule.
2. Run both rules. The comparison holds the rankings, industry file, dates and zero trading costs fixed. The only change is how the dated weights reach the trading calendar.
3. Inspect the Friday before Sunday, April 30, 2000 and the following Monday. Which dated signal and which short positions does each rule use on May 1? Find the first date on which the monthly shift uses April’s target.
4. Record both gross Sharpe values and subtract A from B before rounding to three decimals. Check how many days have different returns. Why might the holdings differ on more days than the returns?
5. Explain whether the evidence supports the hypothesis. Cite a dated position change and justify the execution rule independently of which Sharpe is higher. Name one limitation and propose a test that would address it.

## What to hand in

Download the text report and the daily comparison CSV. Send the report through your instructor’s usual course channel and keep the CSV for verification. The numerical check gives feedback. The instructor grades your reasoning separately. This exercise uses historical data and has no live submission, account or leaderboard requirement.

## Offline route

Save [timing.py](https://convexpi.ai/research/timing.py) and [ff_12industry_daily.csv](https://convexpi.ai/data/ff_12industry_daily.csv) together before losing connectivity. Record your prediction on paper first. Run the following in that folder with Python, pandas and NumPy installed.

```bash
python timing.py
```

Use the printed results and the dated short positions for steps 3–5. Hand in a plain text report with your prediction, sample dates, number of sessions, two Sharpe values, difference, number of different returns, dated trade evidence, conclusion, limitation and next test. Include the file digest in the script. Keep the same fixed sample when checking a classmate’s calculation.
