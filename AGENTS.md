# Building the Wealthink plugin for ChatGPT or Codex

For an agent asked to make a ChatGPT or Codex plugin from this repo (for
example ChatGPT's `@plugin create` with this repo's link). Everything you need
is listed here, so you don't have to browse GitHub's file pages.

## The package

The package is `wealthink-plugin.zip`, built from the files below and nothing
else. Normally the user attaches it: use it as it is. If they didn't and you
can reach GitHub, it's at
https://github.com/Wealthink/wealthink-plugin/releases/latest/download/wealthink-plugin.zip

The plugin root is `wealthink-plugin/`. Copy exactly these files, keeping
their paths relative to that root. If you were given a link to a branch or
tag (`.../tree/<ref>`), put that ref in place of `main` in every URL below.

<!-- plugin-files:start -->
| Path in the plugin | Raw URL |
|---|---|
| `plugin.json` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/plugin.json |
| `mcp.json` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/mcp.json |
| `assets/logo-dark.png` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/assets/logo-dark.png |
| `assets/logo.png` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/assets/logo.png |
| `skills/connect/SKILL.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/connect/SKILL.md |
| `skills/market-context/SKILL.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/market-context/SKILL.md |
| `skills/market-pulse/SKILL.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/market-pulse/SKILL.md |
| `skills/portfolio-monitor/SKILL.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/portfolio-monitor/SKILL.md |
| `skills/thesis-check/SKILL.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/thesis-check/SKILL.md |
| `skills/trace-story/SKILL.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/trace-story/SKILL.md |
| `skills/wealthink-reference/SKILL.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/wealthink-reference/SKILL.md |
| `skills/wealthink-reference/references/data-model.md` | https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/wealthink-reference/references/data-model.md |
<!-- plugin-files:end -->

Copy the files byte for byte. Don't rewrite, summarise or merge the skills:
each `SKILL.md` is loaded by its frontmatter `name` and `description`. The
`assets/` files are the Wealthink logo for light (`logo.png`) and dark
(`logo-dark.png`) themes, used by the `logo`, `logoDark`, `composerIcon` and
`composerIconDark` fields in `plugin.json`.

## The connection

Wealthink is a remote MCP server: `https://api.thewealthink.com/mcp`,
streamable HTTP, OAuth 2.0 in the browser with dynamic client registration.
There is no API key. Never ask the user for an email, password or token.

The package uses OpenAI's portable Agent Plugins format: `plugin.json` at the
root (presentation under `extensions.com.openai.interface`) and `mcp.json` for
the server.

In ChatGPT the user first adds Wealthink as a custom MCP server and chooses
**Create as a plugin**, then signs in. That makes a plugin with an `.app.json`
pointing at their connection. Your job is to add the skills to it:

- **The user has that Wealthink plugin:** update it in place. Keep its
  `.app.json` unchanged and set `extensions.com.openai.apps` to
  `"./.app.json"` in `plugin.json`; replacing it breaks the user's sign-in.
  Add the skills and `assets/`. Leave `mcp.json` out: the app already is the
  connection, and a second server would show every tool twice.
- **They don't:** in ChatGPT, a plugin with only `mcp.json` installs but
  offers no sign-in in chat. Tell the user to add the custom MCP server first
  (Plugins → **+** → **Add custom MCP server**, URL
  `https://api.thewealthink.com/mcp`, OAuth, **Create as a plugin**), sign
  in, then attach the zip again. In Codex, use `mcp.json` as shipped.

## Leave out

These are for Claude Code only and don't work in ChatGPT or Codex:

- `.claude-plugin/`
- `.mcp.json` (Claude's copy of the server config; `mcp.json` is the portable one)
- `.codex-plugin/` (the same manifest in the older Codex format, for Codex
  installs from this repo; `plugin.json` replaces it)
- `hooks/`
- `commands/`
- `agent-instructions.md` (a system prompt for agents without skills; a
  plugin has the skills)

## Check it worked

Once installed and signed in, call `get_my_usage`, then `get_pool_pulse`, and
tell the user in two lines what their plan includes and what's moving Indian
markets today.

## Updating

To update an installed plugin, fetch the latest release zip and update the
existing plugin in place rather than creating a second one, keeping its
`.app.json`. Remove any skill the zip no longer has: `coherence-engine` was
renamed `wealthink-reference` in 0.6.0, so delete the old one. The version is `version` in `plugin.json`.

## Changing this repo

Maintainers and coding agents: read [RELEASING.md](./RELEASING.md) before
changing or releasing the plugin.
