---
name: connect
description: >
  Set up and verify the connection to Wealthink, which finds risk and
  opportunity leads in Indian market events for a thesis, theme or strategy, from
  any AI agent: add the Wealthink MCP server, sign in with OAuth, install these
  skills, and confirm it works. Use when the user pastes the Wealthink setup
  prompt, at the start of a session, when the user is new, when a Wealthink
  tool reports "not connected" / "not authenticated" / 401, or when the user
  asks how to connect Wealthink to Claude, ChatGPT, Cursor, VS Code, Codex,
  Gemini CLI or another agent.
compatibility: Any MCP-capable agent with remote (streamable HTTP) MCP and OAuth support.
license: MIT
metadata:
  author: wealthink
  version: "0.8.0"
allowed-tools: mcp__plugin_wealthink_mcp__get_pool_pulse mcp__plugin_wealthink_mcp__get_my_usage mcp__plugin_wealthink_mcp__get_connection_status
---

# Connect to Wealthink

| | |
|---|---|
| MCP endpoint | `https://api.thewealthink.com/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.0 in the browser (dynamic client registration). No API key, no password |
| Skills | `https://github.com/Wealthink/wealthink-plugin` (open Agent Skills format) |
| Plans | Every plan uses the same tools; `get_my_usage` says what the user's plan reads and what a thesis check costs |

**Never ask the user for an email, password or token,** and never put one in a
config file. The client opens a browser for sign-in and consent, then stores
and refreshes the token itself.

## 0. Already connected?

If a Wealthink tool such as `get_my_usage` is in your tool list, call it. If it
answers, skip to [4. Verify](#4-verify). If it returns 401, go to the
authenticate step for your client.

## 1. Find your client

Work out which agent you are running in, then follow its section. Do the steps
you can run yourself (shell commands, config files); tell the user, in one
short numbered list, the steps only they can do (restarting, clicking
**Authenticate**, signing in in the browser).

### Claude Code

Install the plugin. It brings the MCP server, the skills, the `/wealthink`
command and a hook that asks before scheduling paid portfolio checks. If you have a shell tool, run:

```bash
claude plugin marketplace add Wealthink/wealthink-plugin
claude plugin install wealthink@wealthink
```

If `claude plugin list` already shows `wealthink@wealthink`, run
`claude plugin marketplace update wealthink` and
`claude plugin update wealthink@wealthink` instead. Without a shell tool, the
user types `/plugin marketplace add Wealthink/wealthink-plugin`, then
`/plugin install wealthink@wealthink`.

The plugin loads when Claude Code starts. Tell the user:

1. Exit Claude Code and start it again with `claude --continue`, so this
   conversation carries on.
2. Run `/mcp`, choose **`plugin:wealthink:mcp`**, then **Authenticate**, and
   sign in in the browser.
3. Come back and say "done".

The server is listed as `plugin:wealthink:mcp`, not `wealthink`; its tools are
`mcp__plugin_wealthink_mcp__<tool>`. Don't also add a separate `wealthink`
server: the user would see every tool twice.

### Claude.ai, Claude Desktop, Cowork

You can't install anything from the chat. Tell the user:

1. Open **Customize → Plugins**, add the marketplace
   `Wealthink/wealthink-plugin`, and install **Wealthink for agents**.
2. Authorise the Wealthink connector when asked, and sign in in the browser.
3. Start a new chat and ask "What's moving Indian markets today?".

If they only want the tools: **Settings → Connectors → Add custom connector**,
URL `https://api.thewealthink.com/mcp`.

Then suggest these permissions (**Settings → Connectors → Wealthink →
Permissions**); the app starts every tool on "Needs approval":

- **Read-only tools: Always allow.** They read news, portfolios and usage, and
  cost nothing.
- **Run a Thesis Check, Run an assumption now, Add an assumption: Needs
  approval.** They spend the organisation's wallet.
- **Other write/delete tools: Needs approval.**

More at https://www.thewealthink.com/docs/mcp#permissions.

### ChatGPT

Setup takes three steps. ChatGPT connects to a server, with sign-in, only
through a connection the user adds (step 1), and that connection can't bring
the skills, so a zip attached to every Wealthink release adds them (step 3).
ChatGPT can't download the zip itself (its sandbox can't reach GitHub). If you
are ChatGPT's plugin creator and the user attached `wealthink-plugin.zip`,
follow `https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/AGENTS.md`.
Otherwise tell the user:

1. In ChatGPT, open **Plugins** → **+** → **Add custom MCP server**. Name it
   `Wealthink`, set the URL to `https://api.thewealthink.com/mcp` and
   authentication to **OAuth**, then choose **Create as a plugin**.
2. Sign in to Wealthink in the browser when ChatGPT asks.
3. Download `https://github.com/Wealthink/wealthink-plugin/releases/latest/download/wealthink-plugin.zip`
   (in Safari, first untick Settings → General → **Open "safe" files after
   downloading**, or Safari unzips it into a folder). Start a new chat, attach
   the zip and send:
   `@plugin create Update my existing Wealthink plugin (the one created from my Wealthink custom MCP server connection) in place with the attached wealthink-plugin.zip: add all seven skills from its skills/ folder and the logos from assets/, remove the old coherence-engine skill if the plugin has it (wealthink-reference replaces it), keep the plugin's .app.json exactly as it is, and do not add the zip's mcp.json. Don't create a new plugin. Then confirm it works: use what you remember about me (the companies, sectors or themes I follow, my holdings or my work) to pick what matters most to me in Indian markets, and show me today's Wealthink events on it. If you don't know enough about me, tell me what's moving Indian markets today instead.`

To update later, download the zip again and repeat step 3: the link always
serves the newest release.

### Codex CLI

```bash
codex mcp add wealthink --url https://api.thewealthink.com/mcp
npx skills add Wealthink/wealthink-plugin -a codex -g -y
```

Then the user runs `codex mcp login wealthink`, signs in in the browser, and
restarts Codex.

### Cursor

Add to `~/.cursor/mcp.json` (all projects), merging with any servers already
there:

```json
{ "mcpServers": { "wealthink": { "url": "https://api.thewealthink.com/mcp" } } }
```

```bash
npx skills add Wealthink/wealthink-plugin -a cursor -g -y
```

Then the user opens Cursor Settings → MCP, clicks **Connect** (or **Login**)
next to `wealthink`, and signs in in the browser.

### Gemini CLI

Add to `~/.gemini/settings.json`, merging with what is there:

```json
{ "mcpServers": { "wealthink": { "httpUrl": "https://api.thewealthink.com/mcp", "oauth": { "enabled": true } } } }
```

```bash
npx skills add Wealthink/wealthink-plugin -a gemini-cli -g -y
```

Then the user runs `/mcp auth wealthink` in Gemini CLI.

### VS Code (Copilot), OpenCode, others

Add a remote HTTP MCP server named **`wealthink`** at
`https://api.thewealthink.com/mcp` in the client's MCP config (VS Code:
`.vscode/mcp.json`, `{"servers": {"wealthink": {"type": "http", "url": "https://api.thewealthink.com/mcp"}}}`).
Install the skills with `npx skills add Wealthink/wealthink-plugin -a <agent> -g -y`
(`npx skills add --help` lists the agent names), or copy
`wealthink-plugin/skills/*` into the agent's skills folder. Then the user
signs in when the client asks.

Use the name `wealthink` for the server wherever you choose one, so tool
names stay predictable (`mcp__wealthink__get_pool_story`).

### Updating from 0.5.x

The `coherence-engine` skill was renamed `wealthink-reference` in 0.6.0, and
installing skills doesn't remove old ones. After updating, remove the old
skill so its out-of-date rules can't load:

- `npx skills` installs: `npx skills remove coherence-engine -g -y`.
- Hand-copied skills: delete the `coherence-engine` folder from the agent's
  skills folder.
- ChatGPT: the update prompt in step 3 removes it.
- Claude Code, Claude.ai, Desktop, Cowork: updating the plugin replaces the
  skills; nothing to do.

## 2. Sign in

The client opens a Wealthink page in the browser. A new user can sign up there
(Google or email); the plan starts on Free. Nothing is pasted back into the
chat.

## 3. Wait for the user

Don't loop or poll. Stop after giving the steps, and continue when the user
says they're done (in Claude Code, after the restart).

## 4. Verify

Call `get_my_usage`, then `get_pool_pulse`. Tell the user, in two lines, what
is live, calling the plan by `plan_name` (never `plan`). Build the first line
from `get_my_usage`: the reading history (`history_days`), the story-open limit
only if `meters.story_opens` has one, the thesis-check prices
(`check_prices`, what a check takes from the wallet) and the wallet balance
(`wallet.balance_inr`, when there is a `wallet`). For example:

```
Connected to Wealthink on the <plan_name> plan: the last <history_days> days of stories; thesis checks from ₹<24h price> (24h) to ₹<30d price> (30d) from your wallet, which holds ₹<balance>.
Today: <n> stories in the last 24 h. <Sector> had the most one-sided events (<k> stories hurt it), mostly from <driver or event>.
```

Take the sector line from the pulse's `sector_view`; if it is empty, say how
many stories landed and skip the sector. Then offer the starting points:

- "I think <view>: what could break it?": `thesis-check`
- "Watch my holdings and the reasons I own them": `portfolio-monitor`
- "What's going on with <company / sector / driver / my book>?": `market-context`
- "What's moving the market today?": `market-pulse`
- "Why did <headline> happen, and what came of it?": `trace-story`

## Troubleshooting

- **401 / "not authenticated" / token expired**: re-run the client's
  authenticate or login step. In Claude Code, `/mcp` → `plugin:wealthink:mcp`
  → **Re-authenticate**.
- **The server isn't listed**: the config wasn't loaded. Restart the client,
  and check the config file and server name. In Claude Code, `claude plugin list`
  should show `wealthink@wealthink` as enabled.
- **Tools missing from the session**: the client may load tools on demand;
  look them up by name (e.g. `get_pool_story`).
- **A tool you expect is missing, or a result says the tool list is out of
  date**: call `get_connection_status` and give the user its `refresh_steps`.
- **402 `PLAN_REQUIRED`**: not a connection problem. The plan doesn't include
  that window; the message names the plan that does. Relay it once.
- **402 `WALLET_INSUFFICIENT`**: a thesis check needs a wallet top-up at
  https://app.thewealthink.com/settings/billing. Nothing was charged.
- **429 `PLAN_LIMIT_REACHED`**: a daily limit is used up until `resets_at`.
  Don't retry before then.
- **Tools the skills don't name**: ignore them; the skills use only the tools
  `wealthink-reference` lists.
