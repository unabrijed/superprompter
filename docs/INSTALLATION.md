# Installation and troubleshooting

## Standalone skill

Use one of these destinations in a terminal with Git installed. Choose just one for the host you use.

```sh
git clone https://github.com/unabrijed/superprompter.git "$HOME/.agents/skills/super-prompter"
```

For Claude Code, use the personal skills location instead.

```sh
git clone https://github.com/unabrijed/superprompter.git "$HOME/.claude/skills/super-prompter"
```

Start a fresh session. Try `$super-prompter` in Codex or `/super-prompter` in Claude Code followed by "Help me brief my editor. The intro drags but I like the slow shots." Expect a question about what the viewer is waiting for.

If discovery fails, check that SKILL.md sits directly inside super-prompter. If a guide is missing, verify that references came with it. Update an unmodified clone with `git pull --ff-only` from its directory.

## Build a local plugin

In a separate repository checkout run the following with Python 3.10 or newer.

```sh
python3 scripts/validate.py
python3 scripts/package.py
```

The plugin root is `dist/super-prompter`. The builder refuses to overwrite an existing directory. Move an earlier build aside before rebuilding. For a local Claude Code trial run `claude --plugin-dir ./dist/super-prompter`. For Codex the standalone installation is the simplest path. The bundle includes the portable OpenAI manifest. These are local builds without a marketplace listing.

See [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins) and [Claude Code plugins](https://code.claude.com/docs/en/plugins).
