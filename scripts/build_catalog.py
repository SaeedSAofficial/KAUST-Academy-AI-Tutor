#!/usr/bin/env python3
"""Regenerate curriculum/full-catalog.md from a local copy of the official repo.

Usage:
    ./scripts/fetch_official.sh            # puts the official repo in ./official
    python3 scripts/build_catalog.py       # rewrites curriculum/full-catalog.md
"""
import os
import re
import subprocess
import sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OFFICIAL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "official", "courses")
REPO = "KAUST-Academy/Artificial-Intelligence-Courses"
BLOB = f"https://github.com/{REPO}/blob/main/"
COLAB = f"https://colab.research.google.com/github/{REPO}/blob/main/"
COURSES = [
    ("Introduction_To_AI", "Introduction to AI"),
    ("Computer_Vision", "Computer Vision"),
    ("Natural_Language_Processing", "Natural Language Processing"),
    ("Reinforcement_Learning", "Reinforcement Learning"),
    ("Generative_AI", "Generative AI"),
]


def ls(*parts):
    path = os.path.join(OFFICIAL, *parts)
    return sorted(os.listdir(path)) if os.path.isdir(path) else []


def link(rel):
    return BLOB + quote(rel)


def deck_title(tex_rel, fallback):
    path = os.path.join(OFFICIAL, tex_rel)
    if os.path.exists(path):
        text = open(path, encoding="utf-8", errors="ignore").read()
        m = re.search(r"\\title(?:\[[^\]]*\])?\{([^}]*)\}", text)
        if m and m.group(1).strip():
            return re.sub(r"\\\\|\\&", lambda x: "&" if "&" in x.group(0) else " ", m.group(1)).strip()
    return fallback


def main():
    if not os.path.isdir(OFFICIAL):
        sys.exit(f"Official repo not found at {OFFICIAL}. Run scripts/fetch_official.sh first.")
    try:
        commit = subprocess.check_output(
            ["git", "-C", OFFICIAL, "log", "-1", "--format=%h (%cs)"], text=True
        ).strip()
    except Exception:
        commit = "unknown"
    version = open(os.path.join(OFFICIAL, "VERSION")).read().strip() if os.path.exists(os.path.join(OFFICIAL, "VERSION")) else "?"

    out = [
        "# Full catalog of the official KAUST Academy AI courses",
        "",
        f"Generated from [`{REPO}`](https://github.com/{REPO}) version **{version}**, commit {commit}.",
        "Re-generate with `scripts/fetch_official.sh && python3 scripts/build_catalog.py`.",
        "",
        "Slide links open the built PDF on GitHub. Lab links open the notebook directly in Google Colab,",
        "so you always run the newest official version.",
        "",
    ]
    for folder, name in COURSES:
        decks = [f for f in ls("Lectures", folder) if f.endswith(".pdf")]
        labs = [f for f in ls("Labs", folder) if f.endswith(".ipynb")]
        out += [f"## {name}", ""]
        if decks:
            out += ["| # | Lecture deck | LaTeX source |", "|---|---|---|"]
            for f in decks:
                stem = f[:-4]
                num, _, rest = stem.partition("_")
                tex = f"LaTeX/{folder}/{stem}.tex"
                title = rest.replace("_", " ")
                src = f"[`.tex`]({link(tex)})" if os.path.exists(os.path.join(OFFICIAL, tex)) else "-"
                out.append(f"| {num} | [{title}]({link(f'Lectures/{folder}/{f}')}) | {src} |")
            out.append("")
        if labs:
            out += [f"<details><summary><b>{len(labs)} lab notebooks</b></summary>", "",
                    "| Lab | Open |", "|---|---|"]
            for f in labs:
                rel = f"Labs/{folder}/{f}"
                out.append(f"| [{f[:-6].replace('_', ' ')}]({link(rel)}) | [Colab]({COLAB + quote(rel)}) |")
            out += ["", "</details>", ""]

    # Homeworks and exams: list folders only (solutions exist; see TUTOR.md integrity rules)
    out += ["## Homeworks and exams", "",
            "These folders hold assignment/solution pairs. Try the `_Exercise` / assignment version first.", ""]
    for sub in ls("Labs", "Homeworks"):
        n = sum(1 for _r, _d, fs in os.walk(os.path.join(OFFICIAL, "Labs", "Homeworks", sub)) for f in fs if f.endswith(".ipynb"))
        out.append(f"- [Homeworks/{sub}]({BLOB.replace('/blob/', '/tree/')}Labs/Homeworks/{sub}): {n} notebooks")
    for sub in ls("Labs", "Exams"):
        out.append(f"- [Exams/{sub}]({BLOB.replace('/blob/', '/tree/')}Labs/Exams/{sub})")
    out.append("")

    dest = os.path.join(ROOT, "curriculum", "full-catalog.md")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"Wrote {dest}")


if __name__ == "__main__":
    main()
