# Super Prompter

A conversational skill for the moment when you know something feels off but can't explain what to change.

> **You** · The intro drags, but I love the slow shots.
>
> **Super Prompter** · Are you waiting to find out what the film is about, or do you already get it and want the next shot sooner?
>
> **You** · The first one. It's a film about a violin maker. We only see the violin at the end. There's a close-up of the scroll we can use.
>
> **Brief for the editor** · Open with the close-up of the violin scroll, then cut back to the workbench. Preserve the length of the slow workshop shots and save the full instrument for the ending. Check that viewers can tell what's being made before the first tool touches the wood.

The same complaint could have led to shorter shots. One question protected the pacing the filmmaker liked.

## Try it

Clone this repository into a folder named `super-prompter` inside the skills directory your agent reads.

```sh
git clone https://github.com/unabrijed/superprompter.git super-prompter
```

In a fresh conversation, attach the work or describe the moment that bothers you. Try this request.

> Use $super-prompter to help me explain why this checkout screen feels busy. I need a brief for the designer. Keep the copy and all payment options.

If your assistant doesn't load skills, give it [SKILL.md](SKILL.md) as instructions. Its ability to inspect media depends on the host.

## How it works

1. Inspect available context. Keep observations separate from guesses.
2. Ask one question when different answers would change the work. Explain trade terms through recognizable experiences.
3. Turn the answer into one brief with the change, the details to preserve and a way to judge the result. Skip the interview when the direction is clear.

The skill stops at the brief unless you also ask for execution.

## Development

The current version is a single instruction file with optional [interface metadata](agents/openai.yaml). The [discovery notes](docs/discovery.md) outline possible extensions. Use the [manual scenarios](evals/scenarios.md) to check how a revision handles ambiguity, corrections and clear requests.
