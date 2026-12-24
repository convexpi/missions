# Run the first lesson

**Mission 1 · Instructor guide**

Students learn to separate a result on one sample from evidence that a selection procedure will work on fresh data. Allow about 30 minutes for the paper lesson. Rehearse technical setup separately.

## Before class

Print the assignment single-sided. Give out page one and a blank answer sheet. Keep the sample report for the reveal. For a notebook lesson, provide the student ZIP and preinstall its Python dependencies. Reserve a private hand-in channel for explanations.

For graded use, select **Assign Mission 1** when creating a fresh private room. Verify access, grading and export with a test student in a separate rehearsal room. Check UTC dates, send invitations privately and open the class. Preview the student form. Keep student records and observation logs private.

## Suggested schedule

| Minutes | Instructor prompt |
| --- | --- |
| 0–5 | Read both selection rules. Ask how the single feature was chosen. What did each search get to see? |
| 5–10 | Collect a prediction and cost estimate before students open Part 6 or page two. Have everyone freeze one rule. |
| 10–20 | Reveal the report. Compare both changes in Sharpe, drawdown and turnover. For a private class, submit one frozen strategy and retain the saved link. |
| 20–30 | Ask for one reason the result might change and a specific test. Collect explanations even if grading is delayed. |

## If delivery fails

Use the paper exercise if the notebook fails. If a grade is pending, keep the saved link and continue on paper. Check each learner’s status under **Assignment progress** before suggesting any retry. Pause graded use if a completed job lacks a valid report. Reconcile missing or duplicate results with the operator. Keep fallback work labeled as practice.

## After class

Read the saved explanations in the room. The private roster CSV omits prose and code. Scored attempts survive report deletion. Record setup and assistance minutes separately. For the next investigation, give out the industry timing task and its blank sheet. Ask when the April signal could first affect holdings.

---

# Assess the argument

**Mission 1 · Marking guide**

Award each item independently when the learner supplies the named evidence. Accept a reproducible written procedure on the paper route. A negative Sharpe or an incorrect prediction can earn full marks.

| Criterion | Points | Evidence to credit |
| --- | ---: | --- |
| Reproduction | 30 | 10 for the frozen rule and position sizes, 10 for data and trading settings, 10 for traceable training and holdout results. |
| Validation | 25 | 5 for a prior prediction, 10 for identifying selection in both searches, 10 for separating training, practice holdout and any classroom attempt. |
| Interpretation | 25 | 10 for both Sharpe changes, 5 for comparing risk or turnover, 5 for the cost calculation, 5 for a source of uncertainty. |
| Next experiment | 20 | 5 each for one change, fixed controls, a fresh evaluation sample and a criterion for judging the outcome. |

## Worked discussion · release after hand-in

In the bundled run the grid winner falls from 1.491 to 1.233, a change of −0.258. The single feature falls from 0.998 to −0.472, a change of −1.470. The grid still wins this period. Choosing among 600 noisy estimates can inflate the training maximum even when that winner later performs well. The simpler rule was selected from 11 features too.

The grid trades more and has the smaller drawdown. A total absolute change of 0.50 costs 0.50 × 10 basis points, or 5 basis points of portfolio value. Costs are already deducted in both results. A single path cannot establish how often either method wins.

## A test worth credit

Freeze the two selection procedures. On each of 20 fresh synthetic seeds, repeat selection using only the training slice. Hold the split, costs and trading frequency fixed. Before running, choose the median paired difference in holdout Sharpe as the measure. A positive median would favor the grid on these simulations. Report the full spread too.
