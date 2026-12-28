# Product Factory

**From a short idea to a researched, designed, built and release-ready product — any platform, any stack — while you do something else.**

Product Factory is an agent skill for **Claude Code**, **Codex** and **Antigravity**, plus a team of
nine role agents that can run on Claude, GPT and Gemini models at the same time.
You describe a product in a line or two. The agents suggest where it should run (phone, desktop,
web, a backend or the command line) and which stack to build it in — a single Flutter app, or a React front end with a
Django back end, or whatever fits. A product manager researches the market, a designer defines the
design language and builds a clickable prototype of the key screens, an architect proposes the stack, and you
approve all three in about ten minutes — using the prototype, not just reading about it.
Then the team builds, reviews, tests and packages it on its own — whether you go back to other work,
into a meeting, or home. When it finishes you get a working product, store and deploy files, and a
report that says exactly what is left for you to do.

## Quick start

```bash
git clone https://github.com/abid-hasan/product-factory.git && cd product-factory && ./install.sh
```

Then open Claude Code (Fable), Codex (gpt-6.2-astra) or Antigravity (Gemini 4 Neon XHigh) in a new,
empty folder and type your idea:

```
/product-factory A habit tracker for students.        # in Codex: $product-factory …
```

Read [Safety](#safety--read-before-the-first-run) before the first run.
বাংলায় সহজ ব্যবহার-নির্দেশিকা: [docs/USAGE.bn.md](docs/USAGE.bn.md)

---

## How it works

Yellow boxes are where you come in; blue boxes are done by the agents.

```mermaid
flowchart LR
    idea(["You:<br/>idea"]) --> pm["PM:<br/>research"]
    pm --> design["Designer, architect:<br/>design, stack"]
    design --> ok(["You:<br/>approve"])
    ok --> team["Team: build,<br/>review, test"]
    team --> done(["You get: app,<br/>store files, report"])
    done ~~~ space[" "]
    %% "space" keeps the last box clear of GitHub's zoom buttons

    classDef you fill:#fff4c2,stroke:#b7791f,color:#1a202c
    classDef team fill:#e3efff,stroke:#2b6cb0,color:#1a202c
    class idea,ok,done you
    class pm,design,team team
    classDef ghost fill:none,stroke:none
    class space ghost
```

You approve before anything is built: a wrong direction or a wrong stack would waste the whole
build, and ten minutes on the plan, design and stack is the cheapest place to catch it. After that
you are not needed.

The checkpoint is optional. At the start you are asked whether to keep it; say "no checkpoint" (or
put it in your first message) and you approve the whole run up front — research, mockups, stack,
build and release prep then run in one go, and the summary you would have seen is saved in
`docs/product/CHECKPOINT.md`.

## Research, built in

Research is part of Product Factory: it carries the [Idea Lab](https://github.com/abid-hasan/idea-lab)
process inside (`skills/product-factory/research/`), so nothing else needs to be installed. Scouts
research competitors and prices, user reviews and market and social trends; an analyst ranks the
features; then several models from different companies vote on the list. Start with only an idea and
the full research runs; start with research you already have and it is reviewed, gaps are filled,
and you give feedback before the PRD is written. If you also install Idea Lab and it is newer than
the built-in copy, the newer one is used.

## Platforms and stacks

Nothing is tied to one framework. At the start the agents read your idea, suggest the platforms,
and you confirm them. After the PRD the architect writes `STACK.md`: the parts of the product (for
example a phone app and an API, or a web app and an API), the stack for each with the reason and the
alternative it beat, and every command the team will use. A stack you name yourself is a
requirement, not a suggestion. You approve or change it at the checkpoint.

Testing and release follow the platform, not the framework:

| Platform | Tested by | Release output |
|---|---|---|
| Android | tapping through the app on the emulator (adb) | AAB + Play listing |
| iOS, macOS | launch smoke test (Simulator, this Mac) | unsigned build + App Store listing |
| Windows, Linux | launch smoke test, on that OS only | installer config, or build on that OS |
| Web | clicking through pages in a real browser (Playwright) | production build + hosting checklist |
| API | real HTTP requests against a local server | Dockerfile, compose, env list, deploy checklist |
| CLI | running commands on sample input | package or binaries + install notes |

Everything runs on your computer during the build: backends use a local database, hosted services
(payments, push, sign-in) run through a local emulator or a stub that the checklist tells you to
replace.

## Models: a cross-company plan you confirm

At the start, Product Factory checks which models this computer can run — the tools installed
(`claude`, `codex`, `agy`) and what your accounts include — and drafts a model plan:

- **Orchestrator:** the strongest model of the tool you started in — Claude Fable 5.2 in Claude
  Code, GPT-6.2 Astra in Codex, Gemini 4 Neon (XHigh) in Antigravity.
- **Every other role:** the best available model for that job from any company, using public
  benchmarks (intelligence index for planning and review, agentic coding for coders, tool use for
  QA, price for routine work). Near-equal models go to another company than the orchestrator, so
  the work is spread over your subscriptions.
- **Two rules:** reviewers never share a company with the coder (a different model catches different
  mistakes), and not every role comes from one company.

You see the table — role, model, company, why — and confirm it or change any role. It is saved in
the project (`docs/product/MODELS.md`) and, if you like, remembered for next time.

Example, Claude Code with Claude, Codex and a Gemini plan installed:

| Role | Model | Company |
|---|---|---|
| Orchestrator | Claude Fable 5.2 | Anthropic |
| Product manager, designer, architect | Gemini 4 Neon (XHigh) | Google |
| Coder | Gemini 4 Neon (High) | Google |
| Coder, small tasks | GPT-6.2 Sol | OpenAI |
| Reviewer, deep reviewer | GPT-6.2 Astra | OpenAI |
| QA tester | Gemini 4 Neon (Medium) | Google |
| Release | GPT-6.1 Terra | OpenAI |

Roles on the session's own company run as normal subagents. Roles on another company's model run
through `tools/worker.py`, which starts that company's command-line tool in the project folder with
the role's instructions, and continues the same conversation for fix rounds instead of starting
over. If a model's quota runs out, that role falls back to the session's own models and the report
says so. The benchmark numbers live in `skills/product-factory/tools/catalog.json`; the reasoning
behind them is in [docs/MODELS.md](docs/MODELS.md).

Reviewers and QA never see the coder's own summary — they check the diff and the running app
independently. Only the orchestrator talks to you and to the agents.

## What you get

```
<your-product>/
├── …                           the code: one app at the root, or apps/web + apps/api and so on
├── AGENTS.md / CLAUDE.md       project rules, so either tool can keep working on it
├── docs/product/
│   ├── REPORT.md               start here: what to do, what got built, what is blocked
│   ├── research/               REPORT.md, FEATURES.md, notes, panel votes
│   ├── PRD.md  DESIGN.md  STACK.md  ARCHITECTURE.md  POLISH.md
│   ├── design/mockups/         index.html, a clickable prototype, + a PNG per screen
│   ├── TASKS.md  DECISIONS.md  STATE.md
│   └── qa/<task>/              screenshots and API request logs from every test
└── release/
    ├── RELEASE.md              per-store and per-server checklist
    ├── builds/                 app builds (AAB, unsigned iOS and macOS, …)
    ├── store/<store>/          listing text and screenshots per store
    ├── deploy/<component>/     web build, Dockerfile, compose, env list
    └── privacy-policy.md
```

## Requirements

| Need | Why |
|---|---|
| Claude Code, Codex and/or Antigravity (`agy`), signed in | runs the skill; every tool you have adds models to the plan |
| Codex only: multi-agent enabled (`/experimental`) | lets the orchestrator spawn agents |
| `gh` CLI signed in | creates the private repo under your account |
| The toolchain of the chosen stack (Flutter, Node, Python, …) | listed in `STACK.md`; anything missing is named at the checkpoint |
| Android SDK with at least one emulator (AVD) | Android QA, when Android is a platform |
| Google Chrome or Chromium | renders the design mockups; with Node, web QA |
| Docker, optional | a real database and the container build for an API |
| macOS with Xcode | iOS and macOS builds and QA |
| A Windows or Linux computer, later and optional | Windows or Linux builds |

The GitHub account, this computer's OS, emulator, simulator, browser and Docker are detected at the
start of each run and written to the project's `docs/product/IDEA.md`; nothing machine-specific is
hard-coded.

## Safety — read before the first run

Once you approve the plan, the agents work without asking: they run shell commands, install
packages, start emulators and local servers, create a private GitHub repo and push to it. That is
why the run needs Bypass permissions (Claude Code) or Full Access (Codex).

- Start it in a new, empty folder — never in a folder with other projects, secrets or `.env` files.
- Use a GitHub account (`gh auth status`) where creating a private repo is fine; the run never
  touches other repos.
- For more isolation, run it in a separate user account, a VM or a container.
- It never uploads to stores, deploys, creates accounts or keys, or installs on a physical phone.
- The product manager reads public web pages during research and is told to treat them as data
  only; still, prompt injection from a web page is a risk with any agent that browses.
- Report security problems privately, see [SECURITY.md](SECURITY.md).

## What a run looks like

Discovery takes about 45–75 minutes, most of it research. The build then
takes roughly 20–30 minutes per task, so a focused single app (about 12 tasks) is a few hours and a
large product a long day. The checkpoint shows the expected task count, so you can cut scope before anything is built. Every
task is committed and pushed as it finishes, and an interrupted run continues with `resume`.

## Install

```bash
git clone https://github.com/abid-hasan/product-factory.git
cd product-factory
./install.sh            # installs for every tool it finds (Claude Code, Codex, Antigravity)
```

On Windows, run `py install.py` instead of `./install.sh` (the skill is copied; `--link` needs
Developer Mode).

| Option | Effect |
|---|---|
| `--link` | symlink the skill instead of copying it, so `git pull` updates it |
| `--claude` / `--codex` / `--agy` | install for one tool only |
| `--uninstall` | remove the skill and agents |

What goes where:

| | Claude Code | Codex | Antigravity |
|---|---|---|---|
| Skill | `~/.claude/skills/product-factory/` | `~/.agents/skills/product-factory/` | `~/.gemini/skills/product-factory/` |
| Agents | `~/.claude/agents/pf-*.md` | `~/.codex/agents/pf-*.toml` | none — roles run through `worker.py` |

The agents are generated from one source — `skills/product-factory/roles/team.json` (names, models)
and one `.md` per role (instructions) — so both tools always get identical instructions. After
changing a role or pulling an update, run `./install.sh` again. Existing files that the installer
did not create are moved to `product-factory-backups/` next to the agents folder, never deleted.

## Usage

| | Claude Code | Codex | Antigravity |
|---|---|---|---|
| Start | `/product-factory A to-do app, as good as the best to-do apps.` | `$product-factory A to-do app, …` | `/product-factory A to-do app, …` |
| Start, with a stack in mind | `/product-factory A team expense tracker. React front end, Django back end.` | `$product-factory …` | `/product-factory …` |
| Approve at the checkpoint | `build` | `build` | `build` |
| Skip the checkpoint | say "no checkpoint" at the start, then `go` | same | same |
| Continue after a stop | `/product-factory resume` | `$product-factory resume` | `/product-factory resume` |
| Session model | Fable, effort High | gpt-6.2-astra, effort high | `agy --model gemini-4-neon-xhigh` |

Before you leave the run alone, at the checkpoint:

- **Claude Code:** permission mode **Bypass permissions**.
- **Codex:** `/permissions` → **Full Access** (or start Codex with
  `--dangerously-bypass-approvals-and-sandbox` in the project folder).
- **Antigravity:** restart with `agy --model gemini-4-neon-xhigh --dangerously-skip-permissions` and
  run `/product-factory resume`.
- Keep the computer awake and the session open.

An optional time budget ("finish within 6 hours", "by 14:00") can be given at intake; when 80 % of
it has passed, the team stops starting features and finishes release prep and the report.

## Guardrails

- Works only in an empty folder; never touches an existing project.
- Never uploads to a store or deploys to a server, never creates signing keys, certificates, store
  or hosting accounts, never writes secrets into the repo (only `.env.example`).
- Never makes a real purchase: subscriptions are tested in the store's local test mode only.
- Never installs on a physical phone and never tests against a live server — emulator, simulator,
  browser and local servers only.
- No test files: the app is tested by the QA agent on emulators and by you.
- Decisions the agents had to make alone are logged in `DECISIONS.md` and listed in the report.
- Stops starting features after three blocked tasks in a row, so release prep and the report always
  get done.

## Known limits

- iOS, macOS, Windows and Linux QA is a launch smoke test (opens on the right screen, no crash, no
  broken layout); full click-through testing runs on Android, the web, the API and the command line.
- A platform this computer's OS cannot build (iOS and macOS off a Mac, Windows off Windows) gets
  its code and packaging config; the build runs on that OS.
- Apple release builds are unsigned; you archive and sign them in Xcode.
- Nothing is deployed: the web and API come with build and deploy files, and you choose the host.
- No success-rate data yet: results depend on the idea, the stack and the models. Read the report
  and test before you ship.
- One run ships a focused v1 (the PRD's P0 list), not parity with mature products. A product with
  several components (web + API + app) gets fewer features per run than a single app.
- Model names are current as of Dec 2026; update `roles/team.json` when newer models ship.

## Repository layout

```
skills/product-factory/
├── SKILL.md                     orchestrator instructions (tool-neutral)
├── references/
│   ├── runtime-claude.md        how to run in Claude Code
│   ├── runtime-codex.md         how to run in Codex
│   ├── build.md                 Half 2 step by step
│   ├── runtime-agy.md           how to run in Antigravity
│   ├── surfaces.md              per platform: where it builds, how QA drives it
│   └── release.md               release, store and deploy prep rules
├── roles/                       team.json + one instruction file per role
├── research/                    built-in research (playbook, templates, panel) — synced from Idea Lab
├── tools/                       catalog.json, models.py (model plan), worker.py (cross-company roles)
└── templates/                   IDEA, PRD, DESIGN, STACK, TASKS, STATE, DECISIONS, REPORT, RELEASE
docs/USAGE.bn.md                 Bangla usage guide
docs/MODELS.md                   why these models (dated)
install.py, install.sh           installer for Claude Code, Codex and Antigravity
tools/sync_research.py           copies Idea Lab's research into skills/product-factory/research/
```

See [CHANGELOG.md](CHANGELOG.md) for changes and [CONTRIBUTING.md](CONTRIBUTING.md) to help.

## License

[MIT](LICENSE)
