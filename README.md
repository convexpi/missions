# convexpi/missions

Course notebooks and documentation for the [ConvexPi](https://convexpi.ai) platform.

For a first class, use the [Mission 1 assignment](docs/missions/mission-01.md), [instructor rubric](assessment/mission-one.md) and [course kit build and verification guide](assessment/course-kit.md). The print route works without an account.

Each mission is a self-contained Colab notebook. Click a badge to open it instantly — no local setup needed.

| Mission | Topic | Open in Colab |
|---|---|---|
| 01 | Overfitting game | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_01_overfitting/notebook.ipynb) |
| 02 | Market maker | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_02_marketmaker/notebook.ipynb) |
| 03 | Alpha discovery | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_03_alpha_discovery/notebook.ipynb) |
| 04 | Strategy library | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_04_strategy_library/notebook.ipynb) |
| 05 | Real-data Lab | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_05_real_data/notebook.ipynb) |
| 06 | Advanced Arena agents | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_06_advanced_agents/notebook.ipynb) |
| 07 | Queue dynamics (L3) · *elective* | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_07_queue_dynamics/notebook.ipynb) |
| 08 | The cost of trading · *elective* | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_08_cost_of_trading/notebook.ipynb) |
| 09 | Pairs trading · *elective* | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/convexpi/missions/blob/main/missions/mission_09_pairs_trading/notebook.ipynb) |

## Prerequisites

Each notebook installs its own dependencies in the first cell:

```python
pip install convexpi-arena convexpi-lab
```

## Practice and submission

Missions 1, 3 and 5 run in practice mode by default. Review the printed destination first. For a classroom assignment, set `CONVEXPI_COMPETITION` to the classroom slug before running the submission cells. Set `CONVEXPI_API_KEY` privately and change `SEND` to `True` only in the cells you want to submit. You can also paste the printed Python into the linked editor. The editor lists your previous reports for that destination.

Mission 1 starts with no default destination. For the [private assignment](docs/instructor_guide.md#mission-1-private-assignment), copy the setup lines from your classroom before running 5A. Check the printed address before enabling either submission. Local practice and the instructor preview record no attempts. Use the saved classroom report to submit your explanation.

## Check the notebook handoff

The [nightly workflow](.github/workflows/test-missions.yml) lists the Python packages and Jupyter kernel setup. With the published SDK installed, run these commands from the Missions checkout. The runner uses a test classroom, intercepts SDK requests and replays Arena ticks. Historical market downloads still need a network connection.

```bash
requests_dir=$(mktemp -d)
python scripts/run_notebooks.py --kernel python3 --capture-dir "$requests_dir"
python scripts/run_notebooks.py --kernel ir
python scripts/run_notebooks.py --kernel julia-1.10
```

For the second check, use Node 24, Docker and a Python environment with the Lab checkout's dependencies. The script expects sibling Lab and Platform checkouts by default. It reads the captured source, loads the site's TypeScript validator and grades the four examples locally in the Lab sandbox.

```bash
docker build -t convexpi-sandbox:local -f ../lab/deploy/Dockerfile.sandbox ../lab
GRADER_DOCKER_IMAGE=convexpi-sandbox:local python scripts/check_submissions.py "$requests_dir"
```

## Docs

Full documentation at [convexpi.ai/docs](https://convexpi.ai/docs), auto-deployed from `docs/` via GitHub Pages.

## License

MIT © Shane Conway
