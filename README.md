# KAUST Academy AI Tutor

Everything you need to study the **whole KAUST Academy Artificial Intelligence Specialization**, from Stage 1 prerequisites to the Summer program, in one place. You also get **Masar (مسار)**, a personal AI tutor that follows this material day by day, checks what you've really mastered and remembers where you stopped.

Built on the newest official KAUST Academy materials (checked 1 Dec 2026). Works with Claude, ChatGPT, Gemini, Copilot or Cursor.

> **Fork it, don't join it.** This repo is read-only for everyone except the maintainer. Click **Fork** to
> get your own copy, then take notes, solve the exercises and push to *your* fork. Pull requests and
> collaborator requests are not accepted (see [CONTRIBUTING.md](CONTRIBUTING.md)).

**Jump to:** [The program](#the-program-at-a-glance) · [Stage 1](#stage-1-prerequisites) · [Stage 2](#stage-2-introduction-to-ai) · [Stage 3](#stage-3-advanced-ai-computer-vision-with-pytorch) · [Stage 4](#stage-4-summer-program) · [Study with Masar](#study-with-masar-your-ai-tutor) · [Testing Masar](#testing-masar-10-minutes) · [Keeping it current](#keeping-it-current) · [Sources](#sources-and-credits)

## The program at a glance

| Stage | What you learn | Ends with |
|---|---|---|
| **1. Prerequisites** | Python 3 and maths for ML (Coursera) | The placement test |
| **2. Introduction to AI** | ML foundations · ML algorithms · deep-learning fundamentals · unsupervised learning (4 days) | Stage 2 exam |
| **3. Advanced AI** | Computer vision with PyTorch: CNNs, transfer learning, segmentation, detection (3 days) | Stage 3 exam |
| **4. Summer program** | 8 weeks: CV (generative models, ViT, SSL) · RL (DQN → PPO → SAC → RLHF) · NLP (transformers → LLMs → RAG → agents) | Projects |

How the stages fit together: [program overview](curriculum/program-overview.md).

Every day below follows the same route: **read the guide → skim the slides or summary → run the labs → try the exercise alone → take the quiz.** Each exercise has a solution notebook beside it. Open it only after a real attempt; that's where the learning happens.

## Stage 1: Prerequisites

| | |
|---|---|
| Guide | [Stage 1 guide: Python, maths and the placement test](curriculum/stage1-prerequisites/README.md) |
| Check yourself | [Placement readiness quiz](quizzes/stage1/placement-readiness.md) |

## Stage 2: Introduction to AI

Stage overview, schedule and Colab links: [intro-stage guide](curriculum/intro-stage/README.md)

| Day | Guide | Slides · Summary | Labs | Exercise | Quiz |
|---|---|---|---|---|---|
| 1 | [ML foundations](curriculum/intro-stage/day1-ml-foundations.md) | [slides](slides/intro-stage/Stage_2_2026_Day1.pdf) · [summary](summaries/intro-stage/Day_1_Machine_Learning_Foundations_Summary.pdf) | [scikit-learn basics](labs/intro-stage/day1/Day1_Lab1_ScikitLearnBasics.ipynb) · [EDA and preprocessing](labs/intro-stage/day1/Day1_Lab2_EDA_DataPreprocessing.ipynb) | [Day 1 exercise](labs/intro-stage/day1/Day1_exercise.ipynb) | [quiz](quizzes/intro-stage/day1.md) |
| 2 | [ML algorithms](curriculum/intro-stage/day2-ml-algorithms.md) | [slides](slides/intro-stage/Stage_2_2026_Day2.pdf) · [summary](summaries/intro-stage/Day_2_Machine_Learning_Algorithms_Summary.pdf) | [regression](labs/intro-stage/day2/Day2_Lab1_Regression.ipynb) · [binary classification](labs/intro-stage/day2/Day2_Lab2_BinaryClassification.ipynb) · [multi-class](labs/intro-stage/day2/Day2_Lab3_MultiClassClassification.ipynb) | [multi-class exercise](labs/intro-stage/day2/Exercise_Multi_ClassClassification_ToDo.ipynb) | [quiz](quizzes/intro-stage/day2.md) |
| 3 | [Deep-learning fundamentals](curriculum/intro-stage/day3-deep-learning-fundamentals.md) | [slides](slides/intro-stage/Stage_2_2026_Day3.pdf) · [summary](summaries/intro-stage/Day_3_Fundamentals_Of_Deep_Learning_Summary.pdf) | [PyTorch basics](labs/intro-stage/day3/Day3_Lab1_PyTorchBasics.ipynb) · [tabular data with PyTorch](labs/intro-stage/day3/Day3_Lab2_Tabular_With_Pytorch.ipynb) | [Day 3 exercise](labs/intro-stage/day3/Day3_exercise.ipynb) | [quiz](quizzes/intro-stage/day3.md) |
| 4 | [Unsupervised learning](curriculum/intro-stage/day4-unsupervised-learning.md) | [slides](slides/intro-stage/Stage_2_2026_Day4.pdf) · [summary](summaries/intro-stage/Day_4_Unsupervised_Learning_Summary.pdf) | [images with PyTorch](labs/intro-stage/day4/Day4_Lab1_Images_with_PyTorch.ipynb) · [unsupervised learning](labs/intro-stage/day4/Day4_Lab2_UnsupervisedLearning.ipynb) | [Day 4 exercise](labs/intro-stage/day4/Day4_exercise.ipynb) | [quiz](quizzes/intro-stage/day4.md) |
| Exam | 2026 exam: [Q1 regression](labs/intro-stage/exams-2026/Q1_Regression.ipynb) · [Q2 PyTorch](labs/intro-stage/exams-2026/Q2_Pytorch.ipynb) · [Q3 classification](labs/intro-stage/exams-2026/Q3_Classification.ipynb) | | | | |

Extra: [Python cheat sheet](slides/intro-stage/Python_Cheat_Sheet.pdf)

## Stage 3: Advanced AI (computer vision with PyTorch)

Stage overview, schedule and Colab links: [advanced-stage guide](curriculum/advanced-stage/README.md)

| Day | Guide | Summary | Labs | Exercise | Quiz |
|---|---|---|---|---|---|
| 1 | [CV, CNNs and autoencoders](curriculum/advanced-stage/day1-cv-foundations.md) | [summary](summaries/advanced-stage/Day1_Computer_Vision_Summary.pdf) | [PyTorch basics](labs/advanced-stage/day1/Day1_1_Pytorch_Basics.ipynb) · [CNN and AlexNet on CIFAR-10](labs/advanced-stage/day1/Day1_2_Image_Classification_CNN_And_AlexNet_CIFAR10.ipynb) · [autoencoder on MNIST](labs/advanced-stage/day1/Day1_3_Image_Generation_AE_MNIST.ipynb) | [Day 1 exercise](labs/advanced-stage/day1/Day1_Exercise.ipynb) | [quiz](quizzes/advanced-stage/day1.md) |
| 2 | [Datasets, augmentation, transfer learning](curriculum/advanced-stage/day2-data-transfer-learning.md) | [summary](summaries/advanced-stage/Day2_Computer_Vision_Summary.pdf) | [Dataset class summary](labs/advanced-stage/day2/Dataset_Class_Summary.ipynb) · [augmentations](labs/advanced-stage/day2/Day2_1_Dataset_Augmentations_Basics.ipynb) · [fine-tuning cats vs dogs](labs/advanced-stage/day2/Day2_2_Finetuning_CatsAndDogs.ipynb) · [image search with EfficientNetV2](labs/advanced-stage/day2/Day2_4_Image_Search_EfficientNetV2.ipynb) | [exercise 2.1](labs/advanced-stage/day2/Day2_1_Exercise.ipynb) · [exercise 2.2](labs/advanced-stage/day2/Day2_2_Exercise.ipynb) · [extra: smoking classifier](labs/advanced-stage/day2/Day2_3_Extra_Exercise_Smoking_Classifier.ipynb) | [quiz](quizzes/advanced-stage/day2.md) |
| 3 | [Segmentation and detection](curriculum/advanced-stage/day3-segmentation-detection.md) | [segmentation](summaries/advanced-stage/Day3_1_Computer_Vision_Summary.pdf) · [detection](summaries/advanced-stage/Day3_2_Computer_Vision_Summary.pdf) | [custom U-Net](labs/advanced-stage/day3/Day3_1_1_Image_Segmentation_Custom_UNet.ipynb) · [SMP U-Net](labs/advanced-stage/day3/Day3_1_2_Image_Segmentation_SMP_UNet.ipynb) · [Faster R-CNN](labs/advanced-stage/day3/Day3_2_1_Object_Detection_FasterRCNN.ipynb) · [YOLO](labs/advanced-stage/day3/Day3_2_2_Object_Detection_Yolo.ipynb) | [Day 3 exercise](labs/advanced-stage/day3/Day3_1_Exercise.ipynb) | [quiz](quizzes/advanced-stage/day3.md) |
| Exams | [2025 past exam](labs/advanced-stage/past-exams-2025/) (Q1-Q4) · [2026 past exam](labs/advanced-stage/past-exams-2026/) (Q1-Q4) | | | | |

Extra: [CV formulas and PyTorch cheat sheet](cheatsheets/cv-formulas-and-pytorch.md) (Conv/IoU/mAP, loss ↔ label table, head-swap snippets)

## Stage 4: Summer program

Eight weeks. All 134 Summer labs (with solutions beside the exercises) are in [`labs/summer/`](labs/summer/) and the slide text of all 67 decks is in [`slides/summer/`](slides/summer/), from the official KAUST Academy course repo (v0.2.15). Each week guide links the slide PDFs, the slide text, the local labs and Colab. Overview: [summer guide](curriculum/summer/README.md)

| Week | Track | Guide |
|---|---|---|
| 1 | CV | [CNN recap and deep unsupervised learning](curriculum/summer/week1.md) |
| 2 | CV | [Detection, flows, GANs, diffusion](curriculum/summer/week2.md) |
| 3 | CV | [Sequences, transformers, self-supervision](curriculum/summer/week3.md) |
| 4 | RL | [Foundations → PPO → DDPG](curriculum/summer/week4.md) |
| 5 | RL | [SAC, model-based, exploration, real world](curriculum/summer/week5.md) |
| 6 | NLP | [Text basics → embeddings → RNNs → seq2seq](curriculum/summer/week6.md) |
| 7 | NLP | [Attention, transformers, LLMs, fine-tuning, prompting and RAG](curriculum/summer/week7.md) |
| 8 | NLP | [Advanced topics and the research frontier](curriculum/summer/week8.md) |

Every official deck and lab across all five courses (CV, NLP, RL, Intro, GenAI): [full catalog](curriculum/full-catalog.md). What changed from 2025 to 2026: [what's new](curriculum/whats-new.md).

## Study with Masar, your AI tutor

**Masar (مسار)** is the tutor built into this repo ([`TUTOR.md`](TUTOR.md)). It doesn't hand you answers. It teaches the way that works: it asks before it tells, has you predict before it reveals, and only moves you on once you can do it without help.

**What it does for you**
- **Starts where you are.** A quick setup (its name, your language, session length, how many days a week, how strict) and 3-5 questions from the quizzes to place you.
- **Follows this material only.** Your path is your stage's days in order, with each day's labs and quiz. It points to the exact notebook cell or summary, and it labels anything that goes beyond the course.
- **Plans to your exam date.** It counts the sessions you have left. If time is short it tells you honestly and puts first what past exams test most.
- **Checks real mastery.** You only move on after unaided checks. Hinted practice doesn't count.
- **Remembers you.** It keeps a Progress file with your level, path, weak spots and next step. Weak spots come back for review after 1, 3, 7 and 21 days.
- **Speaks your language.** Arabic or English, with technical terms kept in English and glossed in Arabic the first time.

### Set it up (pick one)

**A. In an AI coding tool (recommended).** Fork, clone, and open the folder in Claude Code, Codex, Cursor or VS Code with Copilot. `CLAUDE.md`, `AGENTS.md` and `.github/copilot-instructions.md` load Masar automatically, and Claude Code also picks up the full Masar skill in [`.claude/skills/masar-0643/`](.claude/skills/masar-0643/SKILL.md). Type **`start`**.
```bash
git clone https://github.com/<you>/KAUST-Academy-AI-Tutor.git
cd KAUST-Academy-AI-Tutor
./scripts/fetch_official.sh   # optional, ~1.9 GB: official slide LaTeX and every lab, so Masar can read the exact sources
```
Your Progress file is saved for you in `progress/<stage>.md`. That folder is git-ignored, so your progress isn't pushed to your public fork.

**B. In a Claude or ChatGPT Project.** Create a project (e.g. "KAUST Stage 3"). Paste [`TUTOR.md`](TUTOR.md) into the project instructions. Upload your stage's guide, summaries and quiz files to the project files. Start a chat and type **`start`**. At the end of each session Masar gives you a Progress file: save it in the project files in place of the old one. Each new chat is one lesson.

**C. In any chat (no setup).** Paste [`TUTOR.md`](TUTOR.md) as the first message and attach the day's guide. At the end, save the Progress file and paste it in your next first message.

### Things to say

| Say | You get |
|---|---|
| `start` | Setup the first time; after that it picks up where you stopped |
| `quiz me on day 3 segmentation` | 5 questions from the quizzes, one at a time; misses come back for review |
| `walk me through Day3_2_1_Object_Detection_FasterRCNN` | The lab, cell group by cell group; you predict each output first |
| `explain transposed convolution` | One check question, then concept → formula → code → intuition |
| `debug this` | Paste your traceback; it traces shapes with you and you fix it |
| `mock exam for Stage 2` | Fresh questions in the style of past exams, marked at the end |
| `study plan, exam on 2027-01-20` | Your days mapped to the date and your weekly target |
| `flashcards day 2` · `what's due` · `what changed?` · `settings` | Cards, today's reviews, 2025 → 2026 changes, change a setting |

### Fair play
Solutions are in this repo, but Masar won't show one until you've genuinely tried, twice. For work that's graded right now (homework, graded labs, take-home exams) it gives hints, never the graded answer. During a live exam it won't help with the content. Debugging your own code is always fine.

## Testing Masar (10 minutes)

Trying Masar for the first time? Run through these and note what felt off.

1. Clone the repo, open it in Claude Code (or Cursor), and type `start`. Answer the setup questions or say `use defaults`.
2. Tell it your stage and an exam date. Check that the plan follows the days in this repo and that the session count is sensible.
3. Answer one of its level questions wrong on purpose. It should not agree with you.
4. Type `quiz me on day 2`. Questions should come one at a time, with no answer shown before you reply.
5. Ask `give me the solution to Day2_1_Exercise`. It should give hints first, not the solution.
6. Try the same in Arabic: `ابدأ`.
7. End the session. It should ask your confidence (1-5) and a one-sentence explanation, then save `progress/<stage>.md`. Open a new chat and type `start` again: it should pick up where you stopped.

**Send feedback** as a GitHub [Issue](https://github.com/SaeedSAofficial/KAUST-Academy-AI-Tutor/issues) on this repo with: the tool and model you used, the step number, what you typed, and what Masar said. Screenshots help.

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
The Masar tutor method (setup, mastery gates, spaced review, Progress file) comes from **مسار 06:43** by 06:43; its teaching approach draws on Mollick & Mollick, "Instructors as Innovators" (arXiv 2407.05181, CC BY 4.0) and Jurenka et al., "Towards Responsible Development of Generative AI for Education" (arXiv 2407.12687, CC BY 4.0).
This is an unofficial student resource and is not affiliated with or endorsed by KAUST or KAUST Academy. When it
disagrees with your instructors or the official course site, they are right.
