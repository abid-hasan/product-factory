# Changelog

## 1.0.0 — 2026-12-01

First release.

- `/product-factory` skill with two halves: discovery with a human checkpoint, then an unattended build.
- Seven role agents: brains on Opus (`pf-pm`, `pf-designer`, `pf-architect`, `pf-reviewer`) and
  workers on Sonnet (`pf-coder`, `pf-qa`, `pf-release`), with model and effort chosen by task size.
- Build loop: coder → analyze/build gates → independent review → QA on emulator → commit and push,
  with up to three fix rounds per task.
- QA: interactive Android emulator testing over adb; launch smoke tests on iOS Simulator and macOS.
- Release prep for Google Play, App Store, Mac App Store and Microsoft Store: icons, builds,
  listings, screenshots, privacy policy draft and a per-store checklist.
- Resume from `docs/product/STATE.md` after a crash or usage limit.
- Templates for IDEA, PRD, DESIGN, TASKS, STATE, DECISIONS, MORNING_REPORT and RELEASE.
- `install.sh` with copy or symlink mode.
