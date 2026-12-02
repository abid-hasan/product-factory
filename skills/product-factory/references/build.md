# Half 2 — Build (user not needed)

The user approved and may be busy or gone. Decide, log the decision in DECISIONS.md, keep going.
Update `docs/product/STATE.md` after every step below.

## 6. Skeleton and repo

1. Brief `pf-architect` with IDEA, PRD and DESIGN. It produces:
   - the Flutter project in the current folder:
     `flutter create --org <org from package id> --project-name <snake_name> --platforms <from IDEA> .`
   - folder structure, state management, storage, routing, l10n for the IDEA languages
   - `lib/core/theme/` built from DESIGN.md tokens (light and dark), nothing hard-coded in widgets
   - `analysis_options.yaml` with strict lints
   - the project's agent rules file — both `CLAUDE.md` and `AGENTS.md` with the same content, so
     either tool follows them: the stack, folder rules, "read docs/product/DESIGN.md before any UI
     work", "no test files", the commit-message rule
   - `docs/product/ARCHITECTURE.md`
   - `docs/product/TASKS.md` from `templates/TASKS.md`: every P0 then P1 story split into S or M
     tasks, ordered so each builds on the last, each with acceptance criteria and QA steps that name
     buttons by their visible text
2. Gates: `flutter pub get`, `flutter analyze` (zero errors), `flutter build apk --debug`.
   Failures go back to the architect.
3. Repo (you, the orchestrator):
   ```bash
   git init -b main && git add -A && git commit -m "chore: project skeleton"
   gh repo create <owner>/<repo-name> --private --source . --push
   ```
   If `gh` is not signed in as the IDEA.md owner, do not switch accounts: keep committing locally,
   log it in DECISIONS.md, and put it at the top of the report.

## 7. Build loop

For each task in TASKS.md with `Status: todo`, top to bottom:

1. Set it `in-progress` in TASKS.md and STATE.md.
2. **Coder** (`pf-coder-light` for S, `pf-coder` for M/L). Brief: the task block verbatim, the
   DESIGN.md sections it touches, ARCHITECTURE.md rules, files likely involved.
3. **Gates** (you run them; they are cheap and objective):
   `flutter analyze` → zero errors · `flutter build apk --debug` → succeeds.
   A failure goes back to the coder with the exact error output.
4. **Reviewer** (`pf-reviewer`, or `pf-reviewer-deep` for L). Brief: the task block, the uncommitted
   `git diff` plus new files, paths to PRD and DESIGN — not the coder's summary.
5. **`pf-qa`**. Brief: task id, QA steps, platforms (Android always; iOS and macOS when the task
   changes a screen's layout). Screenshots go to `docs/product/qa/<task-id>/`.
6. Verdicts:
   - reviewer PASS and QA PASS → commit `feat(<area>): <task title>` and push.
   - any FAIL → send the coder the reviewer's numbered fix list and/or QA's failing step and
     screenshot path; repeat from 3. A QA failure caused by a missed tap, not an app bug, goes back
     to QA instead.
   - still failing after 3 rounds → `Status: blocked` with the reason, `git stash push -m "<task-id>"`,
     move on, and list the stash in the report.
7. Set `done` with the commit hash. Next task.

After every 5 done tasks, run `pf-qa` once over the main flows on Android as a regression pass.

## 8. Design QA

Brief `pf-designer` (design-QA mode) with DESIGN.md and the whole `docs/product/qa/` folder. Turn its
must-fix list into S tasks at the end of TASKS.md and run them through the loop. One round only.

## 9. Release prep

Brief `pf-release` with IDEA, PRD, DESIGN and the absolute path of `references/release.md`.
Commit `chore(release): store assets and release checklist` and push.

## 10. Report

Fill `templates/REPORT.md` into `docs/product/REPORT.md`, in the user's language, commit and push.
Lead with what the user must do next. Then tell the user, in one short message, that the run is
finished and where the report is.
