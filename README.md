# Wealthink for agents

**Risk and opportunity leads for your thesis, from inside your AI agent.**

Wealthink finds risk and opportunity leads in Indian market events for a thesis,
theme or strategy. State a view and its **Thesis Check** reads every story in
the window, including value-chain events that never name your company, and
returns the leads that challenge or support it, each with its evidence and
source. Save a book and the reasons you own each holding, and Wealthink
re-checks them on a schedule. Underneath is a linked map of the events: stories
tied to their causes and consequences, labelled with the drivers, sectors,
industries and companies they move, and traced through their **knock-on
effects**.

This repo connects Wealthink to your agent over [MCP](https://modelcontextprotocol.io)
and ships the skills that teach the agent to read the results well. Built for
research analysts and fund managers.

Works with **Claude Code, Claude.ai, Claude Desktop, Cowork, Codex, Cursor,
Gemini CLI, VS Code, ChatGPT** and any other MCP client.

---

## Set up in one paste

Copy this into your agent. It installs what it can and tells you the rest:

```text
Set up Wealthink for me. Wealthink finds risk and opportunity leads in Indian market events for a thesis, theme or strategy, and is used through MCP.

1. Read the setup guide and follow the steps for the agent you are:
   https://raw.githubusercontent.com/Wealthink/wealthink-plugin/main/wealthink-plugin/skills/connect/SKILL.md
2. Add the Wealthink MCP server (https://api.thewealthink.com/mcp, OAuth) and install the Wealthink skills if you support skills.
3. I sign in to Wealthink in my browser. Never ask me for an email, password or token.
4. When it's connected, call get_my_usage and get_pool_pulse and tell me in two lines what my plan includes and what's moving Indian markets today.

If you can't install things yourself (for example in a chat app), tell me exactly what to click instead.
```

You sign in once in your browser. There is no API key to copy, and nothing
should ever ask you for a password.

## What you can ask

| Ask | What you get |
|---|---|
| "I think rate cuts will lift NBFC margins. What could break that?" | A Thesis Check (with its window and price, after your yes): the events that challenge and support it, strongest first, each with its evidence sentence |
| "Save my book and watch the reasons I own each name" | A portfolio with an assumption per holding, re-checked on a schedule you approve, and a weekly read of what moved |
| "What's going on with PB Fintech?" | The company's recent stories, its industry's, and the drivers reaching it, joined into threads |
| "How does crude oil reach IndiGo?" | The driver's moves and the chain into airlines and the company, marked as Wealthink's reasoning |
| "What's moving Indian markets today?" | The sectors the last 24 hours of events helped or hurt, and the drivers behind it |
| "Why did the RBI hold, and what came of it?" | The story's timeline: what led to it and what followed |
| `/wealthink <anything>` | In Claude Code: routes any market question to the right skill |

Every claim cites the story it came from, so you can open the source. A thesis
check returns leads to investigate, not a verdict. Company arrows describe the
effect on the business, not a price call. Nothing here is investment advice.

## How it works

```mermaid
flowchart LR
    A[You] --> B[Your agent]
    B -- skills: how to read the map --> B
    B -- MCP, OAuth --> C[Wealthink MCP server]
    C --> D[Wealthink<br/>thesis checks · stories · links · knock-ons]
    B -. fills gaps .-> E[Agent's own web search]
```

- **The MCP server** (`https://api.thewealthink.com/mcp`) serves the tools:
  Thesis Check, portfolios and scheduled assumptions, the market pulse, story
  lists by sector, industry, driver or company, knock-ons, the graph, story
  timelines and articles.
- **The skills** teach the agent when to offer a check and what it costs, how
  to read a result (what was searched, the strongest leads, which are noise),
  to keep Wealthink's reasoning apart from what articles say, and to cite
  every story.

## Install by hand

<details>
<summary><b>Claude Code</b> (recommended: the full plugin)</summary>

```bash
claude plugin marketplace add Wealthink/wealthink-plugin
claude plugin install wealthink@wealthink
```

Restart Claude Code (`claude --continue` keeps your conversation), run `/mcp`,
choose **`plugin:wealthink:mcp`**, then **Authenticate**.

This brings the MCP server, all the skills, the `/wealthink` command and a
hook that asks before scheduling paid portfolio checks.

To update: `claude plugin marketplace update wealthink`, then
`claude plugin update wealthink@wealthink`.
</details>

<details>
<summary><b>Claude.ai, Claude Desktop, Cowork</b></summary>

**Customize → Plugins** → add the marketplace `Wealthink/wealthink-plugin` →
install **Wealthink for agents** → authorise the connector when asked.
</details>

<details>
<summary><b>Codex, Cursor, Gemini CLI, VS Code, OpenCode and others</b></summary>

Install the skills (open [Agent Skills](https://agentskills.io) format):

```bash
npx skills add Wealthink/wealthink-plugin
```

Updating from 0.5.x? The `coherence-engine` skill is now `wealthink-reference`,
and adding skills doesn't remove old ones, so remove it:
`npx skills remove coherence-engine -g -y` (or delete its folder from your
agent's skills folder).

Then add the MCP server, named `wealthink`. For example, Codex:

```bash
codex mcp add wealthink --url https://api.thewealthink.com/mcp
codex mcp login wealthink
```

The [setup guide](./wealthink-plugin/skills/connect/SKILL.md) has the config for every client.
</details>

<details>
<summary><b>ChatGPT</b></summary>

1. **Add the server.** In ChatGPT, open **Plugins** → **+** → **Add custom MCP
   server**. Name it `Wealthink`, set the URL to
   `https://api.thewealthink.com/mcp` and authentication to **OAuth**, then
   choose **Create as a plugin**.
2. **Sign in** to Wealthink in the browser when ChatGPT asks.
3. **Add the skills.** Download
   [`wealthink-plugin.zip`](https://github.com/Wealthink/wealthink-plugin/releases/latest/download/wealthink-plugin.zip)
   (in Safari, first untick Settings → General → **Open "safe" files after
   downloading**, or you get a folder). Start a new chat, attach the zip and
   send:
   ```text
   @plugin create Update my existing Wealthink plugin (the one created from my Wealthink custom MCP server connection) in place with the attached wealthink-plugin.zip: add all seven skills from its skills/ folder and the logos from assets/, remove the old coherence-engine skill if the plugin has it (wealthink-reference replaces it), keep the plugin's .app.json exactly as it is, and do not add the zip's mcp.json. Don't create a new plugin. Then confirm it works: use what you remember about me (the companies, sectors or themes I follow, my holdings or my work) to pick what matters most to me in Indian markets, and show me today's Wealthink events on it, citing the story IDs. If you don't know enough about me, tell me what's moving Indian markets today instead.
   ```

ChatGPT connects to a server, with sign-in, only through a connection you add
yourself (step 1), and that connection can't bring the skills with it, so the
zip adds them (step 3). ChatGPT can't download the zip itself, so attach it.
To update, download the zip again and repeat step 3.

</details>

## Plans and cost

Every plan gets the same tools. The plan sets how far back the events reach
and what is metered; ask your agent ("what does my plan include?") and it
reads it from your account.

Thesis checks are paid from your organisation's wallet on every plan, at the
window's price, and only when a check finds evidence. The agent tells you the
window and price before running one. Top up at
[app.thewealthink.com/settings/billing](https://app.thewealthink.com/settings/billing);
see [pricing](https://www.thewealthink.com/pricing).

## What's in this repo

```
.claude-plugin/marketplace.json   the Claude marketplace listing
.agents/plugins/marketplace.json  the ChatGPT / Codex marketplace listing
AGENTS.md                         how ChatGPT's plugin creator builds the plugin
RELEASING.md                      how to change and release the plugin
.github/workflows/release.yml     attaches wealthink-plugin.zip to every release
wealthink-plugin/                 the plugin
├── plugin.json                   the ChatGPT / Codex manifest (OpenAI Agent Plugins format)
├── .codex-plugin/plugin.json     the same manifest in the older Codex format, for Codex builds that need it
├── mcp.json                      the Wealthink MCP server, for ChatGPT / Codex
├── .mcp.json                     the Wealthink MCP server, for Claude
├── assets/                       the Wealthink logo
├── agent-instructions.md         a system prompt for agents without skills, built from the skills
├── skills/
│   ├── connect/                  setup guide for every agent (the prompt above reads it)
│   ├── market-pulse/             what's moving today
│   ├── market-context/           a company, sector, industry, driver or book
│   ├── portfolio-monitor/        save a book; scheduled checks on why you own each name
│   ├── thesis-check/             events that challenge or support a view
│   ├── trace-story/              one story's causes, consequences and reach
│   └── wealthink-reference/      what Wealthink is, the data model, every tool
├── commands/wealthink.md         /wealthink <question>
└── hooks/                        session reminder; asks before scheduling paid checks
```

More detail on the skills, tools and limits:
[`wealthink-plugin/README.md`](./wealthink-plugin/README.md).

## Privacy

The agent signs in to your own Wealthink account with OAuth and sees only your
account. Wealthink never needs your password in the chat, and the plugin stores
no credentials; your agent keeps and refreshes the sign-in itself.

## Support

Email [support@thewealthink.com](mailto:support@thewealthink.com) or open an
issue on this repo.

## License

MIT. See [LICENSE](./LICENSE).
