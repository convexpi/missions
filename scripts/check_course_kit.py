"""Verify the assembled course packets. Optional --replay runs the student exercises.

Use a trusted local build. For replay, use the versions in practice/requirements.txt.
"""
import argparse
import io
import json
from pathlib import Path
import posixpath
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

MISSIONS = Path(__file__).resolve().parents[1]
PUBLIC = MISSIONS.parent / "platform/web/public"
KIT = PUBLIC / "course/mission-1"
PLAN = MISSIONS.parent / "planning"


def check_links(archive):
    for name in archive.namelist():
        if name.endswith(".md"):
            for link in re.findall(r"\]\(([^)]+)\)", archive.read(name).decode()):
                if "://" not in link:
                    path = posixpath.normpath(posixpath.join(posixpath.dirname(name), link.split("#")[0]))
                    assert path in archive.namelist(), (name, link)


def check_student(student, replay):
    assert student.testzip() is None
    expected = {
        "practice/notebook.ipynb": MISSIONS / "missions/mission_01_overfitting/notebook.ipynb",
        "practice/reproduce.py": MISSIONS / "scripts/mission_one_sample.py",
        "practice/results.json": MISSIONS / "assessment/mission-one-practice.json",
        "assignment.md": MISSIONS / "docs/missions/mission-01.md",
        "assignment.pdf": KIT / "assignment.pdf",
        "timing/timing.py": PUBLIC / "research/timing.py",
        "timing/ff_12industry_daily.csv": PUBLIC / "data/ff_12industry_daily.csv",
        "timing/assignment.md": MISSIONS / "docs/missions/timing.md",
        "timing/answer-sheet.txt": MISSIONS / "assessment/timing-answer-sheet.txt",
        "answer-sheet.txt": MISSIONS / "assessment/mission-one-answer-sheet.txt",
        "START-HERE.txt": MISSIONS / "assessment/student-start.txt",
        "LICENSE": MISSIONS / "LICENSE",
    }
    files = set(expected) | {"practice/report.md", "practice/requirements.txt"}
    assert set(student.namelist()) == files and len(student.namelist()) == len(files)
    for name, source in expected.items():
        assert student.read(name) == source.read_bytes(), name
    check_links(student)
    cells = json.loads(student.read("practice/notebook.ipynb"))["cells"]
    assert not any(c.get("outputs") for c in cells)
    code = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
    assert re.findall(r"^SEND = (.*)$", code, re.M) == ["False", "False"]
    result = json.loads(student.read("practice/results.json"))
    assert result["practice_only"] and len(result["results"]) == 2
    for row in result["results"]:
        for key in ("is_sharpe", "oos_sharpe"):
            assert f"{row[key]:.3f}" in student.read("practice/report.md").decode()
    if not replay:
        return
    with tempfile.TemporaryDirectory() as folder:
        student.extractall(folder)
        def run(*args):
            return subprocess.check_output([sys.executable, "-IB", *args], cwd=folder, text=True, timeout=300)
        actual = json.loads(run("practice/reproduce.py", "practice/notebook.ipynb"))
        assert actual["packages"] == result["packages"], "Install the versions from the packet"
        for left, right in zip(actual.pop("results"), result.pop("results"), strict=True):
            for key, value in right.items():
                if isinstance(value, float):
                    assert abs(left[key] - value) < 1e-10, key
                else:
                    assert left[key] == value, key
        assert actual == result
        timing = run("-W", "error", "timing/timing.py")
        for field in ("6873 days", "0.308565", "0.371813", "Different returns 5562",
                      "Different holdings 5582", "2000-04-30 short NoDur Durbl Chems"):
            assert field in timing, field


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        sys.exit("Enable assertions")
    with ZipFile(PLAN / "ConvexPi-course-kit-v1.zip") as teacher:
        assert teacher.testzip() is None
        check_links(teacher)
        for name in ("student.zip", "assignment.pdf", "instructor.pdf"):
            assert teacher.read(name) == (KIT / name).read_bytes()
        assert teacher.read("Expansion-decision.md") == (PLAN / "Expansion-decision.md").read_bytes()
        with ZipFile(io.BytesIO(teacher.read("student.zip"))) as student:
            check_student(student, args.replay)
    print("Course kit passed" + (" including both exercise runs" if args.replay else ""))
