# Architecture

[SKILL.md](../SKILL.md) is the entry point for every installation. One conversation owns the decisions. A specialist is a guide loaded for a specific problem. No service, model call or separate agent process is required by the repository.

## How a request moves through the skill

1. Determine the requested endpoint. Exploration can end with a question. A brief ends with actionable instructions.
2. Inspect available work. Track observations separately from user statements and guesses. Read [clarification](../references/clarification.md) for ambiguity or rejection.
3. Select a guide from the routing table. For a research poster, use [research](../references/research.md) when the claim is contested and [design](../references/design.md) when the hierarchy is unclear.
4. Ask a question only if different answers would change the work. Replace an inference when corrected. Keep accepted constraints.
5. Give the recipient a change and a check. Stop before execution unless requested.

## Source and distribution

The standalone install uses the root directly. [The builder](../scripts/package.py) copies the entry point, guides and Codex metadata into a single packaged skill. Two manifests share one [version source](../packaging/plugin.json). Generated files stay in ignored dist. Rebuild after changes.

[Examples](../examples/README.md) teach usage. [Manual checks](../evals/scenarios.md) test decisions. Python validation checks structure only. Keep proposed behavior in [discovery](discovery.md) until verified.
