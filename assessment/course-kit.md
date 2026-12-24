# Mission 1 course kit v1

[Student assignment](../docs/missions/mission-01.md) · [Instructor rubric](mission-one.md) · [Practice results](mission-one-practice.json) · [Timing key](industry-timing.md)

Use sibling checkouts of Missions and Platform with the project planning folder beside them. The source notebook and scripts must be trusted. Run commands from Missions. The kit uses the public Python package and its own 1,000-price practice experiment. There is no submission step in the reproduction script.

## Build

Use the Python environment for the MkDocs site with Markdown installed. Install Platform web dependencies including Playwright Chromium. The builder creates two printable handouts and a student archive under Platform's `web/public/course/mission-1` and writes the instructor archive into the project planning folder. It reads the local expansion decision and observation materials. The live site does not serve the planning folder.

```bash
python scripts/build_course_kit.py
python scripts/check_course_kit.py
mkdocs build --strict
```

Check that each PDF has exactly two pages, that page one of the assignment contains no holdout results and that the marking guide matches the numbers on page two. Use the Platform web Playwright test `e2e/teach.spec.ts` against the candidate build to confirm that downloads and navigation work on desktop and mobile.

## Reproduce before changing a sample

Extract the student ZIP. In a fresh Python 3.12 environment install the versions in its `practice/requirements.txt`. Run the following from Missions using that environment.

```bash
python -IB scripts/check_course_kit.py --replay
python -IB scripts/mission_one_sample.py > practice-candidate.json
```

Replay checks both exercises from the actual student archive, including the dates, number of sessions and different-return count for industry timing. The second command regenerates Mission 1 from the current checkout. Review any difference against `assessment/mission-one-practice.json`. If the experiment changes, update the assignment, worked example, expected settings, package pins and kit version together. Rebuild and repeat the checks before distributing a new packet.
