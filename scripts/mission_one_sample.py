"""Reproduce the bundled practice report from the trusted Mission 1 notebook.

Run in the practice environment. The optional argument selects a local copy of
the notebook. No Colab installation, account or classroom destination is used.
"""
import contextlib
from importlib.metadata import version
import io
import json
import os
from pathlib import Path
import sys
from unittest.mock import patch


def sample(path):
    os.environ["MPLBACKEND"] = "Agg"
    os.environ.pop("CONVEXPI_API_KEY", None)
    os.environ.pop("CONVEXPI_COMPETITION", None)
    from convexpi import lab
    import matplotlib.pyplot as plt

    cells = json.loads(path.read_text())["cells"]
    env = {}
    # Skip the Colab install cell and stop before the open-ended challenges.
    with patch.object(plt, "show"), patch.object(lab, "submit", side_effect=RuntimeError("Practice only")) as send, \
            contextlib.redirect_stdout(io.StringIO()):
        for cell in cells:
            source = "".join(cell["source"])
            if "## Part 7:" in source:
                break
            if cell["cell_type"] == "code" and not source.startswith("# Install convexpi-lab"):
                exec(compile(source, str(path), "exec"), env)
        send.assert_not_called()
    plt.close("all")
    assert any("SyntheticMarket(n_assets=200, n_days=1000, seed=42)" in "".join(c["source"]) for c in cells)
    assert len(env["results_grid"]) == 600 and env["SEND"] is False
    assert len(env["rows"]) == 2
    rows = []
    for row, key in zip(env["rows"], ("submission_code", "principled_code"), strict=True):
        code = env[key]
        train = env["practice"](env["build_strategy"](code))
        test = env["practice"](env["build_strategy"](code), "test")
        assert test.sharpe == row["oos_sharpe"] and train.sharpe == row["is_sharpe"]
        assert test.tc_bps == 10 and test.rebalance_every == 5
        assert len(test.daily_returns) == 299
        rows.append({**row, "is_days": len(train.daily_returns),
                     "annual_turnover": float(test.turnover_annual),
                     "top_k": int(env["build_strategy"](code).top_k)})
    return {"practice_only": True, "seed": 42, "stocks": env["market"].n_assets,
            "price_days": env["market"].n_days, "trials": len(env["results_grid"]),
            "features_screened": len(env["summary"]), "feature": env["best_feature"],
            "cost_bps": 10, "rebalance_days": 5, "results": rows,
            "packages": {p: version(p) for p in ("convexpi-lab", "numpy", "pandas", "scipy", "matplotlib")}}


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Enable assertions to verify the report")
    notebook = Path(sys.argv[1]) if len(sys.argv) > 1 else (
        Path(__file__).resolve().parents[1] / "missions/mission_01_overfitting/notebook.ipynb")
    print(json.dumps(sample(notebook), indent=2, allow_nan=False))
