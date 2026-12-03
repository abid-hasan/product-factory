# Model choices

Written December 2026. Model names and scores change quickly; check them before relying on this.
The numbers the model plan uses live in `skills/product-factory/tools/catalog.json` (the same file
is in Idea Lab). Edit it and the next draft follows.

## Public benchmarks used (Nov–Dec 2026)

| Model | AI index | Agentic coding | Tool use | US$ / M tokens |
|---|---|---|---|---|
| Claude Fable 5.2 | 65 | — | — | 16 |
| GPT-6.2 Astra | 62 | 65.5 | — | 16 |
| Gemini 4 Neon (XHigh) | 62 | 65.2 | 56.3 | 6 |
| Gemini 4 Neon (High) | 60 | 65.2 | 56.3 | ~4.5 |
| Gemini 4 Carbon (High) | 60 | 63.1 | — | 4 (slow on long tasks) |
| Claude Opus 5.5 | 59 | 65.5 | 42.5 | 8 |
| GPT-6.2 Sol | 57 | 61.5 | 41.3 | 4 |
| Claude Sonnet 5.5 | 55 | — | — | 4 |
| Gemini 4 Neon (Medium) | 55 | — | 56.3 | ~3 |
| Gemini 4 Hydrogen (High) | 51–54 | — | — | 2–3 |
| GPT-6.1 Terra | 51 | — | — | 2 |
| Claude Haiku 5.5 | 37 | — | — | 0.2 |
| GPT-6 Luna | 28 | — | — | 0.2 |

AI index = Artificial Analysis Intelligence Index; agentic coding = Terminal-Bench 4.x; tool use =
AutomationBench. Sources disagree by a few points in places (harness, effort, benchmark version);
the plan treats models within three points as equal and then spreads them across companies.

## How the plan reads them

- Orchestrator: the tool's strongest model — Fable (Claude Code), Astra (Codex), Neon XHigh
  (Antigravity).
- Product manager, designer, deep reviewer, analyst: highest AI index.
- Architect, coders: best agentic coding; the light coder from the mid tier.
- QA, scouts: best tool use in the mid tier (hundreds of commands per task).
- Release: cheapest mid-tier model.
- Reviewers never share a company with the coder.

Sources: [Artificial Analysis index snapshot](https://theindexofai.com/benchmark/aa-intelligence-index),
[Gemini 4 Neon benchmarks](https://emergent.sh/learn/gemini-4-neon-benchmarks),
[Neon vs Opus 5.5](https://www.datastudios.org/post/gemini-4-neon-vs-claude-opus-5-5-comparison),
[Carbon vs Opus 5.5](https://www.lindy.ai/blog/gemini-4-carbon-vs-claude-opus-5-5).
