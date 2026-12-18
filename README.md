# Super Prompter

![One complaint, two edits. Show the strings earlier or trim the repeated sanding.](assets/hero.svg)

**Turn "something feels off" into a prompt someone can act on.**

Super Prompter v3.1 is a conversational AI skill for Codex and Claude Code. It turns rough ideas into prompts for editors, designers, developers, researchers and tutors. When two interpretations lead to different work, it asks one focused question.

[Quick start](#quick-start) · [Worked examples](examples/README.md) · [Read the skill](SKILL.md) · [Contribute](#contributing)

## See it work

[Make it feel expensive](examples/README.md#make-it-feel-expensive) · See how three coffee shots become two different eight-second edits.

Try the same complaint with two different answers. In a short film about a guitar maker, the opening lingers on hands sanding wood.

| What you mean by "the intro drags" | What the editor receives |
| --- | --- |
| "I can't tell what they're making." | Move the close-up of the strings earlier. Keep the slow shots and save the full guitar reveal. |
| "I know it's a guitar. The sanding repeats." | Cut the repeated action. Let the sanding sound carry over the first glimpse of the guitar. |

These are condensed examples from text trials. [Try the poster and video checks](evals/media.md) to test what your assistant can inspect.

### A full conversation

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

## Try a different kind of task

**Mathematics** · "I know induction. Help me ask a tutor for a hint on the sum of the first n odd numbers without spoiling it."

> Ask to see my attempt. Keep my notation and ask one guiding question about the first gap. Wait for me to try it. Give a stronger hint only if I ask. Leave the decisive step to me.

**Research** · "Our teams opted into meeting-free Fridays. Help me ask whether it worked. We have tickets closed per engineer for six weeks before and after."

> Compare weekly changes for participating and nonparticipating teams. Check baseline differences and voluntary selection before attributing effects to the pilot. Report uncertainty and competing explanations. Keep conclusions specific to ticket throughput. If the comparison is weak, explain what remains unknown.

**Exploration** · "I think meetings waste time. Challenge that idea first. No prompt yet."

> Would you judge the meeting by what you personally got out of it or by the rework it prevented for the team?

These short illustrations show how the requested level of help changes the response. You can change direction mid-conversation.

## Quick start

[Install for Claude Code or build a local plugin](docs/INSTALLATION.md) · [Privacy](PRIVACY.md) · [Changes in v3](CHANGELOG.md)

### Try it in a chat

Attach [SKILL.md](SKILL.md) or paste its contents into a new conversation. For specialist guidance also attach the relevant guide from the table below. A full installation includes all ten guides. Then try this.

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

## Specialist guides

| When you need help with | Open |
| --- | --- |
| Study design, literature reviews, analysis and evidence | [Research](references/research.md) |
| Hints, proof review and formal reasoning | [Mathematics](references/mathematics.md) |
| Testing a belief or comparing decisions | [Arguments and decisions](references/argument.md) |
| Discover a creative direction or mix two references | [Creative intent](references/creative-intent.md) |
| Ambiguity, corrections and rejected suggestions | [Clarification](references/clarification.md) |
| Layout, product imagery and artwork fidelity | [Design](references/design.md) |
| Editing, motion and sound | [Video editing](references/video-editing.md) |
| Physical feel, writing and reference transfer | [Creative direction](references/creative.md) |
| Product behavior, bugs and verification | [Engineering](references/engineering.md) |
| A failed generation or a new recipient | [Revisions](references/revision.md) |

The skill uses relevant context available in the conversation. It can adjust to a correction like "I know the math, but I'm new to film editing." Ask "What assumptions are you making?" to review them, or "Start fresh for this task" to set them aside. The skill has no database or background tracking. Cross-session memory depends on the host and an explicit request.

## Try a visual example

<img src="assets/poster.svg" width="240" alt="Night Shift cinema poster with a large title and a small screening invitation" />

Ask "Something feels off. Keep the moon and every word." If the problem is identifying the event, the brief should emphasize the screening. If the booking invitation is getting lost, the brief should draw attention to Reserve a seat. [Run both branches](evals/media.md).

## Contributing

[Contribution guide](CONTRIBUTING.md) · [Architecture](docs/ARCHITECTURE.md) · [Security](SECURITY.md)

A useful contribution starts with a sentence that could mean two different things. Share the sentence, two plausible replies and the edit each reply should produce. Use fictional or anonymized examples.

- [Run the 20 manual conversation checks](evals/scenarios.md)
- [Read the contributor instructions](AGENTS.md)
- [Read the design notes](docs/discovery.md)
- [Report a confusing response](https://github.com/unabrijed/superprompter/issues/new)
