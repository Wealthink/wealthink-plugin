---
name: market-pulse
description: >
  What's moving Indian markets right now: which sectors the last 24 hours of
  events helped or hurt, which macro drivers are behind it, and which stories
  are still developing, from Wealthink's linked event map. Use for "what's
  happening in the market today", "morning brief", "anything big today?".
compatibility: Requires the Wealthink MCP server (https://api.thewealthink.com/mcp, OAuth). Works with any MCP-capable agent.
license: MIT
metadata:
  author: wealthink
  version: "0.7.1"
allowed-tools: mcp__plugin_wealthink_Wealthink__get_pool_pulse mcp__plugin_wealthink_Wealthink__list_pool_stories mcp__plugin_wealthink_Wealthink__list_pool_driver_moves mcp__plugin_wealthink_Wealthink__get_pool_story mcp__plugin_wealthink_Wealthink__get_pool_stories mcp__plugin_wealthink_Wealthink__get_pool_article mcp__plugin_wealthink_Wealthink__get_pool_node mcp__plugin_wealthink_Wealthink__get_my_usage
---

# Market pulse

Tools, the data model and how to read the map are in `wealthink-reference`.

`get_pool_pulse` counts, per sector, the stories from the last 24 h that
report it helped or hurt, directly or through knock-ons. Lead with the most
one-sided sectors, and group them by the driver behind them
(`breakdown.driver_knockons`, or `list_pool_driver_moves(window="24h")` for
each driver's up and down count and direction): one driver often explains
several sectors. Say which way the driver moved ("crude fell, which helps
airlines and paints").

Several stories can report one event; count the event once. Read two to four
of the stories behind the biggest counts (`get_pool_stories` takes up to 10
ids) for the headlines and evidence. `get_pool_node` on a driver (`d:crude`)
shows everything it reached today without opening stories.

Present counts as counts of stories, not market moves, and cite the stories
you lean on by headline. If the pulse says `stale: true`, say the events may be out of date.
If the user wants index or price moves and you have web search, look them up
and label them as from the web. Close with what's still developing. If the user
has stated a view on something in the brief, offer a thesis check on it in
one line (see `thesis-check`); otherwise don't.
