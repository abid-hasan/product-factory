# Model choices

Written December 2026. Model names and scores change quickly; check them before relying on this.
The defaults live in `skills/product-factory/roles/team.json` — edit it and re-run the installer to
use other models.

On public benchmarks (Nov 2026), GPT-6.2 Astra sits between Claude Opus 5.5
and Fable 5.2 on overall intelligence (Artificial Analysis index: Fable 65, Astra 62, Opus 58),
ahead of Opus on agentic and science tasks and behind it on hard coding and computer use; it costs
about twice Opus per token. GPT-6.2 Sol matches Claude Sonnet 5.5 on price ($2 / $10 per million
tokens) and overall score (57 vs 56), a few points behind on terminal coding. Astra therefore takes
the brain roles and Sol the worker roles. GPT-6.1 Terra was considered for QA and dropped: it scores
roughly ten points below Sol on agentic coding.
