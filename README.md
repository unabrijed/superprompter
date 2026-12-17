# Super Prompter

**Turn "something feels off" into a prompt someone can act on.**

Super Prompter is a conversational AI skill for Codex. It helps you put design feedback, video edits, writing revisions and software changes into words. Describe what bothers you in everyday language. When the answer would change the work, it asks one focused question.

[Quick start](#quick-start) · [Worked examples](examples/README.md) · [Read the skill](SKILL.md) · [Contribute](#contributing)

## See it work

> **You**
> The intro drags, but I love the slow shots.
>
> **Super Prompter**
> Are you waiting to find out what the film is about, or do you already get it and want the next shot sooner?
>
> **You**
> The first one. It's a film about a violin maker. We only see the violin at the end. There's a close-up of the scroll we can use.

**The prompt you can send to your editor**

```text
Open with the close-up of the violin scroll, then cut back to the workbench.
Keep the slow workshop shots at their current length. Save the full violin
reveal for the ending.

Show the opening to someone new. Can they tell what's being made before
the first tool touches the wood?
```

"Make it faster" could have cost the film its best shots. The viewer needed a clue about what they were watching. Moving one detail earlier gives them that clue.

## Quick start

### Try it in a chat

Attach [SKILL.md](SKILL.md) or paste its contents into a new conversation. Then try this.

> Follow the Super Prompter instructions. My pricing page feels crowded. I have to keep all three plans. Help me explain the problem to my designer.

Try answering "I lose my place comparing prices." Then start again with "I know which plan I want, but I can't find the button." [Compare the two briefs](examples/README.md#ui-design).

### Install for Codex

In a macOS or Linux terminal with Git installed, run the following to make the skill available across your projects.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/unabrijed/superprompter.git "$HOME/.agents/skills/super-prompter"
```

For a single project, use `.agents/skills/super-prompter` inside the project instead. Choose one location. See the [Codex skills guide](https://developers.openai.com/codex/skills/) for discovery rules.

Open a fresh Codex session and type `$super-prompter` followed by your request.

```text
$super-prompter The cut from the cafe to the street feels rough.
Help me write a note to my editor. I want the picture edit locked.
```

If the skill doesn't appear, check that `SKILL.md` sits directly inside the `super-prompter` folder. Restart Codex if needed.

## What to give it

Start with what you notice. A screenshot, a short clip, a paragraph or a description of the exact moment can help. Mention anything you want to protect and who will use the result.

| Start with | What the question helps separate | Example output |
| --- | --- | --- |
| "The pricing page is busy." | Comparing features vs. finding the action | [UI design brief](examples/README.md#ui-design) |
| "That cut feels rough." | Picture continuity vs. an abrupt audio change | [Video editing note](examples/README.md#video-editing) |
| "Saving feels slow." | Missing feedback vs. stale data | [Coding agent prompt](examples/README.md#software-engineering) |
| "This sounds pushy." | Tone vs. a firm deadline | [Writing prompt](examples/README.md#writing) |

**Already know what you want?** Give the exact edit and constraints. The skill can go straight to the brief. If you're unsure, ask for two options or say "pick the smallest change and explain your assumption."

**Working with files?** The host assistant determines which files it can inspect. If it can't open your clip, describe what happens around the cut. The skill can work from that description.

## How it works

1. **Find the moment.** Inspect the available work and separate observations from possible causes.
2. **Ask about the effect.** Let the user choose between recognizable experiences. Introduce the industry term when it helps explain the difference.
3. **Write the handoff.** Give the recipient a specific action, the details to preserve and a way to check the result.

The skill stops at a copy-ready prompt unless you also ask for execution. [SKILL.md](SKILL.md) contains the full workflow.

## Contributing

A useful contribution starts with a sentence that could mean two different things. Share the sentence, two plausible replies and the edit each reply should produce. Use fictional or anonymized examples.

- [Run the six manual conversation checks](evals/scenarios.md)
- [Read the contributor instructions](AGENTS.md)
- [Explore proposed extensions](docs/discovery.md)
- [Report a confusing response](https://github.com/unabrijed/superprompter/issues/new)
