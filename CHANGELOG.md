# Changelog

## 4.3.0 — 2026-12-28

- **Mockups are always interactive.** The designer builds one self-contained HTML prototype
  (`docs/product/design/mockups/index.html`) instead of still pages: working navigation, the core
  flow with real input, states and motion, light/dark and language switches. PNGs of each screen are
  still taken from it for the checkpoint, coders and design QA. The checkpoint opens the prototype
  for the user; coders use it as the reference for behaviour.

## 4.2.0 — 2026-12-10

- **Self-contained research.** The Idea Lab research process is now built in
  (`skills/product-factory/research/`: playbook, panel reference, templates, panel tool) with its
  own agents `pf-scout` and `pf-analyst`, so Product Factory needs nothing else installed. A
  separately installed Idea Lab is used only when it is newer than the built-in copy.
- The product manager no longer does a fallback research pass; it writes the PRD from the research.
- `tools/sync_research.py` copies Idea Lab's research into this repo.

## 4.1.0 — 2026-12-10

- **Optional checkpoint.** Intake asks first whether to keep the checkpoint (or reads it from the
  idea message: "no checkpoint", "সরাসরি বিল্ড করো"). Without it, the user approves the whole run
  up front (`go`) and sets unattended permissions at intake; research, mockups, stack, build and
  release prep run in one go, and the checkpoint summary is written to
  `docs/product/CHECKPOINT.md`. Decisions the user would have made are taken the safer way and
  logged; a stack part whose tools are missing is swapped for an installed one, or the run stops
  with a report.

## 4.0.0 — 2026-12-03

Cross-company models and a third tool.

- **Model plan at intake.** `tools/models.py` finds what this computer can run (installed `claude`,
  `codex`, `agy` and what the accounts include; cached a week) and drafts a plan from public
  benchmarks in `tools/catalog.json`: the orchestrator is the strongest model of the session's tool
  (Fable, Astra or Gemini 4 Neon XHigh); every other role gets the best available model for its job
  from any company; reviewers never share a company with the coder; near-equal models are spread
  across companies. The user confirms or changes any role; the plan is saved in
  `docs/product/MODELS.md` and can be remembered for next time.
- **`tools/worker.py`** runs a role on another company's command-line tool in the project folder,
  with the role's instructions, and continues the same conversation for fix rounds. A role whose
  quota runs out falls back to the session's own models.
- **Antigravity (agy) support:** `references/runtime-agy.md`, installer target
  `~/.gemini/skills/product-factory`; every role runs through `worker.py` there, since Antigravity
  subagents cannot pick a model.
- Idea Lab's scouts and analyst get their models from the same plan.
- Recommended Claude Code session model is now Fable.

## 3.3.0 — 2026-12-03

Shorter build loop, from the to-do run (about 18 minutes per task, with per-task QA the slowest step
and seven tasks for one subscription feature).

- **Fewer, bigger tasks.** The architect makes one task per whole feature (data + UI + settings),
  aiming for about 12 per component; every task costs a fixed review-build-QA cycle however small.
- **Lighter per-task QA.** QA checks only the task's acceptance steps (3–8), in the default language
  and light mode. Other languages, RTL, dark mode and other platforms move to the regression pass
  every five tasks.
- **Reviewers never build.** Lint and type check only; the orchestrator's build is the one QA
  installs, and a second build slowed the emulator.

## 3.2.0 — 2026-12-03

- **Research by Idea Lab.** The research step now runs the separate Idea Lab skill in embedded
  mode: competitors and pricing, user reviews, market and social trends, and a vote on the feature
  list by several models. Research the user already has is reviewed and gap-filled instead of
  redone, and the user gives feedback before the PRD. Output moves to `docs/product/research/`.
  Without Idea Lab, the PM does a simpler research pass as before.
- **Subscription by default.** Intake suggests a free tier plus Premium through in-app purchase
  (monthly, yearly, lifetime) instead of donations. The PM splits free and Premium features and
  proposes prices from competitors; the paywall and restore are P0.
- The architect puts purchases behind one layer with a QA test mode (StoreKit configuration on the
  iOS simulator and macOS, a debug fake store elsewhere); QA checks buy, restore and cancel in test
  mode only; release prep writes the product list and the store setup steps. The run never makes a
  real purchase or creates store products.

## 3.1.1 — 2026-12-02

- The app's name, launcher icon and splash are set in the skeleton instead of at release prep, so
  QA screenshots and notifications show the real product from the first task (the to-do run showed
  the Flutter logo on iOS and in notifications for the whole build). Release prep now only checks
  them and adds the store-only sizes.

## 3.1.0 — 2026-12-02

- **Design mockups at the checkpoint.** The designer now draws the 4–6 key screens (plus the main
  screen in dark mode) as HTML using the exact design tokens, renders them to PNG with headless
  Chrome, and the checkpoint shows these images — the user sees the design instead of only reading
  DESIGN.md. Coders match the mockups, reviewers check against them, and design QA compares the
  built screens with them. A design change at the checkpoint updates the mockups too.

## 3.0.0 — 2026-12-02

Any platform, any stack, a faster build loop, and ready for public use.

**Any platform and stack**
- Platforms are suggested from the idea and confirmed by the user: android, ios, macos, windows,
  linux, web, api and cli.
- After the PRD, `pf-architect` (stack mode) writes `docs/product/STACK.md`: components, the stack
  for each with the reason and the alternative, every command, the tools needed and a size
  estimate. It runs in parallel with the designer; the user approves or changes it at the
  checkpoint. A stack the user names is a requirement.
- Full-stack products: several components in one repo, tasks tied to a component, APIs built with a
  local database, migrations and `.env.example`.
- New `references/surfaces.md`: Android via adb, web via a Playwright browser driver, API via real
  HTTP requests, CLI via the shell, iOS, macOS, Windows and Linux as launch smoke tests.
- Release prep covers web builds, API containers and CLI packages as well as the stores. Nothing is
  deployed or published.

**Faster, from a real run** (a to-do app took about 23 minutes per task, with three platforms
tested on every task)
- P0 is sized to fit one run (about 12 tasks per component); the checkpoint shows the expected task
  count and time.
- Each task is tested on one platform; the other platforms are covered by the regression pass every
  five tasks.
- Reviewer and QA run in parallel; the orchestrator builds once and QA installs that build; coders
  no longer run the product.
- Reviewers split findings into must-fix and polish; only must-fix starts another round, polish goes
  to `POLISH.md` and the report.
- QA evidence and release binaries stay on the computer instead of in git; screenshots only at
  checking steps, shrunk before viewing.
- The run keeps a Mac awake during the build (and lets go if the session dies).

**Sturdier runs**
- Task dependencies: a task whose dependency is blocked is skipped, not counted as a new block.
- Resume restarts a half-finished task cleanly; STATE.md records stage, round and regression count.
- Parking a blocked task no longer stashes the bookkeeping files.
- Generators that need an empty folder run in a temporary folder; every command is non-interactive.
- Device commands always name the emulator or simulator; `${TMPDIR:-/tmp}` on Linux.
- Machine paths and devices go to a gitignored `LOCAL.md`; gate and skeleton failures are capped
  and never lead to accepting licences.
- Intake checks git identity, pending SDK/Xcode licences and that the repo name is free; asks one question at a time where the
  tool has a question UI; per-OS Android SDK paths.
- `build` only starts the build after a recorded approval.

**Project**
- MIT license, CONTRIBUTING, SECURITY, issue templates, a Safety section in the README.
- Installer: UTF-8 on Windows, copies when a link cannot be made, backups moved outside the skill
  folders, uninstall leaves files it did not create alone.
- Skill description shortened to the spec limit; version moved to `metadata`.
- Model reasoning moved to `docs/MODELS.md`.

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
