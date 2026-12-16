#!/usr/bin/env python3
"""Wealthink schedule gate: PreToolUse backstop for paid portfolio schedules.

A scheduled assumption runs a paid thesis check every few days from the
organisation's wallet, so starting one asks first. One-off thesis checks are
not gated: the `thesis-check` skill confirms the first one in a conversation.
Outside Claude Code this hook does not run and the `portfolio-monitor` skill is
the guarantee.

Scoped by the hooks.json matcher to `add_portfolio_assumption` and
`update_portfolio_assumption` on any Wealthink connector.

Decision rule:
- add_portfolio_assumption: ask, unless `scheduled` is false (saved, no runs).
- update_portfolio_assumption: ask when it turns a schedule on
  (`schedule_status` "active") or changes the cadence (`every_days`); else silent.
- Unreadable input or another tool: silent, never blocking; the client's own
  permission prompt still applies.
"""
import json
import sys

MAX_SHOWN = 200


def shown(text) -> str:
    if not isinstance(text, str) or not text.strip():
        return ""
    text = text.strip()
    return text[:MAX_SHOWN] + "…" if len(text) > MAX_SHOWN else text


def cadence(every) -> str:
    return "every day" if every == 1 else f"every {every} days"


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    if not isinstance(data, dict):
        return

    tool_name = data.get("tool_name")
    tool_name = tool_name if isinstance(tool_name, str) else ""
    tool_input = data.get("tool_input")
    if not isinstance(tool_input, dict):
        tool_input = {}

    every = tool_input.get("every_days")
    window = tool_input.get("window")

    if tool_name.endswith("__add_portfolio_assumption"):
        if tool_input.get("scheduled") is False:
            return
        if every is None:
            every = 7
        text = shown(tool_input.get("text"))
        subject = f'the assumption "{text}"' if text else "an assumption this hook could not read"
        action = f"This schedules {subject} to run {cadence(every)}"
    elif tool_name.endswith("__update_portfolio_assumption"):
        if tool_input.get("schedule_status") != "active" and every is None:
            return
        if every is not None:
            action = f"This sets an assumption to run {cadence(every)}"
        else:
            action = "This turns on an assumption's schedule"
    else:
        return

    if isinstance(window, str) and window:
        action += f", reading the last {window} of events each time"

    reason = (
        f"{action}. Each run is a Wealthink thesis check paid from your "
        "organisation's wallet at its window's price, only when it finds "
        "evidence. Proceed?"
    )

    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "ask",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )


if __name__ == "__main__":
    main()
