# Product Factory

**From a short idea to a researched, designed, built and release-ready Flutter app — while you do something else.**

Product Factory is an agent skill for **Claude Code** and **Codex**, plus a team of nine role agents.
You describe an app in a line or two. A product manager researches the market, a designer defines
the design language, and you approve both in about ten minutes. Then the team builds, reviews, tests
and packages the app on its own — whether you go back to other work, into a meeting, or home. When
it finishes you get a working app, store-ready assets and a report that says exactly what is left
for you to do.

> বাংলায় সহজ ব্যবহার-নির্দেশিকা: [docs/USAGE.bn.md](docs/USAGE.bn.md)

---

## How it works

```
  you ──► /product-factory "idea"        (Codex: $product-factory "idea")
            │
            ▼
  ┌──────────── Half 1 · Discovery (you are present, ~30–45 min) ────────────┐
  │  Intake ─► Research ─► PRD ─► Design ─► CHECKPOINT (you approve: build)   │
  └───────────────────────────────────────────────────────────────────────────┘
            │
            ▼
  ┌───────────────── Half 2 · Build (runs without you) ───────────────────────┐
  │  Skeleton + private repo                                                   │
  │  Per task:  coder ─► analyze/build ─► reviewer ─► QA ─► commit + push      │
  │               ▲________ fix list, at most 3 rounds ________|               │
  │  Design QA ─► Release prep ─► REPORT.md                                    │
  └────────────────────────────────────────────────────────────────────────────┘
```

The checkpoint exists because a wrong product direction wastes the whole build; ten minutes of
review on the PRD and design is the cheapest place to catch it.

## The team: brains and workers

Brains decide and judge, so they run on each tool's strongest model. Workers carry out a clear
brief, so they run on the everyday coding model. The orchestrator picks the coder and reviewer by
task size.

| Role | Agent | Type | Claude Code | Codex |
|---|---|---|---|---|
| Orchestrator | your session | Brain | Opus · High | gpt-6.2-astra · High |
| Product manager | `pf-pm` | Brain | Opus · High | gpt-6.2-astra · High |
| Designer | `pf-designer` | Brain | Opus · Medium | gpt-6.2-astra · Medium |
| Architect | `pf-architect` | Brain | Opus · Medium | gpt-6.2-astra · Medium |
| Reviewer | `pf-reviewer` | Brain | Opus · Medium | gpt-6.2-astra · Medium |
| Reviewer, large tasks | `pf-reviewer-deep` | Brain | Opus · High | gpt-6.2-astra · High |
| Coder | `pf-coder` | Worker | Sonnet · Medium | gpt-6.2-sol · Medium |
| Coder, small tasks | `pf-coder-light` | Worker | Sonnet · Low | gpt-6.2-sol · Low |
| QA tester | `pf-qa` | Worker | Sonnet · Medium | gpt-6.2-sol · Medium |
| Release | `pf-release` | Worker | Sonnet · Low | gpt-6.2-sol · Low |

**Why these Codex models.** On public benchmarks (Nov 2026), GPT-6.2 Astra sits between Claude Opus 5.5
and Fable 5.2 on overall intelligence (Artificial Analysis index: Fable 65, Astra 62, Opus 58),
ahead of Opus on agentic and science tasks and behind it on hard coding and computer use; it costs
about twice Opus per token. GPT-6.2 Sol matches Claude Sonnet 5.5 on price ($2 / $10 per million
tokens) and overall score (57 vs 56), a few points behind on terminal coding. Astra therefore takes
the brain roles and Sol the worker roles. GPT-6.1 Terra was considered for QA and dropped: it scores
roughly ten points below Sol on agentic coding.

Reviewers and QA never see the coder's own summary — they check the diff and the running app
independently. Only the orchestrator talks to you and to the agents.

## What you get

```
<your-app>/
├── lib/ …                      the Flutter app (Android, iOS, macOS, Windows)
├── AGENTS.md / CLAUDE.md       project rules, so either tool can keep working on it
├── docs/product/
│   ├── REPORT.md               start here: what to do, what got built, what is blocked
│   ├── RESEARCH.md  PRD.md  DESIGN.md  ARCHITECTURE.md
│   ├── TASKS.md  DECISIONS.md  STATE.md
│   └── qa/<task>/*.png         screenshots from every test
└── release/
    ├── RELEASE.md              per-store checklist
    ├── builds/                 AAB, unsigned iOS and macOS builds
    ├── store/<store>/          listing text and screenshots per store
    └── privacy-policy.md
```

## Requirements

| Need | Why |
|---|---|
| Claude Code and/or Codex, with the models above | runs the skill and the agents |
| Codex only: multi-agent enabled (`/experimental`) | lets the orchestrator spawn agents |
| macOS with Xcode | iOS and macOS builds, iOS Simulator |
| Flutter SDK on `PATH` | the app |
| Android SDK with at least one emulator (AVD) | interactive QA |
| `gh` CLI signed in | creates the private repo under your account |
| A Windows PC, later and optional | Windows builds — Flutter cannot cross-compile them |

The GitHub account, emulator and simulator are detected at the start of each run and written to the
project's `docs/product/IDEA.md`; nothing machine-specific is hard-coded.

## Install

```bash
git clone https://github.com/abid-hasan/product-factory.git
cd product-factory
./install.sh            # installs for every tool it finds (Claude Code, Codex)
```

| Option | Effect |
|---|---|
| `--link` | symlink the skill instead of copying it, so `git pull` updates it |
| `--claude` / `--codex` | install for one tool only |
| `--uninstall` | remove the skill and agents |

What goes where:

| | Claude Code | Codex |
|---|---|---|
| Skill | `~/.claude/skills/product-factory/` | `~/.agents/skills/product-factory/` |
| Agents | `~/.claude/agents/pf-*.md` | `~/.codex/agents/pf-*.toml` |

The agents are generated from one source — `skills/product-factory/roles/team.json` (names, models)
and one `.md` per role (instructions) — so both tools always get identical instructions. After
changing a role or pulling an update, run `./install.sh` again. Existing files that the installer
did not create are kept as `*.bak-<timestamp>`.

## Usage

| | Claude Code | Codex |
|---|---|---|
| Start | `/product-factory A to-do app in Flutter, as good as the best to-do apps.` | `$product-factory A to-do app in Flutter, …` |
| Approve at the checkpoint | `build` | `build` |
| Continue after a stop | `/product-factory resume` | `$product-factory resume` |
| Session model | Opus, effort High | gpt-6.2-astra, effort high |

Before you leave the run alone, at the checkpoint:

- **Claude Code:** permission mode **Bypass permissions**.
- **Codex:** `/permissions` → **Full Access** (or start Codex with
  `--dangerously-bypass-approvals-and-sandbox` in the project folder).
- Keep the computer awake and the session open.

An optional time budget ("finish within 6 hours", "by 14:00") can be given at intake; when 80 % of
it has passed, the team stops starting features and finishes release prep and the report.

## Guardrails

- Works only in an empty folder; never touches an existing project.
- Never uploads to a store, never creates signing keys, certificates or store accounts, never writes
  secrets into the repo.
- Never installs on a physical phone — Android emulator, iOS Simulator and the local Mac only.
- Commit messages and repo text never mention AI or the tools used.
- No test files: the app is tested by the QA agent on emulators and by you.
- Decisions the agents had to make alone are logged in `DECISIONS.md` and listed in the report.
- Stops starting features after three blocked tasks in a row, so release prep and the report always
  get done.

## Known limits

- iOS and macOS QA is a launch smoke test (opens on the right screen, no crash, no broken layout);
  full tap-through testing runs on Android, because the iOS Simulator has no command-line tapping.
- Apple release builds are unsigned; you archive and sign them in Xcode.
- Windows: code and MSIX config are ready; the build runs on a Windows PC.
- One run ships a focused v1 (the PRD's P0 list), not parity with mature products.
- Model names are current as of Dec 2026; update `roles/team.json` when newer models ship.

## Repository layout

```
skills/product-factory/
├── SKILL.md                     orchestrator instructions (tool-neutral)
├── references/
│   ├── runtime-claude.md        how to run in Claude Code
│   ├── runtime-codex.md         how to run in Codex
│   ├── build.md                 Half 2 step by step
│   └── release.md               release and store prep rules
├── roles/                       team.json + one instruction file per role
└── templates/                   IDEA, PRD, DESIGN, TASKS, STATE, DECISIONS, REPORT, RELEASE
docs/USAGE.bn.md                 Bangla usage guide
install.py, install.sh           installer for Claude Code and Codex
```

See [CHANGELOG.md](CHANGELOG.md) for changes.
