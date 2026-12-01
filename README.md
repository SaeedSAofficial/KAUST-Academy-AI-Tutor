# KAUST Academy AI Tutor 🎓🤖

An AI tutor and study kit for the **whole KAUST Academy Artificial Intelligence Specialization**, from Stage 1 prerequisites to the Summer program. It is built on
the newest official KAUST Academy materials (checked 1 Dec 2026) and is ready to use with Claude, ChatGPT,
Gemini, Copilot or Cursor.

> **Fork it, don't join it.** This repo is read-only for everyone except the maintainer. Click **Fork** to
> get your own copy, then take notes, solve the exercises and push to *your* fork. Pull requests and
> collaborator requests are not accepted (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## What's inside

| Folder | Contents |
|---|---|
| [`TUTOR.md`](TUTOR.md) | The tutor's instructions: Socratic teaching, shape-tracing, hint ladders for exercises, Arabic/English |
| [`curriculum/`](curriculum/) | Study guides for **every stage**: [Stage 1](curriculum/stage1-prerequisites/README.md) · [Stage 2](curriculum/intro-stage/README.md) · [Stage 3](curriculum/advanced-stage/README.md) · [Stage 4 Summer](curriculum/summer/README.md) |
| [`labs/`](labs/) | All 2026 Stage 2 and Stage 3 labs, exercises and solutions, plus the 2025 and 2026 exams with solutions. Summer labs open from the official repo via Colab |
| [`slides/`](slides/) | Stage 2 (2026) slide decks and the Python cheat sheet. Other slides are linked to the official repos |
| [`quizzes/`](quizzes/) | 120+ self-check questions with hidden answers (Stage 1 readiness, Stage 2 & 3 daily quizzes, plus a self-check in every Summer week) |
| [`summaries/`](summaries/) | Official one-page summaries for each Stage 2 and Stage 3 day |
| [`cheatsheets/`](cheatsheets/) | Conv/IoU/mAP formulas, loss ↔ label table, PyTorch head-swap snippets |
| [`curriculum/whats-new.md`](curriculum/whats-new.md) | What changed between the 2025 and 2026 materials (slides and labs) |
| [`curriculum/full-catalog.md`](curriculum/full-catalog.md) | Every official deck and lab across all 5 courses (CV, NLP, RL, Intro, GenAI), with Colab links |
| [`curriculum/program-overview.md`](curriculum/program-overview.md) | The 4-stage program and where each course fits |
| [`SOURCES.md`](SOURCES.md) | Every source used, with exact versions |
| [`scripts/`](scripts/) | Fetch the newest official sources, check for lab updates, rebuild the catalog |

## Use it as a tutor (3 ways)

**1. In any chatbot (no install).** Copy [`TUTOR.md`](TUTOR.md) into a new chat (or a Claude Project / custom GPT
instructions) and attach the guide for the day you're studying. Then try:

```
quiz me on day 3 segmentation
walk me through Day3_2_1_Object_Detection_FasterRCNN
explain transposed convolution with a shape example
give me a mock exam for Stage 3
make me a 2-week study plan for Stage 2
quiz me on summer week 4 (DQN, PPO)
```

**2. In an AI coding tool (recommended).** Fork → clone → open the folder in Claude Code, Codex, Cursor or VS Code + Copilot.
`CLAUDE.md`, `AGENTS.md` and `.github/copilot-instructions.md` load the tutor automatically. Fetch the newest
official sources so the tutor can read the actual slide LaTeX and every lab:

```bash
git clone https://github.com/<you>/KAUST-Academy-AI-Tutor.git
cd KAUST-Academy-AI-Tutor
./scripts/fetch_official.sh        # ~1.9 GB: official LaTeX sources + all labs (add --with-pdfs for slide PDFs)
```

**3. Just study.** Open the stage you're in (table below) and press the Colab buttons.

## The whole program at a glance

| Stage | What | Start here |
|---|---|---|
| **1. Prerequisites** | Python 3 + maths for ML (Coursera), then the placement test | [guide](curriculum/stage1-prerequisites/README.md) · [readiness quiz](quizzes/stage1/placement-readiness.md) |
| **2. Introduction to AI** | ML foundations · ML algorithms · deep-learning fundamentals · unsupervised learning · exam | [guide + labs](curriculum/intro-stage/README.md) · [2026 exam](labs/intro-stage/exams-2026/) |
| **3. Advanced AI** | Computer vision with PyTorch: CNNs, transfer learning, segmentation, detection · exam | [guide + labs](curriculum/advanced-stage/README.md) · [2025 & 2026 exams](labs/advanced-stage/) |
| **4. Summer program** | 8 weeks: CV (generative models, ViT, SSL) · RL (DQN → PPO → SAC → RLHF) · NLP (transformers → LLMs → RAG → agents) | [week-by-week guide](curriculum/summer/README.md) |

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

Full provenance (exact repo versions, which folder came from where, and the web pages used) is in **[SOURCES.md](SOURCES.md)**.

All course content (slides, labs, exercises, exam solutions, summaries) belongs to **KAUST Academy**
and its instructors and TAs. It is redistributed here under **GPL-3.0**, the license of the official repos:

- [KAUST-Academy/KAUST_Academy_2026_Introduction_To_AI](https://github.com/KAUST-Academy/KAUST_Academy_2026_Introduction_To_AI): Stage 2, Dec 2025–Jan 2026 (slides, labs, exercises, summaries)
- [KAUST-Academy/KAUST_Academy_2026_Advanced_AI](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI): Stage 3, Feb 2026 (labs, summaries, schedule)
- [KAUST-Academy/2025_Artificial-Intelligence-Summer](https://github.com/KAUST-Academy/2025_Artificial-Intelligence-Summer): Summer 2025 schedule
- [KAUST-Academy/Artificial-Intelligence-Courses](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses): master curriculum v0.2.15 (newest decks and labs, homeworks, 2025/2026 exams)
- Lab contributors credited in the notebooks include **Mohamed Eltayeb** ([GitHub](https://github.com/mohammad2012191)) and **Ali Habibullah**. Stage 3 day summaries are by **Hassan Mohammed Nasr**; Stage 2 slides are by **Prof. Naeemullah Khan**.

The study guides, quizzes, cheat sheet, tutor prompt and scripts were written for this repo and are released under GPL-3.0 too.
This is an unofficial student resource and is not affiliated with or endorsed by KAUST or KAUST Academy. When it
disagrees with your instructors or the official course site, they are right.
