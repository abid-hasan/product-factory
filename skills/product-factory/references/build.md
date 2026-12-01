# Half 2 — Build (unattended)

Nobody is awake to answer. Decide, log in DECISIONS.md, keep going.
Update `docs/product/STATE.md` after every step below.

## 6. Skeleton and repo

1. Brief `pf-architect` (Brain) with IDEA, PRD, DESIGN. It produces:
   - the Flutter project in the current folder:
     `flutter create --org <org from package id> --project-name <snake_name> --platforms <from IDEA> .`
   - folder structure, state management, storage, routing, l10n set up for the IDEA languages
   - `lib/core/theme/` built from DESIGN.md tokens (light + dark), nothing hard-coded in widgets
   - `analysis_options.yaml` with strict lints
   - project `CLAUDE.md`: the stack, folder rules, "read docs/product/DESIGN.md before any UI work",
     "no test files", the commit-message rule
   - `docs/product/ARCHITECTURE.md`
   - `docs/product/TASKS.md` from `templates/TASKS.md`: every P0 then P1 story split into tasks of
     size S or M, ordered so each builds on the last, each with acceptance criteria and QA steps
     that name buttons by their visible text
2. Gates: `flutter pub get`, `flutter analyze` (zero errors), `flutter build apk --debug`.
   Failures go back to the architect.
3. Repo (you, the orchestrator):
   ```bash
   git init -b main && git add -A && git commit -m "chore: project skeleton"
   gh repo create <owner>/<repo-name> --private --source . --push
   ```
   If `gh` is not on the IDEA.md owner's account, do not switch accounts: keep committing locally,
   log it in DECISIONS.md, and say so at the top of the morning report.

## 7. Build loop

For each task in TASKS.md with `Status: todo`, top to bottom:

1. Set it `in-progress` in TASKS.md and STATE.md.
2. **`pf-coder`** (Worker) — model/effort from the size table in SKILL.md. Brief: the task block
   verbatim, the DESIGN.md sections it touches, ARCHITECTURE.md rules, files likely involved.
3. **Gates** (you run them; they are cheap and objective):
   `flutter analyze` → zero errors · `flutter build apk --debug` → succeeds.
   Failure → back to the coder with the exact error output.
4. **`pf-reviewer`** (Brain) — brief: task block + `git diff` of uncommitted changes + paths to PRD
   and DESIGN. Not the coder's summary.
5. **`pf-qa`** (Worker) — brief: task id, QA steps, platforms to run (Android always; iOS and macOS
   for tasks that change a screen's layout). It saves screenshots to `docs/product/qa/<task-id>/`.
6. Verdicts:
   - reviewer PASS and QA PASS → commit `feat(<area>): <task title>` and push.
   - any FAIL → send the coder the reviewer's numbered fix list and/or QA's failing step and
     screenshot path; repeat from 3. A QA failure caused by a wrong tap (not an app bug) goes back
     to QA, not the coder.
   - after 3 rounds still failing → `Status: blocked` with the reason, `git stash` the work
     (name the stash after the task id), move on. Note the stash in the morning report.
7. Set `done` with the commit hash. Next task.

Every 5 done tasks, run `pf-qa` once over the main flows on Android as a regression pass.

## 8. Design QA

Brief `pf-designer` with DESIGN.md and the whole `docs/product/qa/` folder. It returns a numbered
list of mismatches (spacing, colour, type, states, dark mode). Turn it into S tasks at the end of
TASKS.md and run them through the normal loop. One round only — then move on.

## 9. Release prep

Brief `pf-release` with IDEA, PRD, DESIGN and `references/release.md` (pass the absolute path
of this skill folder). Commit `chore(release): store assets and release checklist` and push.

## 10. Morning report

Fill `templates/MORNING_REPORT.md` into `docs/product/MORNING_REPORT.md`, commit, push.
The user reads it first thing; lead with what they must do, in simple Bangla.
