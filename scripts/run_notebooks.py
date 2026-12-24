#!/usr/bin/env python3
"""Execute missions and starters using their declared Jupyter kernels.

Python uses the published SDK with a recording transport and a local Arena replay.
R and Julia starters skip the explicitly tagged live submission cell. Market data
downloads still require network access. Use --capture-dir to save Lab payloads.
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

ROOT = Path(__file__).resolve().parent.parent
GLOBS = ["missions/**/notebook.ipynb", "starters/*.ipynb"]
TIMEOUT = 900  # seconds per notebook

SETUP = Path(__file__).with_name("notebook_setup.py").read_text()


def kernel_for(nb):
    spec = nb.metadata.kernelspec
    language = spec.language.lower()
    expected = {"python": "python3", "r": "ir", "julia": "julia-1.10"}
    if language not in expected or spec.name != expected[language]:
        raise ValueError(f"Unsupported notebook kernel {spec}")
    return spec.name


def run_one(path: Path, capture_dir: Path | None = None) -> None:
    nb = nbformat.read(path, as_version=4)
    kernel = kernel_for(nb)
    nb.cells = [c for c in nb.cells if "live-submit" not in c.metadata.get("tags", [])]
    if kernel == "python3":
        nb.cells.insert(0, nbformat.v4.new_code_cell(SETUP))
        targets = [c for c in nb.cells if "lab-submit" in c.metadata.get("tags", [])]
        if path.parent.name == "mission_01_overfitting":
            # Exercise the unedited practice cells first. Even an explicit send
            # must fail locally if the student has not selected a destination.
            assert len(targets) == 2
            practice = f"""
_destination = os.environ.pop("CONVEXPI_COMPETITION")
for _cell in {[c.source for c in targets]!r}:
    exec(_cell)
    assert not editor and not _captured
    try:
        exec(_cell.replace("SEND = False", "SEND = True"))
    except ValueError as exc:
        assert "CONVEXPI_COMPETITION" in str(exc)
    else:
        raise AssertionError("A destination is required")
    assert not _captured
os.environ["CONVEXPI_COMPETITION"] = _destination
"""
            nb.cells.insert(nb.cells.index(targets[0]), nbformat.v4.new_code_cell(practice))
        for cell in targets:
            cell.source = cell.source.replace("SEND = False", "SEND = True")
        if targets:
            check = f"assert len(_captured) == {len(targets)}, 'missing Lab submission'\n"
            if path.parent.name == "mission_01_overfitting":
                check += 'assert editor == "https://www.convexpi.ai/classroom/ci-classroom/submit"\n'
            if capture_dir:
                target = capture_dir.resolve() / (path.parent.name + ".json")
                check += (f"import json\nfrom pathlib import Path\nPath({str(target)!r}).write_text("
                          "json.dumps(_captured))")
            nb.cells.append(nbformat.v4.new_code_cell(check))
        if path.parent.name.startswith("mission_02_"):
            nb.cells.append(nbformat.v4.new_code_cell("assert len(df) == len(df2) == 200"))
    NotebookClient(nb, timeout=TIMEOUT, kernel_name=kernel, allow_errors=False).execute()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kernel", choices=["python3", "ir", "julia-1.10"])
    parser.add_argument("--capture-dir", type=Path)
    args = parser.parse_args()
    if args.capture_dir:
        args.capture_dir.mkdir(exist_ok=True, parents=True)
    notebooks = sorted({p for g in GLOBS for p in ROOT.glob(g)})
    if args.kernel:
        notebooks = [p for p in notebooks if kernel_for(nbformat.read(p, as_version=4)) == args.kernel]
    if not notebooks:
        print("No notebooks found.", file=sys.stderr)
        return 1

    failures = []
    for nb in notebooks:
        rel = nb.relative_to(ROOT)
        t0 = time.time()
        try:
            run_one(nb, args.capture_dir)
            print(f"✓ {rel}  ({time.time() - t0:.0f}s)", flush=True)
        except CellExecutionError as e:
            last = (str(e).strip().splitlines() or ["execution error"])[-1]
            failures.append((rel, last[:300]))
            print(f"✗ {rel}  ({time.time() - t0:.0f}s) — {last[:120]}", flush=True)
        except Exception as e:  # noqa: BLE001 — kernel/timeout/etc.
            failures.append((rel, f"{type(e).__name__}: {e}"))
            print(f"✗ {rel}  (runner error: {type(e).__name__})", flush=True)

    print(f"\n{len(notebooks) - len(failures)}/{len(notebooks)} notebooks executed cleanly.")
    if failures:
        print("\nFailures:")
        for rel, err in failures:
            print(f"  ✗ {rel}\n      {err}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
