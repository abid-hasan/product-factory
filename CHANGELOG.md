# Changelog

## 2.0.0 — 2026-12-02

Runs in Codex as well as Claude Code, and no longer assumes when or where it runs.

- **Codex support.** Same skill, same roles, same flow. Brains run on gpt-6.2-astra and workers on
  gpt-6.2-sol, chosen from current benchmarks as the closest match to Opus and Sonnet.
  Invoked with `$product-factory` in Codex.
- **One source for agents.** `roles/team.json` plus one instruction file per role; the installer
  generates Claude Code agents (`~/.claude/agents/*.md`) and Codex agents (`~/.codex/agents/*.toml`).
- **Size-based agents instead of runtime overrides.** New `pf-coder-light` (small tasks) and
  `pf-reviewer-deep` (large tasks), so model choice works the same in both tools.
- **Not tied to a time of day.** No more "overnight", "morning" or a fixed 05:30 cut-off. An
  optional time budget is asked at intake; new features stop at 80 % of it. `MORNING_REPORT.md` is
  now `REPORT.md`.
- **Speaks the user's language** instead of always Bangla; summaries in PRD, DESIGN and REPORT
  follow it.
- **Nothing machine-specific hard-coded.** GitHub owner, Android AVD and iOS simulator are detected
  at intake.
- Projects get both `AGENTS.md` and `CLAUDE.md`, so either tool can continue the work.
- New `install.py` (with `install.sh` wrapper): installs for every tool found, `--link`,
  `--claude`, `--codex`, `--uninstall`; keeps files it did not create as backups.

## 1.0.0 — 2026-12-01

First release: `/product-factory` skill for Claude Code with seven role agents, discovery with a
human checkpoint, unattended build loop with review and emulator QA, release prep for four stores,
resume from `STATE.md`, templates and a Bangla usage guide.
