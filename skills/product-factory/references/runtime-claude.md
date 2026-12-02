# Running in Claude Code

## Session
- Model **Opus**, effort **High** for this orchestrator session.
- Invocation: `/product-factory <idea>`, `/product-factory build`, `/product-factory resume`.

## Agents
The agents are installed in `~/.claude/agents/` with the names in SKILL.md (`pf-pm`, `pf-coder-light`,
…). Spawn them with the Agent tool, `subagent_type` set to the agent name. Their model and effort
come from the agent file; do not override them.

- Continue an agent that already holds useful context (the PM going from research to PRD, a coder
  receiving a fix list) with SendMessage to its id instead of spawning a new one.
- Run independent work in parallel only where SKILL.md allows it; the build loop is sequential.

If an agent name is not found, the user has not installed the agents: tell them to run the
installer from the product-factory repo, and stop.

## Before the user leaves the run alone (say this at the checkpoint)
- Permission mode **Bypass permissions** for this session, otherwise the run stops at the first
  permission prompt.
- Keep the computer awake (the desktop app's keep-awake setting, or `caffeinate`).
- Keep the session open; do not close the app or the terminal.

## After a stop
`/product-factory resume` in a new session in the same folder.
