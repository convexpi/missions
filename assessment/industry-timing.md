# Instructor sheet · Industry timing v1

Give students only [the assignment](../docs/missions/timing.md). Use this key after collecting their work. The class can complete the exercise in a browser or offline with the two files listed there. It follows Mission 1 and leaves the Arena sequence unchanged.

## Worked answer

The hypothesis fails. A one-row delay on a monthly index can keep a stale portfolio for nearly a month. On Monday, May 1, 2000, rule A still uses March 31, while rule B already uses Sunday, April 30. A shorts NoDur, Durbl and Money. B replaces Money with Chems. Gross returns that Monday are 0.6233% and 1.1033% respectively.

A first applies April’s target on Wednesday, May 31. Both then return 0.4067%. B moves to the May target on June 1. The next-session rule satisfies the execution requirement because it uses the latest strictly earlier calendar signal. Its higher historical Sharpe plays no part in that decision.

| Check | Expected |
| --- | --- |
| File | ff_12industry_daily.csv, April 2026 version |
| Scored dates | 4 January 1999 through 30 April 2026, 6,873 sessions |
| Annualized gross Sharpe | A 0.308565, B 0.371813 |
| B minus A | +0.063 to three decimals |
| Different holdings | 5,582 sessions |
| Different daily returns | 5,562 sessions |

Different holdings can earn the same weighted spread. The comparison also treats tiny floating-point gaps as equal. With costs omitted, neither gross estimate establishes a tradable advantage. One follow-up is to charge both implementations 10 basis points per unit of absolute weight change on rebalance dates and repeat the comparison. Accept other specific limitations and tests.

## Rubric · 10 points

| Points | Evidence |
| ---: | --- |
| 1 | Records a prediction before the run. Either prediction earns credit. |
| 3 | Uses the fixed sample and both timing rules, reports both Sharpe values to at least three decimals and gets the difference and different-return count right. Award one point per component. |
| 3 | Rejects the hypothesis using the May 1 positions, locates A’s first April trade and justifies B from the rule. Award one point each. |
| 2 | Names a specific limitation and proposes a test addressing it. Award one point each. |
| 1 | Supplies reproducible evidence with sample dates, input version and the two execution conventions. |

A numerical pass alone does not earn reasoning credit. Check the dated explanation even when the learner supplies a generated report.

## Five first attempts

1. Copy [the blank CSV](timing-trials.csv) to a private working location. Assign one slot to each of the first five distinct learners. Keep names and free text out of this file. Exclude staff rehearsals.
2. Start the timer when the learner opens the assignment. Ask them to work independently. Stop at hand-in or when they stop trying. Keep incomplete and assisted attempts in the denominator. Record seconds and the first wrong turn.
3. Mark **help** yes for a human hint, worked answer or external coaching. The built-in number check, retry and written instructions are allowed. Mark **reproduced** yes only if the learner independently runs both rules on the fixed input, reports the two values, difference and count, and identifies the correct timing with a dated trade. Mark **limitation** yes for a concrete explanation of what the test leaves out. Use lower-case yes or no. For a learner who stops, mark any missing evidence no.
4. Choose one wrong turn from `none`, `prediction`, `download`, `date`, `positions`, `rounding`, `interpretation` or `other`. A wrong prediction alone is a valid hypothesis. Use `prediction` for skipping or misunderstanding that step.
5. From the Missions checkout run `python scripts/timing_trials.py /path/to/private-copy.csv`. Keep untouched slots blank. The decision stays pending until all five attempts are recorded.

The target is four of five with no help, a successful reproduction and a named limitation in the same attempt. If fewer succeed, revise the most frequent sticking point and repeat with a fresh group. A passing result supports use of this exercise in a larger pilot. It says nothing about the profitability of the strategy.
