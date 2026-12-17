---
name: market-context
description: >
  Explain what is happening to a company, sector, industry, macro driver,
  theme or book of holdings in Indian markets over recent days, how the
  stories connect, and what the event map links to it, using Wealthink's
  linked event map. Use for "what's going on with HDFC Bank", "how are rates
  hitting autos", "brief me on my portfolio", "what's happening in cement".
  When the user states a view, also offer a thesis check (see thesis-check).
compatibility: Requires the Wealthink MCP server (https://api.thewealthink.com/mcp, OAuth). Uses the agent's own web search when available.
license: MIT
metadata:
  author: wealthink
  version: "0.7.1"
allowed-tools: mcp__plugin_wealthink_Wealthink__list_pool_stories mcp__plugin_wealthink_Wealthink__list_pool_company_stories mcp__plugin_wealthink_Wealthink__list_pool_driver_moves mcp__plugin_wealthink_Wealthink__list_pool_knockons mcp__plugin_wealthink_Wealthink__get_pool_story_timeline mcp__plugin_wealthink_Wealthink__get_pool_story mcp__plugin_wealthink_Wealthink__get_pool_stories mcp__plugin_wealthink_Wealthink__get_pool_article mcp__plugin_wealthink_Wealthink__get_pool_pulse mcp__plugin_wealthink_Wealthink__find_pool_node mcp__plugin_wealthink_Wealthink__get_pool_node mcp__plugin_wealthink_Wealthink__trace_pool_chain mcp__plugin_wealthink_Wealthink__resolve_holdings mcp__plugin_wealthink_Wealthink__list_portfolios mcp__plugin_wealthink_Wealthink__list_portfolio_holdings mcp__plugin_wealthink_Wealthink__get_my_usage
---

# Market context

Tools, the data model and how to read the map are in `wealthink-reference`.

A subject is moved by three rings of events:

1. **Its own stories**: `list_pool_company_stories(company=<ISIN or name>)`
   for a company; `list_pool_stories(part=…)` for an industry;
   `list_pool_stories(sector=…)` for a sector.
2. **Its industry's and sector's**: `list_pool_stories(part=…)` and
   `list_pool_stories(sector=…)`.
3. **The drivers reaching it**: `list_pool_driver_moves` (which drivers moved,
   which way, and whether other reports backed it: `day_check`), then
   `list_pool_knockons(part=…)` or `(sector=…)` for the effects that reached it
   and why.

`get_pool_node` gives one subject's neighbourhood in a call (its stories, what
moves it, what it moves). `trace_pool_chain` follows a path such as
`d:crude@72h,p:aviation@72h,c:INE646L01027@72h`. Neither counts as a story open.
Get node ids from `find_pool_node`.

Use the longest window the plan opens that fits the question (`get_my_usage` →
`windows`). Open the few stories that carry the answer, and join them into
threads through their links (`get_pool_story_timeline`) and knock-ons. The
value is in the joins: a cause the user didn't know, two headlines that are one
event, a driver behind several stories, or a knock-on that reaches their
company through its industry (say that last step is your inference). State the
direction of a driver's move when you describe its knock-on.

## A book of holdings

- **A saved portfolio** (`list_portfolios`): read its holdings
  (`list_portfolio_holdings`) and their assumptions; for monitoring, hand off
  to `portfolio-monitor`.
- **A list the user pastes**: `resolve_holdings`, then group the matched
  names by sector and part, and pull the part, sector and driver rings once
  per group rather than once per name. Then go to company stories only for the
  names with events. Say which holdings weren't matched (funds, unlisted).

## When the user has a view

Show what the map links to the subject, and say these are context, not
evidence for or against the view: don't call any part of the view "backed" or
"supported" by these stories. Then offer a thesis check in one line: the
statement, the window (`check_default_window` or one that fits) and its price
from `get_my_usage` → `check_prices`. Run it only as `thesis-check` says. Don't
call the view right or wrong. If there is no view in the question, don't offer
a check.

## Presenting it

Name each thread's labels and the window, and cite the headline behind each
claim. A
`not_confirmed` driver move or a `possible` knock-on is a lead, not a fact: say
so.
