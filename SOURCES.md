# Sources

Everything in this repo either comes from an official KAUST Academy source (listed below with the exact
version used) or was written for this repo from those sources. Snapshot taken **1 December 2026**.
Re-check with `./scripts/fetch_official.sh && python3 scripts/check_updates.py`.

## Official repositories (all GPL-3.0)

| Source | Version used | What this repo takes from it |
|---|---|---|
| [KAUST-Academy/KAUST_Academy_2026_Introduction_To_AI](https://github.com/KAUST-Academy/KAUST_Academy_2026_Introduction_To_AI) ([site](https://kaust-academy.github.io/KAUST_Academy_2026_Introduction_To_AI/)) | commit `0d7afcc`, 15 Jan 2026 | `slides/intro-stage/`, `summaries/intro-stage/`, `labs/intro-stage/day1–4/` (labs and exercises, copied unchanged); the Stage 2 schedule |
| [KAUST-Academy/KAUST_Academy_2026_Advanced_AI](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI) ([site](https://kaust-academy.github.io/KAUST_Academy_2026_Advanced_AI/)) | commit `d908724`, 7 Feb 2026 | `labs/advanced-stage/day1–3/`, `labs/advanced-stage/past-exams-2025/Q*_2025_Solution.ipynb`, `summaries/advanced-stage/` (copied unchanged; one summary file renamed to remove a space); Stage 3 schedule; slide links |
| [KAUST-Academy/Artificial-Intelligence-Courses](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses) | v0.2.15, commit `f01cd23`, 17 Nov 2026 | `labs/intro-stage/exams-2026/`, `labs/advanced-stage/past-exams-2026/`, the unsolved 2025 exam (`Q1_2025`, `Q2_2025`, `Q4_2025_…`, renamed), `Day2_3_Extra_Exercise_Smoking_Classifier` (renamed from `Exercise_finetuning`), `LICENSE`; every deck/lab/homework link in `curriculum/summer/` and `curriculum/full-catalog.md`; deck content used to write the study guides |
| [KAUST-Academy/2025_Artificial-Intelligence-Summer](https://github.com/KAUST-Academy/2025_Artificial-Intelligence-Summer) | commit `7864f4b`, 10 Sep 2025 | The 8-week Summer schedule (weeks, days, topics) used in `curriculum/summer/` |

## Official web pages

| Page | Used for |
|---|---|
| [KAUST Academy, AI Specialization](https://academy.kaust.edu.sa/courses/ai-specialization) | The four stages, Stage 1 Coursera agenda, the placement-test topics, and the 2026/27 program dates |
| [KAUST Academy homepage](https://academy.kaust.edu.sa/) | Program overview (stages and summer partners) |
| [KAUST news: 290 Specializations graduates](https://www.kaust.edu.sa/news/kaust-celebrates-290-graduates-of-specializations-program-strengthening-saudi-expertise-in-technology) | Program structure (four stages, eight-week Summer program) |

## People credited in the official material

- **Lab contributors** (named in the notebooks): Mohamed Eltayeb ([GitHub](https://github.com/mohammad2012191)), Ali Habibullah, Yara Alzahrani, Sattam Altwaim
- **Stage 2 slides**: Prof. Naeemullah Khan
- **Stage 3 day summaries**: Hassan Mohammed Nasr
- **Summer 2025 instructors** (from the 2025 schedule): Prof. Naeemullah Khan, Dr. Tanveer Hussain, Dr. Shaden Alshammari, Dr. Muhammad Mubashar, Dr. Prashant Aparajeya, Prof. Fabio Cuzzolin, Prof. George Turkiyyah, Dr. Salman Khan

## Written for this repo

`TUTOR.md`, `CLAUDE.md`/`AGENTS.md`, every guide in `curriculum/`, every quiz in `quizzes/`, `cheatsheets/` and `scripts/`.
They are based on the sources above. Where a guide goes beyond the slides it says so (for example the Faster R-CNN background-label note in Stage 3 day 3).
The Stage 1 readiness quiz is practice written around the official sample-test topics, **not** the real placement test.

## Requested but not used

- **The KAUST Academy Telegram group:** it could not be accessed, so nothing here comes from it.
- **Mohamed Eltayeb's LinkedIn posts:** LinkedIn blocked automated reading. His GitHub profile and his credits in the notebooks were used instead.

## Summer program files (added 1 Dec 2026)

- `labs/summer/`: 171 notebooks (the 134 labs and homeworks linked from the week guides, plus the 37 `_Solution` notebooks beside them), copied unchanged from [KAUST-Academy/Artificial-Intelligence-Courses](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses) `Labs/`, version 0.2.15, commit `f01cd23` (2026-11-17). Same folder layout as the official `Labs/`.
- `slides/summer/`: the text of the 67 Summer decks, flattened from the same commit's `LaTeX/<Course>/<deck>.tex` and `LaTeX/sections/` (preamble and figures left out). The built PDFs stay in the official repo and are linked from each week guide.
- License: GPL-3.0, as the official repo.
