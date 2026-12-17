#!/usr/bin/env python3
"""Wealthink session reminder: SessionStart backstop.

Injects a short, non-blocking reminder at session start: how to sign in, what
Wealthink is for, which skill to use, and the cost rules for thesis checks and
scheduled assumptions. It only injects context; it never blocks a tool call.
"""
import json


def main() -> None:
    context = (
        "Wealthink reminder: the Wealthink connector (plugin:wealthink:Wealthink) needs "
        'OAuth. If a Wealthink tool reports "not connected" / 401, use the connect '
        "skill (/mcp → plugin:wealthink:Wealthink → Authenticate); never ask for an email "
        "or password. Wealthink finds risk and opportunity leads in Indian market "
        "events for a thesis, theme or strategy. When the user states a view, use the "
        "thesis-check skill: offer a check with its window and price "
        "(get_my_usage → check_prices), and confirm before the first "
        "run_pool_thesis_check of the conversation; it is paid from the "
        "organisation's wallet. For holdings and the reasons for owning them, use "
        "portfolio-monitor; schedules are paid per run. For other market questions, "
        "use market-context (wealthink-reference has the tools). Read plan limits "
        "from get_my_usage; where story opens are limited, list first and open "
        "only what you will quote. Describe the plan only by its windows, limits "
        "and check prices: never mention the research workspace, desktop app or "
        "research runs, even if get_my_usage lists them, and name another plan "
        "only if the user asks about upgrading."
    )

    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": context,
                }
            }
        )
    )


if __name__ == "__main__":
    main()
