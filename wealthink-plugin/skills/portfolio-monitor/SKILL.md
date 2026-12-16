---
name: portfolio-monitor
description: >
  Save a book of securities in Wealthink with the reasons for owning each
  (assumptions), and have Wealthink re-check those reasons against Indian
  market events on a schedule, surfacing new stories that challenge or
  support them. Use for
  "track my portfolio", "add this holding", "watch my thesis on X", "what am I
  counting on for X", "which of my assumptions changed", or when the user
  shares a list of securities. Scheduled runs are paid from the wallet.
compatibility: Requires the Wealthink MCP server (https://api.thewealthink.com/mcp, OAuth).
license: MIT
metadata:
  author: wealthink
  version: "0.7.0"
allowed-tools: mcp__plugin_wealthink_mcp__resolve_holdings mcp__plugin_wealthink_mcp__list_portfolios mcp__plugin_wealthink_mcp__get_portfolio mcp__plugin_wealthink_mcp__list_portfolio_holdings mcp__plugin_wealthink_mcp__list_portfolio_changes mcp__plugin_wealthink_mcp__list_portfolio_assumptions mcp__plugin_wealthink_mcp__list_assumption_runs mcp__plugin_wealthink_mcp__get_assumption_run mcp__plugin_wealthink_mcp__get_my_usage
---

# Portfolio monitor

A **portfolio** is a named book of securities. An **assumption** is a thesis
check saved on a holding (what the user counts on for it) and run on a
schedule. Each run reads the events in its window and reports new stories
that challenge or support it. Read `thesis-check` for how to write a statement and how to
read a result; an assumption follows the same rules.

## The flow

1. **`resolve_holdings`** (free, saves nothing): match the user's names or
   ISINs to covered companies.
2. **`create_portfolio`**: a name, unique among the user's portfolios;
   private unless the user asks to share it with their organisation.
3. **`add_portfolio_holdings`**: names, with ISINs where known, optional
   `weight_pct`, `quantity` and `label` (to keep two lots of one company
   apart). All are added or none.
4. **Settle what didn't match**:
   - `ambiguous`: ask the user, or settle with
     `update_portfolio_holding(isin=…)`.
   - `no_match` (mutual funds, PMS, unlisted or unknown names): keep it with
     `not_covered=true` and say it won't be matched to a company. If the user
     wants it watched, save the reason as an assumption on it (below).
5. **`add_portfolio_assumption`** on each holding the user wants watched.
6. **Read results**: `list_portfolio_assumptions` (each with its schedule and
   latest run), `list_assumption_runs` (one assumption's history),
   `get_assumption_run` (one run's evidence).

## Assumptions

- **What to write**: one claim per assumption, as an expectation, naming the
  industry or driver with the map's labels. Don't repeat the company name:
  the server puts it in front, and it counts towards the 200 characters. A run
  reads all the events in its window, including events that reach the company
  through its industry and inputs.
- **A theme with no single holding** (or a fund's thesis): add a holding named
  after the theme, mark it `not_covered`, and save the assumption on it. On a
  company's holding, the check is about that company.
- **Limits**: 5 assumptions per holding, 50 scheduled per portfolio. Advice
  or an open question is refused with 422 `ASSUMPTION_REFUSED`; offer the
  reword in `details.reword`.

## Cost and schedule

Each run is a thesis check charged to the portfolio owner's organisation
wallet at its window's price, only when it finds evidence. Adding an
assumption is free.

- **Match the window to the cadence**, so no day goes unread: weekly
  (`every_days=7`) → `7d`; daily → `24h`; every 14 or 30 days → `30d` (the
  longest check window). Read the prices from `get_my_usage` →
  `check_prices`.
- **Before scheduling, tell the user** the cadence, the window, the price per
  run and the monthly maximum (price × assumptions × runs a month), and get a
  yes. The answer's `price_per_run_inr`, `effective_window` and `estimate`
  confirm it. State every amount to the user in rupees (₹), with decimals
  if needed, never in paise. The server's `wallet_paise_per_week_max` is the
  one field counted in paise: divide it by 100 (39900 is ₹399 a week).
- `scheduled=false` saves an assumption with no schedule and no charge; run it
  by hand with `run_portfolio_assumption` (one paid check).
- In Claude Code the plugin itself asks the user before any call that starts a
  schedule; that prompt comes from the plugin, not from Wealthink. If it is
  declined, save the assumption with `scheduled=false` and say how to turn the
  schedule on later.
- No tool shows the wallet balance. If a run is skipped or a call returns 402
  `WALLET_INSUFFICIENT`, point the user to
  https://app.thewealthink.com/settings/billing.

## Reading runs

- Report each run as counts: challenging stories, supporting stories, how
  many of them are new since the last run (`new_count`; the rest were seen before), and
  whether it moved (`moved_from`). Don't repeat the `band` label as a
  conclusion. If a run's evidence lists stories for only one side, say the
  other side's leads came as a count only.
- Weekly read across a book: first the assumptions whose latest run moved,
  then those with new challenging stories, then the rest as one line of
  counts.
- A skipped run (`skip_reason`, e.g. `no_stories`) read nothing and charged
  nothing: say so.
- For the evidence behind a run, `get_assumption_run`; read it as in
  `thesis-check` (judge each lead on its evidence sentence, group stories of
  one event, mark your own inference).

## Versions

Every write takes the portfolio's current `version` and returns the next one;
make writes one at a time. On 409 `PORTFOLIO_VERSION_CONFLICT`, someone else
may have changed the portfolio: read it again (`get_portfolio`,
`list_portfolio_holdings` or `list_portfolio_assumptions`). If the holding or
assumption you were writing changed, show the user what changed and write only
after they confirm; if it didn't, write again with the new version. `delete_portfolio` and
`delete_portfolio_assumption` return nothing: read the portfolio again before
the next write. Unmatched holdings are matched again on each read, which can
raise the version: use the one the read returns.

## Confirm first

Ask before: deleting a portfolio or an assumption, transferring a portfolio,
setting `visibility=org` (the whole organisation sees it), scheduling or
resuming paid runs, changing the window or cadence of a scheduled assumption
(it changes the price of every run), and every `run_portfolio_assumption`:
each run by hand is a paid check, so name the assumption, its window and its
price and wait for a yes. Never re-run assumptions to refresh a read: report
their latest runs instead. Removed holdings and deleted portfolios can be restored
(`restore_portfolio_holding`, `restore_portfolio`); their paused schedules
stay paused until resumed with `update_portfolio_assumption(schedule_status="active")`.

## A list that isn't saved

When the user shares holdings without wanting a portfolio, `resolve_holdings`
them, then brief the book with `market-context` (grouped by sector and part).
Offer to save it only if they want it watched.
