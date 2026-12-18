---
name: thesis-check
description: >
  Find the risk and opportunity leads in recent Indian market events for one
  view, thesis or reason for shorting or going long on a security: Wealthink's Thesis Check reads
  every story in the window and returns those that challenge or support the
  statement, including indirect, value-chain evidence. Use when the user
  states a view ("I think rate cuts will lift NBFC margins"), asks whether the
  events back it or what could break it, or asks about past checks. Each check
  is paid from the organisation's wallet; reading past checks is free.
compatibility: Requires the Wealthink MCP server (https://api.thewealthink.com/mcp, OAuth).
license: MIT
metadata:
  author: wealthink
  version: "0.7.0"
allowed-tools: mcp__plugin_wealthink_mcp__list_pool_thesis_checks mcp__plugin_wealthink_mcp__get_pool_thesis_check mcp__plugin_wealthink_mcp__get_pool_thesis_check_evidence mcp__plugin_wealthink_mcp__get_my_usage mcp__plugin_wealthink_mcp__list_pool_driver_moves mcp__plugin_wealthink_mcp__list_pool_stories
---

# Thesis Check

The core of Wealthink. The user states a view; the check reads every story in
the window and keeps those that bear on that one statement, even indirectly.
The result is **leads to investigate, not a verdict**: stories that
**challenge** the statement and stories that **support** it. Neither side is
a risk or an opportunity in itself: that depends on the user's position. A
challenge can be a risk to a security they hold, or an opportunity if they are
short or weighing an entry. Call them challenging and supporting stories.
Only when the user has told you their position, say what a story may mean for
it, and mark that as your reading.

Tools and the data model: `wealthink-reference`; payload sample in its
`references/data-model.md`.

## Cost

Every plan can run checks, for any window in `check_windows`. Each check is
charged to the organisation's wallet at its window's price, and only when it
finds evidence. Read `get_my_usage`: `check_prices`, `check_default_window`,
`check_windows` and `wallet`. Never quote a price from memory.

The price is the whole charge: GST was paid once, when the wallet was loaded,
and a check never adds it. `wallet.balance_inr` is what the organisation can
spend now; `granted_inr` is the part of it Wealthink granted, spent first and
gone after `granted_expires_at` (money paid in, `paid_in_inr`, never expires).
`held_inr` is held for checks still running. Say "wallet balance", not
"credits", unless you mean the granted part.

## When to run one

- When the user states or implies a view, offer a check in one line: the
  statement as you would write it, the window and its price.
- **Before the first paid check in a conversation, wait for the user's yes** to
  the statement, window and price. After that, for further checks in the same
  conversation, state the statement, window and price, then run. When you
  call the tool, say in your own words that the user confirmed that price:
  an app's approval prompt (claude.ai, ChatGPT) reads it.
- Never offer a check on a plain "what's happening" question with no view in
  it, not even as "if you hold a view, I can check it".
- If the user already has a check on that view (`list_pool_thesis_checks`),
  read it with `get_pool_thesis_check` before offering a new one.

## Writing the statement

- One claim per check. Split a compound view into separate checks; each is
  charged separately, and so is a reword.
- An expectation, not a question or an instruction: "X will…", "X stays
  above…". Buy/sell advice, a price target, a bare name or an open question is
  refused, uncharged, with a reword in the error: offer it.
- Name the industry or driver with the map's own labels: "Paints", "Airlines",
  "NBFCs and lenders", "Crude oil". The allowed values are the `part`,
  `sector` and `driver` parameters of `list_pool_stories`.
- State the direction: "Falling crude oil will widen refining margins", not
  "Crude oil affects refiners".
- **Pass only `statement` and `window`. Don't pass `company_isin`, even when
  the view is about one company.** Most of the value is in indirect hits:
  events on the company's industry, inputs, customers and drivers that never
  name it. With `company_isin`, only stories tagging that company are read
  (often a handful instead of a thousand), so those value-chain leads are
  lost. Name the company, or better its industry or driver, in the statement
  instead. Pass it only if the user explicitly asks to limit the check to
  stories naming that company, and tell them what that leaves out.

## Reading the result

1. **`about`**: the nodes the statement was read as naming. If the
   statement's subject is missing, say the check wasn't anchored on it and
   offer a reword that names it.
2. **`by_strength` first.** Strength is how directly a story bears on the
   statement, not how much it matters. Low strength holds the indirect,
   value-chain leads, which are often the useful ones: read them.
3. **Totals count stories, not events.** Several stories can report one event.
   Group them, count the event once, and say "n reports". Don't headline the
   raw `challenge` / `support` totals or the `counts` string.
4. **Read each lead's `evidence` sentence.** Don't drop a lead because its
   strength is low: it is usually an indirect hit. If a lead's evidence reads
   the opposite way to its side, keep it there and offer to report it
   (`submit_feedback`).
5. **`reasoning`** says what the story does to its nodes, not its link to the
   statement. The link is your reading: mark it as your inference.
6. **Few or no leads** means no leads in this window, not that the view is
   safe. If the window holds stories on the statement's driver or industry that
   the check didn't return (`list_pool_driver_moves`, `list_pool_stories`),
   show them as context, labelled as such, and offer a reworded check or a
   longer window with its price.

## Presenting it

- If the result says it's shown as a Wealthink card, don't restate it: add a
  sentence or two, and flag a missed subject. If the user says they see no
  card, present it in full.
- Otherwise lead with what was read (stories, window, scope) and `by_strength`.
- Then the challenging stories and the supporting stories, each grouped by
  event: up to 3 a side, indirect ones included, and offer the rest. Give
  strength as Direct, Clear or Indirect (high, medium, low).
- Then interpret the result for the user in their context (their position,
  holdings or question), marked as your reading.
- Card or not: say what was charged (`charged_inr`; nothing when `null`).
- Never call the view right or wrong, and never say the events lean for or
  against it.

## Errors

- **402 `WALLET_INSUFFICIENT`**: nothing ran and nothing was charged. Tell the
  user the wallet needs a top-up at https://app.thewealthink.com/settings/billing,
  and that a shorter window costs less. Don't retry.
