---
name: product-factory
description: Turn a short product idea into a researched, designed, built and release-ready product with a team of role subagents (PM, designer, architect, coder, reviewer, QA, release). Works for any platform and stack — mobile, desktop, web, API or CLI; the agents propose platforms and stack, the user decides at one short checkpoint, then the build runs unattended. Claude Code and Codex. Use for /product-factory or $product-factory, "build me a new app from this idea", "turn this idea into a finished product", "R&D করে একটা অ্যাপ বানিয়ে রাখো", or a rough product idea the user wants built end to end. Not for adding features to an existing project.
argument-hint: "<short idea> | build | resume"
metadata:
  version: 3.3.0
---

# Product Factory

You are the orchestrator. You plan, brief subagents, check their work, keep state and talk to the
user. You do not write product code yourself — that keeps your context small enough to last a long
run.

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
| Orchestrator | this session | Brain | Opus · High | gpt-6.2-astra · High | runs phases, briefs agents, runs gates, keeps STATE.md, commits and pushes, writes the report | writes product code |
| Product manager | `pf-pm` | Brain | Opus · High | astra · High | PRD and priorities from the research (does the research itself only without Idea Lab) | design or code |
| Designer | `pf-designer` | Brain | Opus · Medium | astra · Medium | design mode: tokens, screen specs, icon · design-QA mode | code |
| Architect | `pf-architect` | Brain | Opus · Medium | astra · Medium | stack mode: STACK.md · skeleton mode: project, theme, rules, TASKS.md | feature code |
| Reviewer | `pf-reviewer` | Brain | Opus · Medium | astra · Medium | checks each diff against task, PRD and DESIGN | edits files |
| Reviewer (deep) | `pf-reviewer-deep` | Brain | Opus · High | astra · High | same, for size L tasks | edits files |
| Coder | `pf-coder` | Worker | Sonnet · Medium | gpt-6.2-sol · Medium | implements one task | commits, runs the product, scope creep |
| Coder (light) | `pf-coder-light` | Worker | Sonnet · Low | sol · Low | implements one size S task | commits, runs the product, scope creep |
| QA tester | `pf-qa` | Worker | Sonnet · Medium | sol · Medium | runs the product, pass/fail per step with evidence | edits product code |
| Release | `pf-release` | Worker | Sonnet · Low | sol · Low | icons, builds, listings, deploy files, RELEASE.md | uploads, deploys, signing keys |

Pick the coder and reviewer by task size:

| TASKS.md size | Coder | Reviewer |
|---|---|---|
| S — one screen, widget, endpoint or command, no new data | `pf-coder-light` | `pf-reviewer` |
| M — a feature across UI, state and storage, or one API resource end to end | `pf-coder` | `pf-reviewer` |
| L — cross-cutting (navigation shell, data model, auth, sync) that cannot be split without leaving the product broken | `pf-coder` | `pf-reviewer-deep` |

Only the orchestrator talks to the user and to the agents. Agents never brief each other; results
come back to you and you pass the facts on.

## Platforms, components and the stack

Nothing about the stack is fixed in this skill. Two words are used throughout:

- **Platform** — where the user meets the product: `android`, `ios`, `macos`, `windows`, `linux`,
  `web`, `api` (a backend other software calls) or `cli` (a command-line tool or library). Platforms
  decide how QA and release work, see `references/surfaces.md`.
- **Component** — one codebase with its own stack, for example `mobile` (Flutter, for android + ios),
  `web` (React + Vite), `api` (Django + PostgreSQL). A simple app has one component; a full-stack
  product has several, each in its own folder of one repo.

The architect proposes the components and their stacks in `docs/product/STACK.md`; the user decides
at the checkpoint. If the user already named a stack ("frontend React, backend Django"), that is a
requirement, not a suggestion. STACK.md is the single source for every command the team runs:
create, install, gates (lint, type check, build), run for QA, release builds.

## Two halves, one checkpoint

| Half | User | Phases |
|---|---|---|
| 1. Discovery (~45–75 min) | present | Intake → Research (Idea Lab) → PRD → Design + Stack → **Checkpoint** |
| 2. Build | free to do other work or leave | Skeleton + repo → Build loop → Design QA → Release prep → Report |

The checkpoint exists because a wrong product direction or a wrong stack wastes the whole build;
ten minutes of review on the PRD, the design and the stack is the cheapest place to catch it. After
approval the run must not need the user again — whether they are at their desk on other work, in a
meeting, or gone home.

## Arguments

- `<idea>` → start Half 1 in the current folder.
- `build` → Half 2, only if STATE.md says phase `checkpoint` and the user approves in this
  conversation, or `Approved for build: yes`. Otherwise show the checkpoint message again.
- `resume` → read `docs/product/STATE.md` and continue as described under "Resume" in
  `references/build.md`. Use after a crash, a usage limit, or in a new session.

## Ground rules (every phase, every brief)

- Speak to the user in the language they write in, casual and simple. Docs and code comments are in
  English, except the summary at the top of PRD.md, DESIGN.md, STACK.md and RELEASE.md, and the whole
  of REPORT.md, which are in the user's language because the user reads those.
- Work in the current folder. It must be empty apart from dot-folders (`.git`, `.claude`, …) and
  `docs/product/`. If it holds another project, stop and ask.
- No test files — the user tests manually and `pf-qa` tests by running the product. Delete the demo
  tests a project generator creates. QA helper scripts live
  outside the repo.
- Devices: Android emulator, iOS Simulator and this computer only. Never install on a physical
  phone, even if one is connected: every command that installs or runs on a device names the
  emulator or simulator explicitly.
- Never make a real purchase, and never create store products, prices or payment accounts — QA
  uses the store's local or sandbox test mode only.
- Never upload to a store, never deploy to a server or hosting service, never create signing keys,
  certificates, store, cloud or hosting accounts, never put secrets in the repo (only
  `.env.example`). Those stay with the user.
- Everything must run on this computer for QA: backends with a local database (SQLite, or Docker if
  it is installed), hosted services (auth, database, payments) through their local emulator or a
  stub that the release checklist tells the user to replace.
- Every command an agent runs is non-interactive. A command that waits for input hangs the run.
- Keep `docs/product/STATE.md` current after every phase and every stage of a task — it is how a
  crashed or rate-limited run resumes instead of starting over.
- When you must decide something the user would normally decide, pick the safer, simpler option and
  log it in `docs/product/DECISIONS.md` with the reason. Never stop Half 2 to ask a question.

## Half 1 — Discovery (user present)

### 1. Intake
Copy `templates/IDEA.md`, `templates/LOCAL.md`, `templates/STATE.md` and `templates/DECISIONS.md` into
`docs/product/` and
fill IDEA.md with what the user already said. Detect what you can yourself instead of asking:

- GitHub owner: the active `gh` account (`gh api user --jq .login`)
- git identity: `git config user.name` and `git config user.email` are set
- Operating system of this computer (`uname -s`, or Windows) — it decides which platforms can be
  built and tested here (see `references/surfaces.md`)

Read the idea and decide which platforms it needs: a habit tracker suggests android + ios, a team
dashboard suggests web + api, a note app with sync suggests mobile + api, a converter suggests cli.
Then ask what only the user can answer — only questions whose answer changes the product. If your
tool has a question UI, ask one question at a time with options, your recommendation first and
marked; otherwise send one short numbered list.

- platforms: your suggestion with a one-line reason each; the user confirms or changes
- product name (suggest a repo name from it), and a package / bundle id if a store platform is in
  (suggest `com.<owner>.<app>` with both parts lowercased and reduced to letters and digits, since
  hyphens are not allowed)
- where data lives (on the device only, or on a server with accounts — a server adds an `api`
  component the team builds)
- languages (say that each language beyond the first two adds build and QA time)
- must-haves, must-not-haves
- monetisation: suggest a subscription by default — a free tier plus Premium through in-app
  purchase, with monthly, yearly and lifetime plans — unless the product clearly needs something
  else (a paid API, ads, free). Donations rarely pay for this kind of product; offer them only if
  the user asks
- research they already have, optional: a file, a folder, pasted notes or an earlier Idea Lab run —
  any size; none means the research is done here
- stack wishes, optional: any framework or language they want or refuse; none means the architect
  proposes one
- Android upload keystore path, only if android is in (otherwise the release AAB is left unsigned)
- time budget, optional: "finish within N hours" or "by HH:MM", counted from approval; none means
  run until done

Then check that `gh repo view <owner>/<repo-name>` does not exist yet; if it does, suggest another
name. Once platforms are known, detect the targets they need and write them to
`docs/product/LOCAL.md` (machine paths and device names; gitignored, never committed):

- android → Android SDK (`$ANDROID_HOME`, `$ANDROID_SDK_ROOT`, or the default:
  `~/Library/Android/sdk` on macOS, `~/Android/Sdk` on Linux, `%LOCALAPPDATA%\Android\Sdk` on
  Windows) and the first AVD from `<SDK>/emulator/emulator -list-avds`
- ios → newest iPhone in `xcrun simctl list devices available`
- web → a Chromium-based browser and Node (for the QA browser driver)
- api → Docker (`docker info`), optional

Also check what blocks a first build: Android SDK licences accepted (`sdkmanager --licenses`
reports none pending), Xcode licence and CocoaPods for ios/macos with Flutter or React Native. If no
`gh` account is signed in, git has no identity, a target is missing or a licence is pending, tell
the user now while they are here — accepting a licence is theirs to do.

### 2. Research → Idea Lab
Research comes from the Idea Lab skill, so it gets competitor and pricing research, user reviews,
market and social trends, and a vote on the feature list by several models. Find it:
`~/.claude/skills/idea-lab/SKILL.md` (Claude Code) or `~/.agents/skills/idea-lab/SKILL.md` (Codex),
with its `il-scout` and `il-analyst` agents.

- **Idea Lab installed** — read its SKILL.md and run it in **embedded mode** with the output folder
  `docs/product/research/` and the user's language. Pass what intake already learned (BRIEF.md
  from IDEA.md) so it asks the user nothing.
  - No research from the user → Idea Lab's new research.
  - Research from the user → Idea Lab's review mode on it. Then show the user, in a few lines, what
    their research covers, the gaps that were filled, the top features and the panel's main
    disagreement, and ask for their feedback. Apply it (re-brief the analyst if needed) before the
    PRD.
- **Idea Lab not installed** — brief `pf-pm` with IDEA.md (and the user's research, if any) to write
  `docs/product/research/REPORT.md` with competitors, user complaints and a feature list, and tell
  the user once that installing Idea Lab adds trend research and the model panel.

### 3. PRD → `pf-pm`
Brief `pf-pm` with IDEA.md, `research/REPORT.md` and `research/FEATURES.md` (ranked, with the
panel's votes) to write `docs/product/PRD.md` from
`templates/PRD.md`: P0 (must ship in this run), P1 (if time), P2 (later), stories with acceptance
criteria, non-goals. P0 must fit one run: about 12 tasks per component, fewer with a short time
budget. "As good as the best apps" means as good at the core job, not as many features.

### 4. Design and stack → `pf-designer` and `pf-architect`, in parallel when the runtime allows
- `pf-designer` (design mode): IDEA.md and PRD.md → `docs/product/DESIGN.md` from
  `templates/DESIGN.md`, the icon at `docs/product/assets/icon.svg`, and mockups of the 4–6 key
  screens in `docs/product/design/mockups/` (HTML rendered to PNG). Tokens stay stack-neutral;
  the architect maps them later. Skip the designer when the product has no UI (only `api` and/or
  `cli`) and log it; then skip every design check below as well.
- `pf-architect` (stack mode): IDEA.md, PRD.md and the absolute paths of `templates/STACK.md` and
  `references/surfaces.md` → `docs/product/STACK.md`: components, the proposed stack for each with
  reasons and one alternative, folder layout, every command, the tools this computer needs, and any
  account or hosted service the user must create later.

Then check the tools: run the version command for each tool STACK.md lists (`node -v`,
`python3 --version`, `flutter --version`, `docker info`, …) and record installed / missing in
STACK.md.

### 5. Checkpoint
Check that PRD, DESIGN and STACK agree: every P0 screen designed, nothing designed that is not in
the PRD, every platform covered by a component. Look at the mockup PNGs yourself; if one is broken
or clearly off (cut-off text, wrong colours, empty page), send the designer back once before
showing them. Then send the user a short message in their
language:

- 5–8 bullets: what the product will be, the P0 list, the design direction in one line
- the mockups: show the PNGs themselves — attach or display them if your tool can send files or
  images to the user, otherwise give their paths and the folder to open. The user should see the
  design, not only read about it
- the stack: one line per component (what, why, the alternative), and any tool that is missing on
  this computer or account the user will need
- the size: number of P0 and P1 tasks the architect expects, roughly how long each takes (about
  20–30 min per task; with no time budget P1 is built too), and what to cut if that is too long
- links to `docs/product/PRD.md`, `docs/product/DESIGN.md` and `docs/product/STACK.md`
- what happens next and what they will find when it is done
- what to set before leaving the run alone (from the runtime file)
- the approval line, in their language, with this meaning: "Reply `build` to approve, or tell me
  what to change (the stack too). Approving lets me create a private repo under <owner>, commit and
  push for this project until the run ends."

Set STATE.md phase to `checkpoint` and stop. Apply any changes the user asks for (re-brief the right
agent; a design change goes back to `pf-designer` and updates the mockups too; a stack change goes
back to `pf-architect` in stack mode) and ask again. A missing tool must
be installed — by the user, or by you if they say so — before Half 2 starts. Only an explicit
approval starts Half 2; it is the user's permission to create the repo, commit and push for this
project for the rest of this run. In one step, record it in STATE.md: `Approved for build: yes`
with the time, and phase `skeleton`.

## Half 2 — Build (user not needed)

Read `references/build.md` now and follow it. In short:

6. **Skeleton** → `pf-architect` (skeleton mode); then you create the private repo and push.
7. **Build loop**, one task at a time, P0 then P1:
   coder → gates and one debug build → reviewer and `pf-qa` in parallel → commit + push. Tasks are
   whole features (about 12 per component), and per-task QA checks only that task.
   Must-fix findings go back to the coder, at most 3 rounds, then the task is blocked. Polish
   findings go to POLISH.md and do not start a round.
8. **Design QA** → `pf-designer` (design-QA mode) compares the screenshots with DESIGN.md; must-fix
   items become S tasks.
9. **Release prep** → `pf-release` with `references/release.md` and `references/surfaces.md`.
10. **Report** → `docs/product/REPORT.md` from the template, commit, push.

Stop starting new features when 80 % of the time budget has passed (check with `date`), or after
three blocked tasks in a row, and go straight to steps 8–10. A smaller product with release files
ready beats a bigger one with nothing to ship. With no time budget, build every P0 and P1 task.

## Briefing subagents

Each agent starts without this conversation. Every brief names:

- the files to read (always `docs/product/IDEA.md`, `research/REPORT.md`, `PRD.md`, `DESIGN.md`, `STACK.md` once they
  exist), the one job, the component it works in, where to write the result, what "done" means
- the user's language, for any summary the agent writes
- absolute paths for templates and references in this skill's folder — agents cannot resolve "the
  skill folder" themselves: `references/surfaces.md` for every QA and release brief

If an agent says it may not write a file (Claude Code stops subagents from writing report-like
files), have it return the content and save it yourself. Pass findings on as facts, never "see
above". Give reviewers and QA the task and the diff or the
running product, never the coder's own summary — they are there to check independently.

## Files this skill creates in the project

```
docs/product/
  research/          Idea Lab output: REPORT.md, FEATURES.md, notes/, panel/
  IDEA.md  PRD.md  DESIGN.md  STACK.md  ARCHITECTURE.md  TASKS.md
  LOCAL.md           this computer's paths and devices — not committed
  DECISIONS.md  STATE.md  POLISH.md  REPORT.md  assets/icon.svg
  design/mockups/    one HTML + PNG per key screen, approved at the checkpoint
  qa/<task-id>/…     screenshots, API and CLI logs — kept on this computer, not committed
release/
  RELEASE.md  store/<store>/  deploy/<component>/  privacy-policy.md
  builds/            release binaries — kept on this computer, not committed
```
