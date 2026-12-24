# Instructor Guide — Quantitative Finance Lab

Start with the [Mission 1 assignment](missions/mission-01.md), [student packet](https://www.convexpi.ai/course/mission-1/student.zip) and [instructor guide with rubric](https://www.convexpi.ai/course/mission-1/instructor.pdf). The paper exercise works without a classroom or network. Use a private room for a graded attempt only after the instructor rehearsal succeeds.

---

## Course Overview

This is a hands-on quantitative finance course built around two platform components:

- **The Lab** — a synthetic equity market where students discover alpha signals, build multi-factor strategies, and submit them to an automated grader
- **The Arena** — a live limit order book where students deploy algorithmic agents and compete in real time

The nine missions scaffold students from first principles (overfitting) through professional-level topics (optimal market making, realistic microstructure, optimal execution, statistical arbitrage). Each mission is a self-contained notebook — available in Python, R, and Julia — and students submit strategies through the web platform.

---

## Suggested 14-Week Schedule

| Week | Mission | Topic | Arena session |
|------|---------|-------|---------------|
| 1 | — | Setup + Python/R/Julia review | — |
| 2 | **Mission 1** | Overfitting game; grade reports, IC analysis | — |
| 3 | **Mission 2** | Naive market maker | Open session (ungraded) |
| 4 | **Mission 3** | Alpha discovery; FDR, walk-forward | — |
| 5 | **Mission 4** | Strategy library; IC-weighted composites | Graded Season 1 |
| 6 | **Mission 5** | Real-data Lab | — |
| 7 | Mission 5 continued | Factor decay, macro regimes | — |
| 8 | **Mission 6** | Advanced Arena agents | Season 1 ends, Season 2 opens |
| 9 | **Mission 7** | Queue dynamics — the realistic (L3) exchange | Graded L3 session |
| 10 | **Mission 8** | Cost of trading — optimal execution (Almgren-Chriss) | — |
| 11 | **Mission 9** | Pairs trading — statistical arbitrage | — |
| 12 | Independent project | Research + build | Graded Season 2 |
| 13 | Independent project | Grand tournament | — |
| 14 | — | Final presentations | Season 2 ends |

---

## Second assessed Lab exercise

After Mission 1, allow 15–20 minutes for [industry momentum timing](missions/timing.md). Give learners the assignment link only. Use the [worked answer, rubric and five-person trial procedure](https://github.com/convexpi/missions/blob/main/assessment/industry-timing.md) after collecting their reports. Score the dated evidence and the limitation even if a learner initially predicted the wrong result.

---

## Pre-Semester Checklist

- Download the packet before class. Print the assignment single-sided and keep the sample report separate until students record their prediction.
- Decide whether this is paper practice, a notebook exercise or a private graded assignment. Verify the notebook version and keep its two submission switches off during practice.
- For graded use, confirm that the platform operator has completed the [release checks](https://github.com/convexpi/platform/blob/main/scripts/RELEASE.md). Rehearse enrollment, a valid grade, a written explanation and an accurate export in a separate room.
- Give students a private hand-in channel and explain the fallback. Record setup time and in-class assistance separately.

---

## Platform Features for Instructors

### Mission 1 private assignment

1. In **Dashboard → New classroom**, select **Assign Mission 1** before creating the room. Use a fresh classroom for each group. The room fixes its evaluation market at creation and links every official strategy to this assignment. Existing rooms keep their previous settings.
2. Share the invitation with the class. Save any UTC dates, then open the room. Use **Preview as student** to check the form without submitting.
3. Have students compare both frozen strategies locally with `SEND = False`. Ask them to record a prediction, the selected feature, how many variants they tried and the expected cost of turnover before viewing the practice holdout. Keep these notes with the notebook.
4. Ask for one chosen strategy via the classroom editor or the Python notebook. For the notebook, run the room’s destination lines before 5A and verify the displayed address. Set the API key privately. Enable sending in only the chosen cell. Every scored revision adds an attempt.
5. Ask students to write a response beside the saved report. They can explain a saved result after the room closes. Responses are visible to the student and room owner. Deleting a report removes the response.
6. Open **Assignment progress** and download the private roster CSV. Each row represents one current student. Check failures and missing reports before assessing work. Counts of saved jobs, grades and explanations can decrease after deletion. Scored attempts include deleted results. Local practice never enters the roster.

For this assignment, assess reproducible implementation (30%), validation design (25%), interpretation of uncertainty and costs (25%) and a justified follow-up experiment (20%). A negative hidden score can earn full credit. Read the explanation in the instructor view. The CSV omits prose and code.

### Optional lesson observations

Ask permission before observing. Explain the account link, timing, help log, categories, second exercise and when you will remove the records. Use **Rehearsal** for staff testing. Keep the private roster separate from observation downloads.

1. Start the clock in **Observe lesson** when giving the task, before sign-up. Link the student once enrolled and before submission. Record the first obstacle and time each intervention. End the observation even if the learner leaves before signing up.
2. Review the saved explanation for a plausible reason a strong training result could fail and one concrete next test. Record whether the student made a prediction before seeing results. The prediction can be wrong.
3. If you offer [industry timing](missions/timing.md), record whether it was assigned or voluntary. After verifying the submitted comparison and explanation, enter the original hand-in time in UTC. Use **Not offered** for learners who received no opportunity. Use **Unknown** when evidence is missing.
4. In **Review first obstacles and compare groups**, select your other Mission 1 classroom. Keep each group’s first-time starters in its own denominator. Look for a recurring obstacle before revising the lesson. Use a new room for a retest. Save the group totals privately, then erase observation records and downloads when the review ends.

The proposed pilot targets are 80% opening a valid personal report unaided within 30 minutes, 70% providing both parts of the explanation and 50% completing the second exercise within 14 days when offered. These measures evaluate delivery and learning. They do not affect individual grades.

### Instructor Dashboard

For a general classroom, open `/dashboard/instructor/[cohort-slug]` to review the following.

- **Queue stats** — pending/running/failed submissions, members with no submission
- **Student progress table** — submission count, best OOS Sharpe, alphas found, last status
- **Submission log** — full history with IS/OOS Sharpe and overfitting ratio per submission

### Arena Season Management

From the instructor dashboard, open the **Seasons** tab to:
- Create a new season (give it a name and optional description)
- End a season — this triggers an automatic Discord embed with the top-3 podium
- View the public season archive at `/seasons`

Suggested schedule:
- **Season 1 (Weeks 4–9):** open, ungraded — students build intuition
- **Season 2 (Weeks 12–14):** graded — counts toward final grade

### Per-Cohort Planted Alpha Config

For a general classroom, configure `cohorts.market_config` before accepting any submissions. The Mission 1 assignment locks this setting. Here is a general classroom example.

```json
{
  "planted_alphas": [
    {"feature": "mom_1m",  "strength_bps": 8,  "halflife_days": 20, "start_day": 0},
    {"feature": "val_bm",  "strength_bps": 3,  "halflife_days": 60, "start_day": 100}
  ]
}
```

The grader worker reads this at runtime. Use stronger alphas early in the semester (easier to discover), then reduce strength in later cohorts to increase difficulty.

---

## Grading Rubric

### Mission assignments (70% of grade)

Use the [Mission 1 criteria](#mission-1-private-assignment) for the private overfitting assignment. For other Lab missions, use the following general rubric.

| Criterion | Weight | Description |
|---|---|---|
| Correct implementation | 40% | Code runs without errors; strategy interface matches spec |
| OOS Sharpe > 0 | 20% | Strategy earns positive risk-adjusted return on holdout data |
| Overfitting ratio > 0.7 | 20% | OOS/IS Sharpe ratio — penalizes in-sample overfit |
| Written analysis | 20% | Student explains *why* their approach works (or fails) |

For the Arena missions without a Lab grader submission (Missions 2, 6, 7): assess notebook quality, correct use of the Arena API, and completeness of challenge solutions.

### Arena Season (30% of grade)

Final mark-to-market PnL on Season 2 leaderboard, normalized:
- Top 10%: A
- Top 30%: B
- Participated (positive PnL): C
- Negative PnL or no participation: D/F

---

## Common Student Issues

### "My strategy has high IS Sharpe but fails OOS"

Ask how many choices were made on training data, whether the same test period was used repeatedly and how much turnover cost. Compare the two Sharpe values and sample lengths. A ratio with a near-zero or negative denominator is difficult to interpret. One outcome cannot identify a cause.

### "The grader returned an error"

Check the status and report link before suggesting a retry. If a job is still running, use the paper report for discussion. For a failed job, review the visible error, strategy interface and output shape. Stop graded use if a completed job has no valid report. Ask the operator to reconcile it before any new attempt.

### "My Arena agent disconnects"

The Arena server requires a ping every 20 seconds. Have students check:
- They're running `websockets >= 11.0` (`pip install -q websockets`)
- Their `on_tick` method doesn't block for longer than ~1 second
- The Railway service hasn't hit its memory limit (check Railway logs)

### "I can't connect to the Arena"

Verify the health check is passing: `curl http://your-railway-url:8766/health`. If it fails, the Arena server may have crashed — check Railway logs and redeploy if necessary.

### "The Anomaly Graveyard / Seasons page isn't loading"

Both pages are server-rendered and read from static JSON files (`public/anomaly-stats.json`). If the file is missing or stale, run:

```bash
python deploy/compute_anomaly_stats.py
```

and commit the updated JSON. The GitHub Actions cron (`0 4 1 * *`) does this monthly automatically.

---

## Extending the Platform

### Adding a new mission

1. Create `missions/mission_10_*/notebook.ipynb` following the existing structure
2. Add an "Open in Colab" badge in the first cell
3. Add the mission to the table in `README.md`, `docs/missions/index.md`, and the `mkdocs.yml` nav

### Adding a new strategy to the library

Strategies live in `src/convexpi/lab/strategies.py`. Each strategy is a class with an `on_day()` method:

```python
class MyStrategy(Strategy):
    def on_day(self, day, features, prices, portfolio) -> np.ndarray:
        sig = features.get('mom_12m', np.zeros(len(prices)))
        return _ls_weights(sig)
```

Register it in the `STRATEGIES` dict at the bottom of the file. Add tests to `tests/lab/test_strategies.py`.

### Adding a new Arena agent

Agents live in `src/convexpi/arena/agents.py`. Extend `Agent` and override `on_tick()`:

```python
class MyAgent(Agent):
    def on_tick(self, state: MarketState) -> list[Order]:
        ...
```

Export from `src/convexpi/arena/__init__.py` and add tests to `tests/arena/test_agents.py`.

### Adjusting the grader's planted alphas globally

Edit `src/convexpi/lab/synth.py` — the `PlantedAlpha` dataclass and the default alpha list in `SyntheticMarket.__init__`. Set `MARKET_SEED` on the grader worker Railway service to change the random seed across all submissions.

---

## Semester Debrief Recommendations

After the final Arena season ends:

1. **Show the leaderboard trajectory** — pull `arena_rankings` from Supabase and plot each student's PnL over the season
2. **Reveal the planted alphas** — show which features had the highest correlation with returns, and compare to what students actually discovered
3. **Run the Anomaly Graveyard analysis live** — `python deploy/compute_anomaly_stats.py` in class to show how real-world factor Sharpes decay post-publication
4. **Compare Arena winners to Lab winners** — often different students excel at different tasks. Discuss why market-making skill and alpha-discovery skill may be independent

---

## Contact and Support

- **GitHub Issues:** [github.com/convexpi/lab/issues](https://github.com/convexpi/lab/issues)
- **Platform docs:** the `docs/` directory — quickstart, the nine missions, lectures, and this instructor guide
- **Test suite:** `pytest tests/ -v` (in the `lab` repo) and `cd platform/web && npx vitest run` (in the `platform` repo)
