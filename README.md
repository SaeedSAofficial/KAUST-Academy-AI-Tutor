# KAUST Academy AI Tutor 🎓🤖

An AI tutor and study kit for the **KAUST Academy Artificial Intelligence Specialization**. It is built on
the newest official KAUST Academy materials (checked 1 Dec 2026) and is ready to use with Claude, ChatGPT,
Gemini, Copilot or Cursor.

> **Fork it, don't join it.** This repo is read-only for everyone except the maintainer. Click **Fork** to
> get your own copy, then take notes, solve the exercises and push to *your* fork. Pull requests and
> collaborator requests are not accepted (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## What's inside

| Folder | Contents |
|---|---|
| [`TUTOR.md`](TUTOR.md) | The tutor's instructions: Socratic teaching, shape-tracing, hint ladders for exercises, Arabic/English |
| [`curriculum/advanced-stage/`](curriculum/advanced-stage/) | **Stage 3 (Advanced AI, Computer Vision)**: day-by-day study guides, slide links and the full schedule |
| [`labs/advanced-stage/`](labs/advanced-stage/) | All 2026 Stage 3 labs, exercises and solutions, plus the 2025 exam with solutions |
| [`quizzes/advanced-stage/`](quizzes/advanced-stage/) | 37 self-check questions with hidden answers |
| [`summaries/advanced-stage/`](summaries/advanced-stage/) | Official one-page summaries for each day |
| [`cheatsheets/`](cheatsheets/) | Conv/IoU/mAP formulas, loss ↔ label table, PyTorch head-swap snippets |
| [`curriculum/whats-new.md`](curriculum/whats-new.md) | What changed between the 2025 and 2026 materials (slides and labs) |
| [`curriculum/full-catalog.md`](curriculum/full-catalog.md) | Every official deck and lab across all 5 courses (CV, NLP, RL, Intro, GenAI), with Colab links |
| [`curriculum/program-overview.md`](curriculum/program-overview.md) | The 4-stage program and where each course fits |
| [`scripts/`](scripts/) | Fetch the newest official sources, check for lab updates, rebuild the catalog |

## Use it as a tutor (3 ways)

**1. In any chatbot (no install).** Copy [`TUTOR.md`](TUTOR.md) into a new chat (or a Claude Project / custom GPT
instructions) and attach the guide for the day you're studying. Then try:

```
quiz me on day 3 segmentation
walk me through Day3_2_1_Object_Detection_FasterRCNN
explain transposed convolution with a shape example
give me a mock exam for Stage 3
```

**2. In an AI coding tool (recommended).** Fork → clone → open the folder in Claude Code, Codex, Cursor or VS Code + Copilot.
`CLAUDE.md`, `AGENTS.md` and `.github/copilot-instructions.md` load the tutor automatically. Fetch the newest
official sources so the tutor can read the actual slide LaTeX and every lab:

```bash
git clone https://github.com/<you>/KAUST-Academy-AI-Tutor.git
cd KAUST-Academy-AI-Tutor
./scripts/fetch_official.sh        # ~1.9 GB: official LaTeX sources + all labs (add --with-pdfs for slide PDFs)
```

**3. Just study.** Open [`curriculum/advanced-stage/README.md`](curriculum/advanced-stage/README.md) and press the Colab buttons.

## Stage 3 (Advanced AI) at a glance

| Day | Topic | Guide | Quiz |
|---|---|---|---|
| 1 | Intro to CV: tensors, CNNs, AlexNet, autoencoders | [guide](curriculum/advanced-stage/day1-cv-foundations.md) | [quiz](quizzes/advanced-stage/day1.md) |
| 2 | Datasets, augmentation, transfer learning, image search | [guide](curriculum/advanced-stage/day2-data-transfer-learning.md) | [quiz](quizzes/advanced-stage/day2.md) |
| 3 | Segmentation (U-Net, SMP) and detection (Faster R-CNN, YOLOv8) | [guide](curriculum/advanced-stage/day3-segmentation-detection.md) | [quiz](quizzes/advanced-stage/day3.md) |
| 4 | Exam: practise with the [2025 exam](labs/advanced-stage/past-exams-2025/) | [checklist](curriculum/advanced-stage/README.md#day-4-final-assessment-exam) | — |

## Keeping it current

KAUST Academy updates its materials every cohort. To check whether anything changed:

```bash
./scripts/fetch_official.sh
python3 scripts/check_updates.py          # lists changed or new official labs
python3 scripts/check_updates.py --sync   # pulls the newer versions into labs/
python3 scripts/build_catalog.py          # refreshes curriculum/full-catalog.md
```

`fetch_official.sh` automatically picks the newest `KAUST_Academy_<YEAR>_Advanced_AI` repo, so it will find the 2027 run once it's published.

## Sources and credits

All course content (slides, labs, exercises, exam solutions, summaries) belongs to **KAUST Academy**
and its instructors and TAs. It is redistributed here under **GPL-3.0**, the license of the official repos:

- [KAUST-Academy/KAUST_Academy_2026_Advanced_AI](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI): Stage 3, Feb 2026 (labs, summaries, schedule)
- [KAUST-Academy/Artificial-Intelligence-Courses](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses): master curriculum v0.2.15 (decks, catalog, extra exercise)
- Lab contributors credited in the notebooks include **Mohamed Eltayeb** ([GitHub](https://github.com/mohammad2012191)) and **Ali Habibullah**. The day summaries were written by **Hassan Mohammed Nasr**.

The study guides, quizzes, cheat sheet, tutor prompt and scripts were written for this repo and are released under GPL-3.0 too.
This is an unofficial student resource and is not affiliated with or endorsed by KAUST or KAUST Academy. When it
disagrees with your instructors or the official course site, they are right.
