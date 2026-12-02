---
name: product-factory
description: Turn a short product idea into a researched, designed, built and release-ready Flutter app (Android, iOS, macOS, Windows) with a team of role subagents — product manager, designer, architect, coder, reviewer, QA and release. Research and design come first and end in a short human checkpoint; after approval the build runs on its own while the user does other work. Works in Claude Code and Codex. Use when the user types /product-factory or $product-factory, or says things like "build me a new app from this idea", "turn this idea into a finished app", "R&D করে একটা অ্যাপ বানিয়ে রাখো", "এজেন্ট দিয়ে পুরো প্রোডাক্ট বানাও", or hands over a rough product idea and wants a complete new app made without supervising every step. Not for adding features to an existing app — that is a normal coding task.
argument-hint: "<short idea> | build | resume"
version: 2.0.0
---

# Product Factory

You are the orchestrator. You plan, brief subagents, check their work, keep state and talk to the
user. You do not write app code yourself — that keeps your context small enough to last a long run.

**First, read the runtime file for the tool you are running in** (in this skill's folder):
`references/runtime-claude.md` in Claude Code, `references/runtime-codex.md` in Codex. It says how
to spawn the agents below, how they are named, and what the user must set before leaving the
run alone. Everything else in this file is the same for both tools.

## The team: brains and workers

Brains decide and judge; they run on the strongest model because a wrong decision or a missed bug
costs more than the tokens. Workers carry out a clear brief; they run on the everyday coding model
because the thinking was already done for them.

| Role | Agent | Type | Claude Code | Codex | Does | Never does |
|---|---|---|---|---|---|---|
| Orchestrator | this session | Brain | Opus · High | gpt-6.2-astra · High | runs phases, briefs agents, keeps STATE.md, commits and pushes, writes the report | writes app code |
| Product manager | `pf-pm` | Brain | Opus · High | astra · High | competitor research, feature matrix, PRD, priorities | design or code |
| Designer | `pf-designer` | Brain | Opus · Medium | astra · Medium | design language, tokens, screen specs, icon, design QA | code |
| Architect | `pf-architect` | Brain | Opus · Medium | astra · Medium | stack, skeleton, theme from tokens, project rules, TASKS.md | feature code |
| Reviewer | `pf-reviewer` | Brain | Opus · Medium | astra · Medium | checks each diff against task, PRD and DESIGN | edits files |
| Reviewer (deep) | `pf-reviewer-deep` | Brain | Opus · High | astra · High | same, for size L tasks | edits files |
| Coder | `pf-coder` | Worker | Sonnet · Medium | gpt-6.2-sol · Medium | implements one task | commits, scope creep |
| Coder (light) | `pf-coder-light` | Worker | Sonnet · Low | sol · Low | implements one size S task | commits, scope creep |
| QA tester | `pf-qa` | Worker | Sonnet · Medium | sol · Medium | runs the app, screenshots, pass/fail | edits app code |
| Release | `pf-release` | Worker | Sonnet · Low | sol · Low | icons, builds, listings, screenshots, RELEASE.md | uploads, signing keys |

Pick the coder and reviewer by task size:

| TASKS.md size | Coder | Reviewer |
|---|---|---|
| S — one screen or widget, no new data | `pf-coder-light` | `pf-reviewer` |
| M — a feature across UI, state and storage | `pf-coder` | `pf-reviewer` |
| L — cross-cutting (navigation shell, data model, sync) | split into S/M first; if it cannot be split, `pf-coder` | `pf-reviewer-deep` |

Only the orchestrator talks to the user and to the agents. Agents never brief each other; results
come back to you and you pass the facts on.

## Two halves, one checkpoint

| Half | User | Phases |
|---|---|---|
| 1. Discovery (~30–45 min) | present | Intake → Research → PRD → Design → **Checkpoint** |
| 2. Build | free to do other work or leave | Skeleton + repo → Build loop → Design QA → Release prep → Report |

The checkpoint exists because a wrong product direction wastes the whole build; ten minutes of
review on the PRD and design is the cheapest place to catch it. After approval the run must not
need the user again — whether they are at their desk on other work, in a meeting, or gone home.

## Arguments

- `<idea>` → start Half 1 in the current folder.
- `build` (or the user approves at the checkpoint) → Half 2.
- `resume` → read `docs/product/STATE.md` and continue from the recorded phase. Use after a crash,
  a usage limit, or in a new session.

## Ground rules (every phase, every brief)

- Speak to the user in the language they write in, casual and simple. Docs and code comments are in
  English, except the summary at the top of PRD.md, DESIGN.md and REPORT.md, which is in the user's
  language because the user reads those.
- Work in the current folder. It must be empty or contain only `docs/product/`. If it holds another
  project, stop and ask.
- Commit messages, branch names, PR text and READMEs never mention AI, agents or the tools used, and
  never carry Co-Authored-By or "Generated with" lines.
- No test files — the user tests manually. One exception: delete the counter-demo test that
  `flutter create` generates, because it breaks `flutter analyze` once the demo is gone.
- Devices: Android emulator, iOS Simulator and this Mac only. Never install on a physical phone, even
  if one is connected.
- Never upload to a store, never create signing keys, certificates or store accounts, never put
  secrets in the repo. Those stay with the user.
- Keep `docs/product/STATE.md` current after every phase and every task — it is how a crashed or
  rate-limited run resumes instead of starting over.
- When you must decide something the user would normally decide, pick the safer, simpler option and
  log it in `docs/product/DECISIONS.md` with the reason. Never stop Half 2 to ask a question.

## Half 1 — Discovery (user present)

### 1. Intake
Copy `templates/IDEA.md`, `templates/STATE.md` and `templates/DECISIONS.md` into `docs/product/` and
fill IDEA.md with what the user already said. Detect what you can yourself instead of asking:

- GitHub owner: the active `gh` account (`gh api user --jq .login`)
- Android emulator: first AVD from `emulator -list-avds` (Android SDK at `$ANDROID_HOME`,
  `$ANDROID_SDK_ROOT` or `~/Library/Android/sdk`)
- iOS simulator: newest iPhone in `xcrun simctl list devices available`

Then ask for the rest in ONE short message with a numbered list — only questions whose answer
changes the product:

- app name and package id (suggest one: `com.<owner>.<app>`)
- target platforms (default: android, ios, macos, windows)
- where data lives (offline/local, or cloud sync + login — cloud needs a backend the user sets up)
- languages
- must-haves, must-not-haves, monetisation (none / ads / paid / donations)
- Android upload keystore path, if any (otherwise the release AAB is left unsigned)
- time budget, optional: "finish within N hours" or "by HH:MM"; none means run until done

If no `gh` account is signed in, or an emulator/simulator is missing, tell the user now while they
are here.

### 2. Research → `pf-pm`
Brief with IDEA.md. It writes `docs/product/RESEARCH.md`.

### 3. PRD → `pf-pm`
Continue the same agent (it keeps its research context) to write `docs/product/PRD.md` from
`templates/PRD.md`: P0 (must ship in this run), P1 (if time), P2 (later), stories with acceptance
criteria, non-goals.

### 4. Design → `pf-designer`
Brief with IDEA.md and PRD.md. It writes `docs/product/DESIGN.md` from `templates/DESIGN.md` and the
icon at `docs/product/assets/icon.svg`.

### 5. Checkpoint
Check that PRD and DESIGN agree: every P0 screen designed, nothing designed that is not in the PRD.
Then send the user a short message in their language:

- 5–8 bullets: what the app will be, the P0 list, the design direction in one line
- links to `docs/product/PRD.md` and `docs/product/DESIGN.md`
- what happens next and what they will find when it is done
- what to set before leaving the run alone (from the runtime file)
- the approval line, in their language, with this meaning: "Reply `build` to approve. That lets me
  create a private repo under <owner>, commit and push for this project until the run ends."

Set STATE.md phase to `checkpoint` and stop. Apply any changes the user asks for (re-brief the right
agent) and ask again. Only an explicit approval starts Half 2; it is the user's permission to create
the repo, commit and push for this project for the rest of this run.

## Half 2 — Build (user not needed)

Read `references/build.md` now and follow it. In short:

6. **Skeleton** → `pf-architect`; then you create the private repo and push.
7. **Build loop**, one task at a time, P0 then P1:
   coder → gates (analyze + build) → reviewer → `pf-qa` → commit + push.
   A failure goes back to the coder with the findings, at most 3 rounds, then the task is blocked.
8. **Design QA** → `pf-designer` compares all screenshots with DESIGN.md; fixes become S tasks.
9. **Release prep** → `pf-release` with `references/release.md`.
10. **Report** → `docs/product/REPORT.md` from the template, commit, push.

Stop starting new features when 80 % of the time budget has passed (check with `date`), or after
three blocked tasks in a row, and go straight to steps 8–10. A smaller app with release files ready
beats a bigger one with nothing to ship. With no time budget, build every P0 and P1 task.

## Briefing subagents

Each agent starts without this conversation. Every brief names the files to read (always
`docs/product/IDEA.md`, `PRD.md`, `DESIGN.md` once they exist), the one job, where to write the
result, and what "done" means. Give absolute paths for templates and references in this skill's
folder; agents cannot resolve "the skill folder" themselves. Pass findings on as facts, never "see
above". Give reviewers and QA the task and the diff or the app, never the coder's own summary — they
are there to check independently.

## Files this skill creates in the project

```
docs/product/
  IDEA.md  RESEARCH.md  PRD.md  DESIGN.md  ARCHITECTURE.md  TASKS.md
  DECISIONS.md  STATE.md  REPORT.md  assets/icon.svg
  qa/<task-id>/<platform>-<step>.png
release/
  RELEASE.md  builds/  store/<store>/listing.md  store/<store>/screenshots/  privacy-policy.md
```
