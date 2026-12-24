# The Overfitting Game

**Mission 1 · Student assignment**

Will the winner of a search across 600 portfolios beat a simpler rule on unseen data?

## 1. Choose a route

- **Python notebook.** Run Parts 0–5 of the [Mission 1 notebook](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_01_overfitting/notebook.ipynb) or use the copy in the [student packet](https://www.convexpi.ai/course/mission-1/student.zip). Keep both `SEND` switches false. Stop before Part 6.
- **Paper or offline.** Use the [printable assignment](https://www.convexpi.ai/course/mission-1/assignment.pdf). Read the two rules below and keep page two covered. Use the answer sheet or plain paper.

## 2. Make a prediction

Both rules rank the same 200 synthetic stocks every five sessions. Each invests half the portfolio long in the highest ranks and half short in the lowest. Split each side equally. Both pay 10 basis points per unit traded. Measure trading by summing absolute weight changes, including the initial trades.

| Rule | Selected using training data only |
| --- | --- |
| Grid winner | Maximize training Sharpe over 200 feature combinations for each of 10, 20 and 40 stocks per side. The winner in this sample holds 20 per side. |
| Single feature | Screen 11 features for the highest average rank correlation with next-day returns. Hold 20 stocks per side. This rule also uses selection. |

**Before the reveal**, write down which rule you expect to win and why. Record the search size for each rule, your chosen rule and which portfolio you expect to trade more. Predict the cost of changing total absolute weights by 0.50 at 10 basis points per unit.

## 3. Freeze your choice

Keep a copy of your chosen rule. For paper practice, describe how you would reproduce it from the training rankings. In a private assignment, use your instructor’s room and paste one frozen strategy from Part 5 into its editor. Each scored submission adds an attempt. If grading stalls, save the link and use the paper report while you wait.

## 4. Hand in your evidence

Now open Part 6 or page two. Submit your prediction, two score changes, cost calculation, interpretation and next test through the class channel. For a graded room, also explain your own saved result beside the report. Label practice and classroom evidence separately. Keep keys and invite codes private.

**Scoring** · Reproduction 30 points · Validation 25 · Interpretation 25 · Next test 20. Either prediction can earn full credit.
