# Wealthink for agents

Wealthink finds risk and opportunity leads in Indian market events for a thesis,
theme or strategy. State a view and its **Thesis Check** reads every story in
the window, including value-chain events that never name your company, and
returns the leads that challenge or support it, each with its evidence
sentence and source. Save a book and the reasons you own each holding, and
Wealthink re-checks them on a schedule. Around that sits a linked map of the
events: stories tied to their causes and consequences, labelled with the
drivers, sectors, industries and companies they move, and traced through
their knock-on effects.

This plugin teaches the agent to set up the connection, to know what every
tool returns, and to read the results the way an analyst would: what was
searched, which leads bear on the view, which are noise, and what to check
next. It is built for research analysts and fund managers.

## Install

**Claude Code**

```bash
claude plugin marketplace add Wealthink/wealthink-plugin
claude plugin install wealthink@wealthink
```

(or `/plugin marketplace add …` and `/plugin install …` inside Claude Code).
Restart Claude Code, then connect: run `/mcp`, choose
**`plugin:wealthink:mcp`**, then **Authenticate**.
OAuth opens in your browser; there is no token to copy and no password to type.

**Claude Desktop / claude.ai / Cowork**: go to **Customize → Plugins**, add the
`Wealthink/wealthink-plugin` marketplace, and install **Wealthink for agents**.

**Any other agent** (Codex, Cursor, Gemini CLI, OpenCode, Copilot…): the skills
are plain [Agent Skills](https://agentskills.io), so install them with
`npx skills add Wealthink/wealthink-plugin` and connect the MCP server; the
[setup guide](./skills/connect/SKILL.md) has the config for each client. For
agents without skills support (e.g. a custom GPT), use
[`agent-instructions.md`](./agent-instructions.md), built from the skills.

## What you can ask

| Ask | Skill |
|---|---|
| "I think falling crude will lift airline margins: what could break that?" · "Show me the past checks I ran" | `thesis-check` |
| "Save my book and watch the reasons I own each name" · "Which of my assumptions moved this week?" | `portfolio-monitor` |
| "What's going on with HDFC Bank?" · "How is crude affecting paints?" · "Brief me on my portfolio" | `market-context` |
| "What's moving the market today?" · "Pre-market brief" | `market-pulse` |
| "Why did the RBI hold?" · "How does crude reach IndiGo?" | `trace-story` |
| "How do I connect?" | `connect` |
| Anything else about the markets | `/wealthink <your question>` |

`wealthink-reference` underlies all of them: what Wealthink is, the data model
(stories, links, knock-ons, graph nodes, company directions), how to read it,
and every tool's parameters and returns. Real payload samples are in
`skills/wealthink-reference/references/data-model.md`.

## Tools used

Every plan gets the same tools; the plan sets how far back the events reach
and what is metered (`get_my_usage` says which).

| Area | Tools |
|---|---|
| Event map | `get_pool_pulse`, `list_pool_stories`, `list_pool_company_stories`, `list_pool_driver_moves`, `list_pool_knockons`, `get_pool_story_timeline`, `get_pool_story`, `get_pool_stories`, `get_pool_article` |
| Graph | `find_pool_node`, `get_pool_node`, `get_pool_graph`, `trace_pool_chain` |
| Thesis Check | `run_pool_thesis_check`, `list_pool_thesis_checks`, `get_pool_thesis_check`, `get_pool_thesis_check_evidence` |
| Portfolios | `resolve_holdings`, `list_portfolios`, `get_portfolio`, `create_portfolio`, `update_portfolio`, `delete_portfolio`, `restore_portfolio`, `transfer_portfolio`, `list_portfolio_holdings`, `add_portfolio_holdings`, `update_portfolio_holding`, `remove_portfolio_holding`, `restore_portfolio_holding`, `list_portfolio_changes` |
| Assumptions | `list_portfolio_assumptions`, `add_portfolio_assumption`, `update_portfolio_assumption`, `delete_portfolio_assumption`, `run_portfolio_assumption`, `list_assumption_runs`, `get_assumption_run` |
| Account | `get_my_usage`, `get_connection_status`, `get_my_referral`, `submit_feedback` |

Filters take exact values (listed in each tool's parameters). The skills use
bare tool names, so they work with any client's prefix, and ignore any tool
not listed here.

## Cost and safety

- **Thesis checks are paid from your organisation's wallet,** on every plan,
  at the window's price (`get_my_usage` → `check_prices`), and only when a
  check finds evidence. The agent offers a check only when you state a view,
  with its window and price, and waits for your yes before the first one in a
  conversation. Top up at https://app.thewealthink.com/settings/billing.
- **Scheduled assumptions are paid per run.** The agent tells you the cadence,
  window, price per run and monthly maximum before scheduling. In Claude Code a
  `PreToolUse` hook also asks before any call that starts or changes a paid
  schedule; see `hooks/README.md`.
- **Set the app's permissions once.** In claude.ai and ChatGPT every tool
  starts on "Needs approval". Set Read-only tools to "Always allow" (free) and
  keep the paid ones (Run a Thesis Check, Run an assumption now, Add an
  assumption) on "Needs approval": see
  https://www.thewealthink.com/docs/mcp#permissions.
- **Story opens can be metered.** Where `get_my_usage` shows a limit, the
  skills read lists, timelines and graph answers first and open only the
  stories they quote.
- **Leads, not verdicts, and no advice.** A thesis check returns leads to
  investigate; the agent never calls a view right or wrong. Company arrows are
  business impact, not price calls, and knock-ons are Wealthink's reasoning,
  not article claims. The skills label both.

## Layout

```
wealthink-plugin/
├── .claude-plugin/plugin.json
├── .mcp.json                 # https://api.thewealthink.com/mcp (OAuth)
├── agent-instructions.md     # system prompt for agents without skills (e.g. ChatGPT)
├── commands/wealthink.md     # /wealthink router
├── hooks/                    # session reminder + schedule gate
└── skills/
    ├── connect/
    ├── market-context/       # a company, sector, driver or book → a connected answer
    ├── market-pulse/
    ├── portfolio-monitor/    # save a book, schedule assumption checks, read runs
    ├── trace-story/
    ├── thesis-check/         # the core: events that challenge or support a view
    └── wealthink-reference/  # what Wealthink is, data model, tool reference (+ references/data-model.md)
```
