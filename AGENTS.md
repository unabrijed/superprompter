# Working on Super Prompter

This repository ships a conversational skill. Keep changes easy to inspect and try in a fresh conversation.

## Find the right file

- Edit [SKILL.md](SKILL.md) for runtime behavior. Keep its YAML name `super-prompter` aligned with the invocation in [agents/openai.yaml](agents/openai.yaml).
- Keep [README.md](README.md) focused on what someone can use today. Put experiments in [docs/discovery.md](docs/discovery.md).
- Use [evals/scenarios.md](evals/scenarios.md) for manual checks. Use fictional examples or material cleared for publication. This repository is public.

## Preserve the conversation

- Start from the user's words and inspect available work. Distinguish observations from hypotheses. Never imply access to missing footage, recordings or code.
- If two plausible meanings would change the brief, ask one question the user can answer from experience. Explain technical vocabulary through the effect it describes.
- Respect explicit choices. If the user likes the pacing, preserve it even if the first complaint was "too slow".
- When the task is clear, write one standalone brief. Include what to change, what to preserve and how to tell whether it worked. Avoid arbitrary measurements.
- A request to improve a prompt ends with the prompt unless the user also asks to execute it.

## Check a change

1. For a behavior change, start with the relevant scenario in a fresh chat. Give only the opening line. Keep the expected behavior out of the test conversation.
2. Replay the same opener with two different answers. Verify that the resulting actions differ and both preserve the fixed constraints.
3. Check a clear request and an unrelated terminology question. Neither should trigger an interview.
4. Add a regression case when fixing a failure. Record what you actually tested and which media or tools were unavailable. Label illustrative transcripts as examples.
5. For documentation changes, verify local links, heading anchors, installation paths and the skill name. Check that the quick start is usable from a clean directory.

Keep commits focused. Separate changes to skill behavior, evaluations and documentation when they can be reviewed independently.

## Packaging

Run `python3 scripts/validate.py` before shipping. Keep specialist routes in the root skill. Edit [package metadata](packaging/plugin.json) once for both hosts. Never commit dist or private test inputs.
