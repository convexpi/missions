"""Build the U3 PDFs and packets from trusted sibling checkouts.

Needs Python Markdown and the Platform web checkout's Playwright Chromium.
Run mission_one_sample.py first if updating the pinned example.
"""
from pathlib import Path
import json
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile

import markdown

MISSIONS = Path(__file__).resolve().parents[1]
ASSESS = MISSIONS / "assessment"
DOCS = MISSIONS / "docs/missions"
WEB = MISSIONS.parent / "platform/web"
PUBLIC = WEB / "public"
PLAN = MISSIONS.parent / "planning"
NOTEBOOK = MISSIONS / "missions/mission_01_overfitting/notebook.ipynb"
SAMPLE = ASSESS / "mission-one-practice.json"


def reveal(data):
    grid, single = data["results"]
    if (data["trials"], data["feature"], data["features_screened"], data["stocks"],
        data["price_days"], data["cost_bps"], data["rebalance_days"]) != (600, "mom_1m", 11, 200, 1000, 10, 5):
        raise ValueError("The sample changed. Review the assignment and marking guide.")
    if any((r["is_days"], r["oos_days"], r["top_k"]) != (447, 299, 20) for r in (grid, single)):
        raise ValueError("Check the practice windows and positions.")
    return f"""# What happened on unseen data?

**Practice report · Public seed 42 · Python Lab {data['packages']['convexpi-lab']}**

Both rules used 200 synthetic stocks and 1,000 daily prices per stock. The first 700 prices include 252 warmup days. The final 300 prices provide 299 test returns. Positions restart from cash at the split. All Sharpe values include costs.

## Two portfolios, one market

| Measure | Grid winner | Single feature |
| --- | ---: | ---: |
| Selection | Best of 600 trials | {data['feature']} from 11 features |
| Stocks per side | 20 | 20 |
| Training Sharpe · 447 returns | {grid['is_sharpe']:.3f} | {single['is_sharpe']:.3f} |
| Holdout Sharpe · 299 returns | {grid['oos_sharpe']:.3f} | {single['oos_sharpe']:.3f} |
| Holdout maximum drawdown | {grid['oos_max_dd']:.2%} | {single['oos_max_dd']:.2%} |
| Holdout annualized turnover | {grid['annual_turnover']:.2f}× | {single['annual_turnover']:.2f}× |

Sharpe compares average return with return variability. Drawdown measures a peak-to-trough loss. Turnover measures how much the portfolio trades. Here, trading costs 10 basis points per unit of absolute weight change. Both rules rebalance every five sessions.

## Explain what the scores leave open

1. Subtract training Sharpe from holdout Sharpe for each rule. Did the ordering match your prediction? Compare drawdown and turnover.
2. How could the search inflate the training result? Why might the single-feature rule also be vulnerable? Explain one uncertainty this comparison cannot resolve.
3. Design a new test. Name one change, what you would keep fixed, the fresh data you would use and the result that would change your mind.

> **Keep the samples separate.** This is a practice run. Your private room can use a different market and scoring window. Record its version and scored days separately.

## Next investigation

In [industry timing](https://www.convexpi.ai/research/timing), two analysts agree on rankings. Can a single implementation choice change which industries they short? Use the timing folder in the student packet to investigate offline.
"""


RENDER = """
const {chromium} = require('@playwright/test')
const fs = require('node:fs')
async function print() {
  const browser = await chromium.launch()
  try {
    for (const [filename, html] of Object.entries(JSON.parse(fs.readFileSync(0, 'utf8')))) {
      const page = await browser.newPage()
      await page.route('**/*', route => route.abort())
      await page.emulateMedia({media:'print'})
      await page.setContent(html)
      const gaps = await page.locator('section').evaluateAll(sections => sections.map(s =>
        s.querySelector('footer').getBoundingClientRect().top - s.querySelector('main').getBoundingClientRect().bottom))
      console.log(filename, gaps)
      if (gaps.some(g => g < 7)) throw Error('Page content crowds footer')
      await page.pdf({path:filename,preferCSSPageSize:true,printBackground:true,tagged:true})
      await page.close()
    }
  } finally { await browser.close() }
}
print().catch(e => {console.error(e); process.exitCode = 1})
"""


def document(title, pages):
    css = (ASSESS / "kit.css").read_text()
    html = f'<!doctype html><html lang="en"><meta charset="utf-8"><title>ConvexPi · {title}</title><style>{css}</style><body>'
    for i, source in enumerate(pages, 1):
        body = markdown.markdown(source, extensions=["tables"])
        html += f"""<section><header><span>ConvexPi</span>Research lab &nbsp; / &nbsp; {title}</header>
        <main>{body}</main><footer>Mission 1 &nbsp; / &nbsp; v1<span>{i} of {len(pages)}</span></footer></section>"""
    return html + "</body></html>"


def build(folder):
    data = json.loads(SAMPLE.read_text())
    report = reveal(data)
    assignment = (DOCS / "mission-01.md").read_text()
    teacher = (ASSESS / "mission-one.md").read_text()
    for row in data["results"]:
        for value in (row["is_sharpe"], row["oos_sharpe"], row["oos_sharpe"] - row["is_sharpe"]):
            if f"{value:.3f}".replace("-", "−") not in teacher:
                raise ValueError("Worked example no longer matches the notebook.")
    sources = {
        str(folder / "assignment.pdf"): document("Student assignment", [assignment, report]),
        str(folder / "instructor.pdf"): document("Instructor guide", teacher.split("\n---\n")),
    }
    subprocess.run(["node", "-e", RENDER], cwd=WEB, input=json.dumps(sources), text=True, check=True)
    with ZipFile(folder / "student.zip", "w", ZIP_DEFLATED) as z:
        z.write(folder / "assignment.pdf", "assignment.pdf")
        z.write(ASSESS / "student-start.txt", "START-HERE.txt")
        z.write(ASSESS / "mission-one-answer-sheet.txt", "answer-sheet.txt")
        z.writestr("assignment.md", assignment)
        z.writestr("practice/report.md", report)
        z.write(NOTEBOOK, "practice/notebook.ipynb")
        z.write(SAMPLE, "practice/results.json")
        z.write(MISSIONS / "scripts/mission_one_sample.py", "practice/reproduce.py")
        z.writestr("practice/requirements.txt", "".join(f"{k}=={v}\n" for k,v in data["packages"].items()))
        z.write(DOCS / "timing.md", "timing/assignment.md")
        z.write(ASSESS / "timing-answer-sheet.txt", "timing/answer-sheet.txt")
        z.write(PUBLIC / "research/timing.py", "timing/timing.py")
        z.write(PUBLIC / "data/ff_12industry_daily.csv", "timing/ff_12industry_daily.csv")
        z.write(MISSIONS / "LICENSE", "LICENSE")
    with ZipFile(folder / "ConvexPi-course-kit-v1.zip", "w", ZIP_DEFLATED) as z:
        for name in ("assignment.pdf", "instructor.pdf", "student.zip"):
            z.write(folder / name, name)
        z.write(ASSESS / "instructor-start.txt", "START-HERE.txt")
        z.write(ASSESS / "mission-one.md", "instructor.md")
        for name in ("industry-timing.md", "timing-trials.csv"):
            z.write(ASSESS / name, "assessment/" + name)
        z.write(MISSIONS / "scripts/timing_trials.py", "scripts/timing_trials.py")
        z.write(DOCS / "timing.md", "docs/missions/timing.md")
        for name in ("Expansion-decision.md", "Instructor-rehearsal.md", "Pilot-comparison.md",
                     "First-lesson-observations.md", "Release-recovery.json"):
            if name == "Pilot-comparison.md":
                z.writestr(name, (PLAN / name).read_text().replace("../missions/", ""))
            else:
                z.write(PLAN / name, name)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        build(folder)
        destination = PUBLIC / "course/mission-1"
        destination.mkdir(parents=True, exist_ok=True)
        for source in folder.iterdir():
            target = PLAN if source.name.startswith("ConvexPi-") else destination
            (target / source.name).write_bytes(source.read_bytes())
