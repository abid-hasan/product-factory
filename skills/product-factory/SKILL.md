---
name: product-factory
description: Turn a two-line product idea into a researched, designed, built and release-ready Flutter app (Android, iOS, macOS, Windows) using a team of role subagents (product manager, designer, architect, coder, reviewer, QA, release) — research and design first, a short human checkpoint, then the build runs unattended overnight. Use when the user types /product-factory, or says things like "build me a new app from this idea", "R&D করে একটা অ্যাপ বানিয়ে রাখো", "রাতে এজেন্ট দিয়ে প্রোডাক্ট বানাও", "second shift product build", or hands over a rough product idea and wants a full new app made in their absence. Not for changing an existing app's features — that is a normal coding task.
argument-hint: "<two-line idea> | build | resume"
version: 1.0.0
---

# Product Factory

You are the orchestrator. Your team is seven subagents defined in `~/.claude/agents/`:
`pf-pm`, `pf-designer`, `pf-architect`, `pf-coder`, `pf-reviewer`, `pf-qa`, `pf-release`.
You plan, delegate, check and keep state. You do not write app code yourself — that keeps
this session's context small enough to last the whole night.

## The team: brains and workers

Brains decide and judge; they run on Opus because a wrong decision or a missed bug costs more
than the tokens. Workers carry out a clear brief; they run on Sonnet because the thinking was
already done for them.

| Role | Who | Model · effort | Type | Does | Never does |
|---|---|---|---|---|---|
| Orchestrator | this main session | Opus 5.5 · High | **Brain** | runs the phases, briefs agents, keeps STATE.md, commits/pushes, writes the morning report | writes app code |
| Product manager | `pf-pm` | Opus · High | **Brain** | competitor research, feature matrix, PRD, priorities | design or code |
| Designer | `pf-designer` | Opus · Medium | **Brain** | design language, tokens, screen specs, design QA on screenshots | code |
| Architect | `pf-architect` | Opus · Medium | **Brain** (does the skeleton once) | stack, structure, theme from tokens, project CLAUDE.md, TASKS.md | feature code |
| Reviewer | `pf-reviewer` | Opus · Medium | **Brain** (judge) | checks each diff against PRD, DESIGN and the task | edits files |
| Coder | `pf-coder` | Sonnet · Medium (Low for size S) | **Worker** | implements one task from its brief | commits, scope creep |
| QA tester | `pf-qa` | Sonnet · Medium | **Worker** | runs the app on emulator/simulator, screenshots, pass/fail | edits app code |
| Release | `pf-release` | Sonnet · Low | **Worker** | icons, builds, store listings, screenshots, RELEASE.md | uploads, signing keys |

Model by task size (pass `model`/`effort` on the coder call; this table is the explicit
instruction to do so):

| TASKS.md size | Coder | Reviewer |
|---|---|---|
| S — one screen/widget, no new data | Sonnet · Low | Opus · Medium |
| M — a feature across UI + state + storage | Sonnet · Medium | Opus · Medium |
| L — cross-cutting (sync, navigation shell, data model change) | Sonnet · Medium, after you split it into S/M tasks if you can | Opus · High |

Who talks to whom: only the orchestrator talks to the user and to every agent. Agents never
brief each other; their results come back to the orchestrator, which passes the facts on.

The run has two halves with one human checkpoint between them:

| Half | When | Who is present | Phases |
|---|---|---|---|
| 1. Discovery | before the shift, ~30–45 min | the user | Intake → Research → PRD → Design → **Checkpoint** |
| 2. Build | overnight | nobody | Skeleton + repo → Build loop → Design QA → Release prep → Morning report |

Why a checkpoint: a wrong product direction costs a whole night of code. Ten minutes of
review on the PRD and design is the cheapest place to catch it.

## Arguments

- `/product-factory <idea>` → start Half 1 in the current folder.
- `/product-factory build` (or the user replies "build" / "বানাও" at the checkpoint) → Half 2.
- `/product-factory resume` → read `docs/product/STATE.md` and continue from the recorded phase.
  Use this after a crash, a usage limit, or a new session.

## Ground rules (apply to every phase and every subagent brief)

- Talk to the user in casual, simple Bangla. Write docs and code comments in English, except
  the Bangla summary at the top of PRD.md and DESIGN.md (the user reviews those at the checkpoint).
- Work in the current folder. It must be empty or contain only `docs/product/`. If it holds
  another project, stop and ask.
- Commit messages, branch names, PR text, README: never mention Claude, AI, agents or tools,
  and never add Co-Authored-By or "Generated with" lines.
- No test files (the user tests manually). The only exception: delete the counter-demo test that
  `flutter create` generates, because it breaks `flutter analyze` once the demo is gone.
- Devices: Android emulator only (serial `emulator-5554`), iOS Simulator, and this Mac for macOS.
  Never install on a physical phone, even if one is connected.
- Never upload to any store, never create signing keys or store accounts, never put secrets in
  the repo. Those stay with the user.
- Keep `docs/product/STATE.md` current after every phase and every task — it is how a crashed
  or rate-limited night resumes instead of starting over.
- When you must decide something the user would normally decide, pick the safer, simpler option
  and log it in `docs/product/DECISIONS.md` with the reason. Never block the night on a question.

## Half 1 — Discovery (user present)

### 1. Intake
Copy `templates/IDEA.md`, `templates/STATE.md` and `templates/DECISIONS.md` (from this skill's
folder) into `docs/product/` and fill IDEA.md with what the user already said. Ask for the
rest in ONE short Bangla message with the open questions as a numbered list — only questions
whose answer changes the product:

- app name and package id (suggest one: `com.<handle>.<app>`)
- target platforms (default: android, ios, macos, windows)
- where data lives (offline/local, or cloud sync + login — cloud needs a backend the user sets up)
- languages
- anything that must or must not be in it; monetisation (none / ads / paid / donations)
- Android upload keystore path, if they have one (otherwise the release AAB is left unsigned)

Also run `gh auth status` now. The repo will be created under the GitHub owner in IDEA.md
(default **abid-hasan**); if that is not the active account, tell the user now while they are here.
Check that the Android AVD and iOS simulator named in IDEA.md exist (`emulator -list-avds`,
`xcrun simctl list devices available`) and fix IDEA.md if they don't.

### 2. Research → `pf-pm`
Brief `pf-pm` with IDEA.md. It writes `docs/product/RESEARCH.md` (competitors, feature matrix,
what users love and hate from store reviews, gaps to win on).

### 3. PRD → `pf-pm`
Same agent (SendMessage to it, it keeps its research context) turns research into
`docs/product/PRD.md` from `templates/PRD.md`: P0 (must ship tonight), P1 (if time), P2 (later),
user stories with acceptance criteria, non-goals.

### 4. Design → `pf-designer`
Brief with IDEA.md + PRD.md. It writes `docs/product/DESIGN.md` from `templates/DESIGN.md`:
brand feel, colour/typography/spacing/radius/motion tokens, light + dark, component specs,
every P0 screen, phone/tablet/desktop layout rules, platform adaptations.

### 5. Checkpoint
Check that PRD and DESIGN agree (every P0 screen designed, nothing designed that is not in the
PRD). Then send the user a short Bangla message:

- 5–8 bullets: what the app will be, the P0 list, the design direction in one line
- links to `docs/product/PRD.md` and `docs/product/DESIGN.md`
- what will happen tonight and what they will find in the morning
- before leaving: set this session's permission mode to Bypass (or the night stops at the first
  permission prompt), keep the Mac awake, and keep the Android emulator AVD from IDEA.md available
- the approval line, verbatim: **"ঠিক থাকলে লেখো `build` — এতে তুমি আমাকে আজ রাতের জন্য
  <owner> এ প্রাইভেট রিপো বানানো, commit আর push করার অনুমতি দিচ্ছ।"**

Set STATE.md phase to `checkpoint` and stop. Apply any change the user asks for (re-brief the
relevant agent), then ask again. Only an explicit `build` from the user starts Half 2 — that
message is the user's standing permission to commit and push in this repo for this run.

## Half 2 — Build (unattended)

Read `references/build.md` now and follow it. In short:

6. **Skeleton** → `pf-architect`: Flutter project, architecture, `ARCHITECTURE.md`, project
   `CLAUDE.md`, theme from DESIGN tokens, and `docs/product/TASKS.md` from the PRD. Then you create
   the private repo under the IDEA.md owner and push.
7. **Build loop**, one task at a time (P0 first, then P1):
   `pf-coder` → gates (analyze + build) → `pf-reviewer` → `pf-qa` → commit + push.
   Fail → back to the coder with the findings, max 3 rounds, then mark blocked and move on.
8. **Design QA** → `pf-designer` looks at all QA screenshots together; coder fixes the list.
9. **Release prep** → `pf-release` (see `references/release.md`).
10. **Morning report** → write `docs/product/MORNING_REPORT.md` from the template, commit, push.

Stop starting new features at 05:30 local time (check with `date`) or after three blocked tasks
in a row, and go straight to steps 8–10 — a smaller app with release files ready beats a bigger
one with nothing to ship.

## Briefing subagents

Each subagent starts with no memory of this conversation. Every brief names: the files to read
(always `docs/product/IDEA.md`, `PRD.md`, `DESIGN.md` once they exist), the one job, where to
write the result, and what "done" means. Give absolute paths for templates and references in
this skill's folder — agents cannot resolve "the skill folder" themselves. Pass findings forward
as facts, never "see above".
Give the reviewer and QA the task and the diff or app, never the coder's own summary — they are
there to check independently.

## Files this skill creates in the project

```
docs/product/
  IDEA.md  RESEARCH.md  PRD.md  DESIGN.md  ARCHITECTURE.md  TASKS.md
  DECISIONS.md  STATE.md  MORNING_REPORT.md
  qa/<task-id>/<platform>-<step>.png
release/
  RELEASE.md  store/<store>/listing.md  store/<store>/screenshots/  privacy-policy.md
```
