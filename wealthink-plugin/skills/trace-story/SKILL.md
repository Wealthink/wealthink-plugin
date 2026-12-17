---
name: trace-story
description: >
  Follow one Indian market story or chain through Wealthink's linked event map:
  what caused it, what happened next, and which industries and companies it
  reaches through knock-on effects. Use for "why is this happening", "how did
  we get here", "what came of it", "how does crude reach IndiGo", "how does
  this affect X".
compatibility: Requires the Wealthink MCP server (https://api.thewealthink.com/mcp, OAuth). Uses the agent's own web search when available.
license: MIT
metadata:
  author: wealthink
  version: "0.7.1"
allowed-tools: mcp__plugin_wealthink_Wealthink__get_pool_story_timeline mcp__plugin_wealthink_Wealthink__get_pool_story mcp__plugin_wealthink_Wealthink__get_pool_stories mcp__plugin_wealthink_Wealthink__get_pool_article mcp__plugin_wealthink_Wealthink__list_pool_stories mcp__plugin_wealthink_Wealthink__list_pool_company_stories mcp__plugin_wealthink_Wealthink__list_pool_knockons mcp__plugin_wealthink_Wealthink__find_pool_node mcp__plugin_wealthink_Wealthink__get_pool_node mcp__plugin_wealthink_Wealthink__trace_pool_chain mcp__plugin_wealthink_Wealthink__list_pool_driver_moves
---

# Trace a story

Tools, the data model and how to read the map are in `wealthink-reference`.

**One story's causes and consequences.** Find the story with
`list_pool_stories`, then call `get_pool_story_timeline(story_id)`: it walks
*follows from* back (the cause) and *followed by* forward (what came next),
oldest first, with each step's companies and driver moves, and lists similar
stories apart. It doesn't count as a story open. Open a step with
`get_pool_story` only when you need its articles or evidence.

**A path through the map** ("how does crude reach IndiGo"): get the node ids
with `find_pool_node`, then `trace_pool_chain(chain="d:crude@72h,p:aviation@72h,c:INE646L01027@72h")`.
It returns each step's stories tagged against the first node, `next_hops` to
go further, and `app_url`. `get_pool_node` shows one node's links in and out.
Neither counts as a story open.

Knock-ons are Wealthink's reasoning and end at an industry; a step from the
industry to one company is your inference, so say so. Their "helps" / "hurts"
follows the driver's move: check its direction (`list_pool_driver_moves`)
and state it.

Present it as a short timeline or chain, each step with its headline and how
it joins (`follows` / `followed_by` / `related`, or the knock-on's reason),
then the reach, then what's still open. Give `app_url` when you walked the
graph. A `note` saying linked stories were left out means they are older than
the plan shows; if you have web search, fill the missing step from the web and
mark it as such. If the user holds a view the chain bears on, offer a thesis
check in one line (see `thesis-check`).
