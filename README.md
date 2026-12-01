# Product Factory

**From a two-line idea to a researched, designed, built and release-ready Flutter app — overnight.**

Product Factory is a Claude Code skill plus a team of seven role agents. You hand over a rough idea
before you leave; a product manager researches the market, a designer defines the design language,
you approve both in ten minutes, and the team builds, reviews, tests and packages the app while you
are away. In the morning you get a working app, store-ready assets and a report that tells you
exactly what is left for you to do.

> বাংলায় সহজ ব্যবহার-নির্দেশিকা: [docs/USAGE.bn.md](docs/USAGE.bn.md)

---

## How it works

```
  you ──► /product-factory "idea"
            │
            ▼
  ┌─────────────── Half 1 · Discovery (you are present, ~30–45 min) ───────────────┐
  │  Intake ─► Research ─► PRD ─► Design ─► CHECKPOINT  (you review, reply "build") │
  └──────────────────────────────────────────────────────────────────────────────────┘
            │
            ▼
  ┌─────────────────── Half 2 · Build (unattended, overnight) ──────────────────────┐
  │  Skeleton + private repo                                                         │
  │  Build loop per task:  coder ─► analyze/build ─► reviewer ─► QA ─► commit+push   │
  │                          ▲___________ fix list (max 3 rounds) ___________|       │
  │  Design QA ─► Release prep ─► MORNING_REPORT.md                                  │
  └──────────────────────────────────────────────────────────────────────────────────┘
```

The checkpoint exists because a wrong product direction wastes a whole night of code; ten minutes
of review on the PRD and design is the cheapest place to catch it.

## The team: brains and workers

Brains decide and judge, so they run on Opus. Workers carry out a clear brief, so they run on the
cheaper Sonnet. The orchestrator picks the model and effort per task size.

| Role | Agent | Model · effort | Type | Responsibility |
|---|---|---|---|---|
| Orchestrator | main session | Opus · High | Brain | Runs every phase, briefs agents, keeps state, commits and pushes. Writes no app code. |
| Product manager | `pf-pm` | Opus · High | Brain | Competitor research, feature matrix, PRD with P0/P1/P2 priorities |
| Designer | `pf-designer` | Opus · Medium | Brain | Design language, tokens, screen specs, app icon; design QA on screenshots |
| Architect | `pf-architect` | Opus · Medium | Brain | Stack, project skeleton, theme from tokens, project rules, task plan |
| Reviewer | `pf-reviewer` | Opus · Medium (High for large tasks) | Brain | Independent code review against task, PRD and design. Read-only. |
| Coder | `pf-coder` | Sonnet · Low (small) / Medium | Worker | Implements one task at a time. Never commits. |
| QA tester | `pf-qa` | Sonnet · Medium | Worker | Runs the app, taps through steps, screenshots, pass/fail |
| Release | `pf-release` | Sonnet · Low | Worker | Icons, splash, builds, store listings, screenshots, release checklist |

Reviewers and QA never see the coder's own summary — they check the diff and the running app
independently.

## What you get in the morning

```
<your-app>/
├── lib/ …                      the Flutter app (Android, iOS, macOS, Windows)
├── docs/product/
│   ├── MORNING_REPORT.md       start here: what to do, what got built, what is blocked
│   ├── RESEARCH.md  PRD.md  DESIGN.md  ARCHITECTURE.md
│   ├── TASKS.md  DECISIONS.md  STATE.md
│   └── qa/<task>/*.png         screenshots from every test
└── release/
    ├── RELEASE.md              per-store checklist
    ├── builds/                 AAB, unsigned iOS and macOS builds
    ├── store/<store>/          listing text + screenshots per store
    └── privacy-policy.md
```

## Requirements

| Need | Why |
|---|---|
| Claude Code (desktop app or CLI) with Opus and Sonnet | runs the skill and agents |
| macOS with Xcode | iOS and macOS builds, iOS Simulator |
| Flutter SDK on `PATH` | the app |
| Android SDK + an emulator AVD | interactive QA |
| `gh` CLI signed in to the repo owner's account | creates the private repo |
| A Windows PC (later, optional) | Windows builds — Flutter cannot cross-compile them |

Machine-specific values (GitHub owner, Android AVD, iOS simulator, SDK path) live in the project's
`docs/product/IDEA.md`. Defaults are in
[`skills/product-factory/templates/IDEA.md`](skills/product-factory/templates/IDEA.md) — change
them there once for your machine or team.

## Install

```bash
git clone https://github.com/abid-hasan/product-factory.git
cd product-factory
./install.sh          # copies into ~/.claude/skills and ~/.claude/agents
./install.sh --link   # or symlink, so `git pull` updates the installed skill
```

Restart Claude Code (or start a new session) and `/product-factory` appears in the skill list.

## Usage

```
/product-factory A to-do app in Flutter, as good as the best to-do apps in the world.
/product-factory build      # at the checkpoint, approves the plan and starts the night
/product-factory resume     # continue after a crash, a usage limit or in a new session
```

Before you leave at the checkpoint:

1. Set the session's permission mode to **Bypass**, otherwise the night stops at the first prompt.
2. Keep the Mac awake.
3. Keep the Android emulator available (QA starts it if it is not running).

## Guardrails

- Works only in an empty folder; never touches an existing project.
- Never uploads to a store, never creates signing keys, certificates or store accounts, never writes
  secrets into the repo.
- Never installs on a physical phone — Android emulator, iOS Simulator and the local Mac only.
- Commit messages and repo text never mention AI or tools.
- No test files: the generated app is tested manually and by the QA agent on emulators.
- Decisions the agents had to make alone are logged in `DECISIONS.md` and surfaced in the report.
- Stops starting new features at 05:30 or after three blocked tasks in a row, so release prep and
  the report always get done.

## Known limits

- iOS and macOS QA is a launch smoke test (opens, correct first screen, no crash); full tap-through
  testing runs on Android only, because the iOS Simulator has no built-in command-line tapping.
- Release builds for Apple platforms are unsigned; you archive and sign in Xcode.
- Windows: the code and MSIX config are ready; the build runs on a Windows PC.
- One night ships a focused v1 (the PRD's P0 list), not feature parity with mature products.

## Repository layout

```
skills/product-factory/
├── SKILL.md                 orchestrator instructions
├── references/build.md      Half 2 step by step
├── references/release.md    release and store prep rules
└── templates/               IDEA, PRD, DESIGN, TASKS, STATE, DECISIONS, MORNING_REPORT, RELEASE
agents/                      pf-pm, pf-designer, pf-architect, pf-reviewer, pf-coder, pf-qa, pf-release
docs/USAGE.bn.md             Bangla usage guide
install.sh
```

## Changelog

See [CHANGELOG.md](CHANGELOG.md).
