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
OFF = os.path.join(ROOT, "official")
# (local folder, official folder searched recursively)
PAIRS = [
    (os.path.join(ROOT, "labs", "intro-stage"), [os.path.join(OFF, "stage2", "Labs"), os.path.join(OFF, "stage2", "Exercises"),
                                                  os.path.join(OFF, "courses", "Labs", "Exams")]),
    (os.path.join(ROOT, "labs", "advanced-stage"), [os.path.join(OFF, "stage3", "Labs"), os.path.join(OFF, "courses", "Labs", "Exams")]),
]
COURSES = os.path.join(ROOT, "official", "courses", "Labs")
# files this repo renamed -> path inside official/courses/Labs
FROM_COURSES = {
    "Day2_3_Extra_Exercise_Smoking_Classifier.ipynb": "Computer_Vision/Exercise_finetuning.ipynb",
    "Q1_2025.ipynb": "Exams/2025/Advanced/Q1.ipynb",
    "Q2_2025.ipynb": "Exams/2025/Advanced/Q2.ipynb",
    "Q4_2025_Carbon_Emissions_Regression.ipynb": "Exams/2025/Advanced/Q3_Linear_Exam.ipynb",
    "Q4_2025_Carbon_Emissions_Regression_Solution.ipynb": "Exams/2025/Advanced/Q3_Linear_Exam_Solution.ipynb",
}


def code_cells(path):
    with open(path, encoding="utf-8") as fh:
        nb = json.load(fh)
    return ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]


def index(dirs):
    found = {}
    for d in dirs:
        for dirpath, _dirs, files in os.walk(d):
            for f in files:
                if f.endswith(".ipynb"):
                    found.setdefault(f, os.path.join(dirpath, f))
    return found


def main():
    if not os.path.isdir(os.path.join(OFF, "stage3")):
        sys.exit("Run ./scripts/fetch_official.sh first.")
    sync = "--sync" in sys.argv
    differ = new_total = 0
    for local_dir, off_dirs in PAIRS:
        print(f"== {os.path.relpath(local_dir, ROOT)}")
        official = index(off_dirs)
        local = index([local_dir])
        for name, path in sorted(local.items()):
            off = (os.path.join(COURSES, FROM_COURSES[name]) if name in FROM_COURSES else official.get(name))
            if not off or not os.path.exists(off):
                print(f"?  {name}: no official file with this name (renamed by this repo, or dropped upstream)")
            elif code_cells(path) == code_cells(off):
                print(f"ok {name}")
            else:
                differ += 1
                print(f"!! {name}: official version differs" + (" -> synced" if sync else ""))
                if sync:
                    shutil.copyfile(off, path)
        stage_dir = off_dirs[0]
        new = sorted(f for f in index([stage_dir]) if f not in local)
        for f in new:
            print(f"+  {f}: new in {os.path.relpath(stage_dir, ROOT)}, not in this repo yet")
        new_total += len(new)
    summer = os.path.join(ROOT, "labs", "summer")
    if os.path.isdir(summer) and os.path.isdir(COURSES):
        print("== labs/summer (compared by path with official/courses/Labs)")
        for dirpath, _dirs, files in os.walk(summer):
            for f in sorted(files):
                if not f.endswith(".ipynb"):
                    continue
                path = os.path.join(dirpath, f)
                off = os.path.join(COURSES, os.path.relpath(path, summer))
                if not os.path.exists(off):
                    print(f"?  {os.path.relpath(path, summer)}: not in official/courses/Labs any more")
                elif code_cells(path) == code_cells(off):
                    print(f"ok {os.path.relpath(path, summer)}")
                else:
                    differ += 1
                    print(f"!! {os.path.relpath(path, summer)}: official version differs" + (" -> synced" if sync else ""))
                    if sync:
                        shutil.copyfile(off, path)
    print(f"\n{differ} lab(s) differ, {new_total} new official lab(s).")


if __name__ == "__main__":
    main()
