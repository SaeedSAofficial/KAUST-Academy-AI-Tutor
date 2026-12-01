#!/usr/bin/env python3
"""Check whether the Advanced-stage labs here still match the newest official release.

Run ./scripts/fetch_official.sh first. Each notebook in labs/advanced-stage/ is compared
(code cells only) with the same file in official/stage3/Labs, the newest
KAUST_Academy_<YEAR>_Advanced_AI repo. A few labs that only exist in the master course
repo are compared with official/courses/Labs/Computer_Vision instead.
New official labs that this repo doesn't have yet are listed too.

    python3 scripts/check_updates.py          # report
    python3 scripts/check_updates.py --sync   # copy newer official versions over local ones
"""
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL = os.path.join(ROOT, "labs", "advanced-stage")
STAGE3 = os.path.join(ROOT, "official", "stage3", "Labs")
COURSES = os.path.join(ROOT, "official", "courses", "Labs", "Computer_Vision")
FROM_COURSES = {"Day2_3_Extra_Exercise_Smoking_Classifier.ipynb": "Exercise_finetuning.ipynb"}


def code_cells(path):
    with open(path, encoding="utf-8") as fh:
        nb = json.load(fh)
    return ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]


def main():
    if not os.path.isdir(STAGE3):
        sys.exit("Run ./scripts/fetch_official.sh first.")
    sync = "--sync" in sys.argv
    local = {}
    for dirpath, _dirs, files in os.walk(LOCAL):
        for f in files:
            if f.endswith(".ipynb"):
                local[f] = os.path.join(dirpath, f)

    differ = 0
    for name, path in sorted(local.items()):
        official = (os.path.join(COURSES, FROM_COURSES[name]) if name in FROM_COURSES
                    else os.path.join(STAGE3, name))
        if not os.path.exists(official):
            print(f"?  {name}: not in the newest official release (renamed or dropped)")
        elif code_cells(path) == code_cells(official):
            print(f"ok {name}")
        else:
            differ += 1
            print(f"!! {name}: official version differs" + (" -> synced" if sync else ""))
            if sync:
                shutil.copyfile(official, path)

    new = sorted(f for f in os.listdir(STAGE3) if f.endswith(".ipynb") and f not in local)
    for f in new:
        print(f"+  {f}: new in the official release, not in this repo yet")
    print(f"\n{differ} lab(s) differ, {len(new)} new official lab(s).")


if __name__ == "__main__":
    main()
