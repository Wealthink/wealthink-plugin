# Wealthink hooks

These hooks enforce in Claude Code what the skills already say in prose. They
are a backstop: every rule here is also in a skill, so it still holds where
hooks don't run (Cowork, ChatGPT, Codex, or a hand-configured server).

| Hook | Event | Matcher | Effect |
|------|-------|---------|--------|
| Session reminder | `SessionStart` | `startup\|resume` | Injects a non-blocking reminder: sign in via `/mcp` (never by password), use `thesis-check` when the user states a view (offer with window and price, confirm the first check in a conversation), `portfolio-monitor` for holdings, `market-context` for other questions, and read limits from `get_my_usage`. |
| Schedule gate | `PreToolUse` | `mcp__.*[Ww]ealthink.*__(add\|update)_portfolio_assumption` | Asks before an assumption starts or changes a paid schedule, quoting the assumption (truncated at 200 characters), its cadence and window: `add_portfolio_assumption` unless `scheduled` is false, and `update_portfolio_assumption` when it sets `schedule_status` to `active`, sets `every_days`, or changes the window each run reads (`window`, `auto_window`), since that changes the price of every run. A call that also pauses or stops the schedule still asks if it changes cadence or window. Calls that only pause, stop or reword, and unparseable input, stay silent rather than blocking. |

One-off thesis checks (`run_pool_thesis_check`) are not gated: the
`thesis-check` skill confirms the statement, window and price before the first
check in a conversation.

The matcher catches the tools under any Wealthink connector name: the bundled
`mcp__plugin_wealthink_Wealthink__`, a hand-configured `mcp__wealthink__`, or a
claude.ai connector.

Tests: `python3 hooks/tests/test_hooks.py` (stdlib only; also run in CI).
