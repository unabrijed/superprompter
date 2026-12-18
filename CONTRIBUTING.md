# Contributing

Start with a real misunderstanding described using fictional details. Give one opening line, two plausible replies, the action each should produce and a constraint both must protect.

1. Check the [architecture](docs/ARCHITECTURE.md) and [agent instructions](AGENTS.md). Change the smallest relevant guide.
2. Add a case to [the manual suite](evals/scenarios.md). Run each branch in a fresh chat with the opening line alone. Test one clear request and one ordinary definition.
3. Run `python3 scripts/validate.py` with Python 3.10+. For media work use [these fixtures](evals/media.md).
4. Separate behavior, evaluation and documentation commits. In the pull request, report observed outcomes, skipped checks and any assumptions.

Use synthetic examples. Never upload someone else's conversation, private media or credentials to an issue or pull request.
