"""Summarize the first five observed industry timing attempts. No network or third-party packages."""
import argparse
from collections import Counter
import csv
from pathlib import Path

HEADER = ["slot", "seconds", "help", "reproduced", "limitation", "wrong_turn"]
CATEGORIES = {"none", "prediction", "download", "date", "positions", "rounding", "interpretation", "other"}


def summarize(stream):
    reader = csv.reader(stream)
    if next(reader, None) != HEADER:
        raise ValueError("Use the unmodified six-column timing-trials.csv header")
    rows = list(reader)
    if len(rows) != 5 or sorted(row[0] for row in rows if len(row) == 6) != list("12345"):
        raise ValueError("Expected exactly five unique slots numbered 1 through 5")
    durations, turns = [], Counter()
    successes = assisted = 0
    for slot, *fields in rows:
        if not any(fields):
            continue
        seconds, help_given, reproduced, limitation, turn = fields
        if not seconds.isdecimal() or int(seconds) < 1:
            raise ValueError(f"Slot {slot} needs elapsed seconds")
        if not {help_given, reproduced, limitation} <= {"yes", "no"} or turn not in CATEGORIES:
            raise ValueError(f"Slot {slot} needs three yes/no fields and a valid wrong_turn")
        durations.append(int(seconds))
        turns[turn] += 1
        assisted += help_given == "yes"
        successes += help_given == "no" and reproduced == limitation == "yes"
    decision = "pending" if len(durations) < 5 else ("met" if successes >= 4 else "revise")
    return dict(observed=len(durations), successes=successes, assisted=assisted, decision=decision,
                seconds=sorted(durations), wrong_turns=dict(turns))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheet", type=Path)
    args = parser.parse_args()
    try:
        with args.sheet.open(newline="", encoding="utf-8-sig") as stream:
            report = summarize(stream)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Observed {report['observed']}/5. Assisted {report['assisted']}. "
          f"Unaided successes {report['successes']}. Decision {report['decision']}.")
    if report["observed"]:
        print("Elapsed seconds", report["seconds"])
        print("First wrong turns", report["wrong_turns"])
