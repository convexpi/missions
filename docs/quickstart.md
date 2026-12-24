# Quickstart

## Run a practice grade

Use a fresh Python 3.12 environment. This exercise needs no account or API key.
The two published packages below work together for local practice.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install convexpi-lab==0.3.0 convexpi-arena==0.2.0
```

Run this in Python. The first line of output should be 25 Arena ticks.
The second shows how many daily returns were scored and the practice Sharpe.

```python
from convexpi.arena import Market, NoiseTrader
from convexpi.lab import Grader, LongShortRank, SyntheticMarket

exchange = Market([NoiseTrader("student")], n_ticks=25).run()
print(len(exchange.snapshots))
report = Grader(SyntheticMarket(seed=42)).evaluate(LongShortRank("mom_1m"))
print(len(report.oos_result.daily_returns), round(report.oos_sharpe, 3))
```

Lab 0.3.0 scores 125 holdout returns here. The Lab 0.4.0 candidate scores
377 with its default lab-v2 window. Keep the version and window in your notes.
Seed 42 generates public practice data. Your classroom uses a separate market.
Compare strategies within the same room and scoring window.

## Take the next step

- [Try the momentum strategy in Python, R or Julia](https://www.convexpi.ai/sdks).
- [Join your class](https://www.convexpi.ai/classroom/join) using the instructor's invitation.
  Confirm the room and assignment before submitting. Each submission creates an attempt.
- If you have no room, continue locally. Try a different signal and write down
  your prediction before looking at the score. Then explore
  [when a research signal becomes observable](https://www.convexpi.ai/research/timing).

## Run the candidate demos from source

Start in a separate environment in the parent directory of matching
`lab`, `arena` and `convexpi` checkouts. The demo scripts live in their
respective repositories. The Arena demo writes two CSV files in the working
directory, so use an empty directory for its output.

```bash
python -m pip install ./lab ./arena './convexpi[server]'
python lab/examples/lab_demo.py
mkdir arena-output
(cd arena-output && python ../arena/examples/arena_demo.py)
```

For a live session on a trusted development machine, run `convexpi-server`.
It listens on all interfaces by default. Check `http://127.0.0.1:8765/health`
on the same port as the WebSocket. In a second terminal activate the same
environment and run `convexpi-viz`. See the
[Arena connection example](https://github.com/convexpi/arena#run-the-arena-server)
for the agent code.

## For maintainers

The [Platform release guide](https://github.com/convexpi/platform/blob/main/scripts/RELEASE.md)
covers the database migration order, isolated grader, installation checks and
recovery rehearsal. No hosted service credentials are needed for local practice.
