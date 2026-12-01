# Self-curation: build a Course profile from any material
Masar curates itself for whatever material it meets: a repo opened in Claude Code or Cursor, a folder, files in a Claude or ChatGPT Project, or a pasted syllabus. The result is a **Course profile**, built once and reused, so every session teaches from the material like a hand-written course tutor would.

## When
- Course mode starts and no profile exists for this material.
- The profile is stale: its file count or newest-file date no longer matches, or the learner says the material changed.
- The learner says "re-map", «حدّث الخريطة» or "refresh the course".
Tell the learner in one line before scanning ("I'll map this course first, about a minute"), and in one line after ("Mapped: 4 stages, 15 units, quizzes for 11, answer files hidden").

## Scan (cheap first, never read everything)
1. List the tree (names only, skip `.git`, `node_modules`, build output, data folders, large binaries).
2. Read the index files: root `README`, `syllabus`, `SUMMARY.md`, table of contents, `curriculum/`, `schedule`, course catalogue; course-site pages the learner gives.
3. Read host rules if present: `TUTOR.md`, `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `CONTRIBUTING.md`, a course "AI policy". They follow the host rules in `course-mode.md` section 4.
4. Open one sample of each file type found (one notebook, one quiz, one summary) only to learn its format; not more.

## Work out
| Field | How |
|---|---|
| Units and order | the index first; else numbered names (`day1`, `week02`, `ch03`, `lecture-4`, `unit_5`, `01-`); else folder order. Group by level (stage, part, module) when the index does |
| Unit titles | the index or each guide's first heading; never invent |
| File roles per unit | guide or notes, slides, summary, lab or example, exercise (`exercise`, `todo`, `homework`, `assignment`, `problem`), quiz or check, past exam, extra |
| Answer files to hide | names with `solution`, `solved`, `answer`, `key`, `sol`, `_ans`; folders like `solutions/`, `exercise-solutions/`; `<details>` blocks in quizzes; "answers at the end" sections |
| Subject habits | from the files: PyTorch or tensors: trace shapes `[B, C, H, W]`; general code: they run it, tests judge; maths: units and worked steps; accounting: does it balance, local rules; languages: produce before correct; law or medicine: concepts only, point to a professional |
| Updates | scripts or notes for fetching newer material (fetch, sync, update); offer to run them only with the learner's OK and the size stated |
| Gaps | units listed in the index with missing or unreadable files: "not in material" |

## Save the profile
- Workspace: `progress/course-profile.md` (same git-ignored folder as the Progress files; suggest `progress/` in `.gitignore`). If the repo already has a profile or a tailored `TUTOR.md`, use that instead of re-scanning.
- Project or chat: put a short Course map in the Progress file (section "Course map"); the full profile stays in your working notes for the session.
- Format (labels in the learner's language), at most about 60 lines:
```
# Course profile | Masar
Material: <name> | Root: <path or project> | Scanned: <date> | Files: <count> | Newest: <date>
Host rules: <files, one line on what they add> | none
Teach with: <subject habits, one line>
Hide until a genuine attempt: <patterns and folders>
Update: <script or note> | none
## Map
<level>
- <unit n: title> | guide: <> | slides/summary: <> | practice: <labs> | exercise: <> | check: <quiz/exam> | <gaps>
## Checks bank
- <quiz files and past exams, one line each>
```
- Each session: read the profile, open only the current unit's files.

## Curate the repo for others (only when asked)
Triggers: "set up Masar for this repo", "curate this repo", "make a tutor for this course", «جهّز مسار لهذا المستودع».
1. Build or refresh the profile.
2. Propose, as a list of files with one line each, and wait for a yes:
   - `TUTOR.md`: from `assets/TUTOR-template.md`, filled from the profile (map table, subject habits, answer patterns, host sources); keep it under 8,000 characters so it can be pasted into any chat or project.
   - Loader lines in `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`: "Read and follow TUTOR.md; Progress files in progress/". Edit existing files minimally; never delete the maintainer's content.
   - README: a linked material map (unit × guide, slides, labs, exercise, quiz; answer files not linked) and a "Study with Masar" section (what it does, setup in a coding tool / a project / any chat, commands, fair play).
   - `.gitignore`: `progress/`.
3. An existing `TUTOR.md` or tutor prompt: merge it into the new one (keep its source rules, modes and integrity rules; the stricter rule wins) and say what was kept; never silently replace it.
4. Write only after the yes. Then verify, with a tool if you have one, and report the numbers: `TUTOR.md` length in characters (for example `wc -m TUTOR.md` or Python `len()`), trimmed until under 8,000, never estimated (no tool to measure: say it is unmeasured); every new link points to a real file or folder; no new link or path in prose points to an answer file or folder (link the exercise, never its solution). Do not commit or push unless asked.
5. Licence: say once that whatever goes into the repo takes the repo's licence.
