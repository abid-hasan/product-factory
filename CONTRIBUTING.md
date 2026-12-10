# Contributing

Thanks for helping. Product Factory is a set of instructions, so most changes are to Markdown.

## Where things live

- `skills/product-factory/SKILL.md` — the orchestrator. Keep it tool-neutral; anything specific to
  Claude Code or Codex goes in `references/runtime-*.md`.
- `skills/product-factory/references/` — build loop, platforms (`surfaces.md`), release rules.
- `skills/product-factory/roles/` — one file per agent plus `team.json` (names, models, effort).
  The installer generates the Claude Code and Codex agents from these; never edit the generated
  files in `~/.claude/agents` or `~/.codex/agents`.
- `skills/product-factory/templates/` — the files each run fills in.

## Before you open a pull request

1. `./install.sh --link` and start a new session so your change is loaded.
2. Run the skill on a small idea end to end, or at least through the checkpoint, in Claude Code or
   Codex — ideally both. Say in the PR what you ran and what happened.
3. Keep the description in SKILL.md under 1024 characters.
4. A new platform needs a row and a driver in `references/surfaces.md`, a section in
   `references/release.md` and in `templates/RELEASE.md`.

## Reporting a problem

Open an issue with the tool and model you used, the idea, the phase where it went wrong, and the
relevant part of `docs/product/STATE.md` and `DECISIONS.md` from the run. Remove anything private.

## Shared files

`tools/catalog.json`, `tools/models.py` and `tools/worker.py` are the same in Product Factory and Idea
Lab. Change both copies in the same way, and update `catalog.json` when model names or benchmark
numbers change.

## Built-in research

`skills/product-factory/research/` and `roles/scout.md`, `roles/analyst.md` are copied from the
Idea Lab repo. Change research behaviour there, then run `python3 tools/sync_research.py ../idea-lab`
here and commit the result.
