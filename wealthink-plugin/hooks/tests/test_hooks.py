#!/usr/bin/env python3
"""Tests for the Wealthink plugin hooks.

Run:  python3 hooks/tests/test_hooks.py

Stdlib only, no test framework — these run anywhere python3 does, including the
CI job in .github/workflows/validate.yml.

The schedule gate must `ask` before any call that starts or changes a paid
schedule (no such input may slip through as an allow), stay silent for calls
that start nothing, and never block on input it cannot parse. The matcher in
hooks.json must catch the tools under any Wealthink connector name.
"""
import json
import pathlib
import re
import subprocess
import sys

HOOKS = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS = HOOKS / "scripts"
PREFIX = "mcp__plugin_wealthink_Wealthink__"
ADD = PREFIX + "add_portfolio_assumption"
UPDATE = PREFIX + "update_portfolio_assumption"


def run(script: str, event) -> dict:
    """Feed an event to a hook and return its hookSpecificOutput ({} if silent)."""
    payload = event if isinstance(event, str) else json.dumps(event)
    result = subprocess.run(
        [sys.executable, str(SCRIPTS / script)],
        input=payload,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise AssertionError(f"{script} exited {result.returncode}: {result.stderr}")
    if not result.stdout.strip():
        return {}
    return json.loads(result.stdout)["hookSpecificOutput"]


CASES = []


def case(name):
    def register(fn):
        CASES.append((name, fn))
        return fn

    return register


@case("add_asks_and_shows_assumption")
def _():
    out = run("schedule_gate.py", {
        "tool_name": ADD,
        "tool_input": {"text": "Cement demand improves on infra spending", "window": "7d", "every_days": 7},
    })
    assert out["permissionDecision"] == "ask", out
    reason = out["permissionDecisionReason"]
    for needle in ("Cement demand improves", "every 7 days", "7d", "wallet"):
        assert needle in reason, (needle, reason)


@case("add_defaults_to_weekly")
def _():
    out = run("schedule_gate.py", {"tool_name": ADD, "tool_input": {"text": "Margins recover"}})
    assert out["permissionDecision"] == "ask", out
    assert "every 7 days" in out["permissionDecisionReason"], out


@case("add_unscheduled_is_silent")
def _():
    assert run("schedule_gate.py", {
        "tool_name": ADD, "tool_input": {"text": "Margins recover", "scheduled": False},
    }) == {}


@case("add_long_text_is_truncated")
def _():
    out = run("schedule_gate.py", {"tool_name": ADD, "tool_input": {"text": "x" * 500}})
    assert out["permissionDecision"] == "ask", out
    assert "x" * 201 not in out["permissionDecisionReason"], out
    assert "…" in out["permissionDecisionReason"], out


@case("add_missing_text_asks")
def _():
    out = run("schedule_gate.py", {"tool_name": ADD, "tool_input": {}})
    assert out["permissionDecision"] == "ask", out
    assert "could not read" in out["permissionDecisionReason"], out


@case("add_non_dict_input_asks")
def _():
    out = run("schedule_gate.py", {"tool_name": ADD, "tool_input": ["not", "a", "dict"]})
    assert out["permissionDecision"] == "ask", out


@case("add_other_connector_name_asks")
def _():
    for name in ("mcp__wealthink__add_portfolio_assumption",
                 "mcp__claude_ai_Thewealthink_MCP__add_portfolio_assumption"):
        out = run("schedule_gate.py", {"tool_name": name, "tool_input": {"text": "Margins recover"}})
        assert out["permissionDecision"] == "ask", (name, out)


@case("update_resume_asks")
def _():
    out = run("schedule_gate.py", {"tool_name": UPDATE, "tool_input": {"schedule_status": "active"}})
    assert out["permissionDecision"] == "ask", out


@case("update_cadence_asks")
def _():
    out = run("schedule_gate.py", {"tool_name": UPDATE, "tool_input": {"every_days": 1, "window": "24h"}})
    assert out["permissionDecision"] == "ask", out
    assert "every day" in out["permissionDecisionReason"], out


@case("update_window_change_asks")
def _():
    out = run("schedule_gate.py", {"tool_name": UPDATE, "tool_input": {"window": "30d"}})
    assert out["permissionDecision"] == "ask", out
    reason = out["permissionDecisionReason"]
    assert "30d" in reason and "price" in reason, reason
    assert reason.count("30d") == 1, reason


@case("update_auto_window_asks")
def _():
    out = run("schedule_gate.py", {"tool_name": UPDATE, "tool_input": {"auto_window": True}})
    assert out["permissionDecision"] == "ask", out
    assert "plan default" in out["permissionDecisionReason"], out


@case("update_pause_with_changes_still_asks")
def _():
    out = run("schedule_gate.py", {"tool_name": UPDATE, "tool_input": {
        "schedule_status": "paused", "every_days": 1, "window": "30d"}})
    assert out["permissionDecision"] == "ask", out
    reason = out["permissionDecisionReason"]
    for needle in ("every day", "30d", "stays paused"):
        assert needle in reason, (needle, reason)
    out = run("schedule_gate.py", {"tool_name": UPDATE, "tool_input": {
        "schedule_status": "off", "window": "30d"}})
    assert out["permissionDecision"] == "ask", out
    assert "30d" in out["permissionDecisionReason"] and "stays off" in out["permissionDecisionReason"], out


@case("update_pause_or_reword_is_silent")
def _():
    for tool_input in ({"schedule_status": "paused"}, {"schedule_status": "off"},
                       {"text": "New wording"}, {"auto_window": False}):
        assert run("schedule_gate.py", {"tool_name": UPDATE, "tool_input": tool_input}) == {}, tool_input


@case("thesis_check_is_not_gated")
def _():
    assert run("schedule_gate.py", {
        "tool_name": PREFIX + "run_pool_thesis_check", "tool_input": {"statement": "x"},
    }) == {}


@case("malformed_event_is_silent")
def _():
    assert run("schedule_gate.py", "{not json") == {}
    assert run("schedule_gate.py", "[1, 2]") == {}


@case("matcher_catches_any_wealthink_connector")
def _():
    hooks = json.loads((HOOKS / "hooks.json").read_text())
    matcher = hooks["hooks"]["PreToolUse"][0]["matcher"]
    for name in (ADD, UPDATE, "mcp__wealthink__add_portfolio_assumption",
                 "mcp__claude_ai_Thewealthink_MCP__update_portfolio_assumption"):
        assert re.fullmatch(matcher, name), (matcher, name)
    for name in (PREFIX + "run_pool_thesis_check", PREFIX + "list_portfolio_assumptions",
                 PREFIX + "delete_portfolio_assumption", "mcp__other__add_portfolio_assumption"):
        assert not re.fullmatch(matcher, name), (matcher, name)


@case("session_start_injects_context")
def _():
    out = run("session_start.py", {})
    assert out["hookEventName"] == "SessionStart", out
    ctx = out["additionalContext"]
    for needle in ("plugin:wealthink:Wealthink", "thesis-check", "portfolio-monitor", "market-context",
                   "check_prices", "wallet", "run_pool_thesis_check"):
        assert needle in ctx, (needle, ctx)
    for stale in ("weekly", "Starter", "coherence", "Pro and above"):
        assert stale not in ctx, (stale, ctx)


def main() -> int:
    failed = 0
    for name, fn in CASES:
        try:
            fn()
        except AssertionError as exc:
            failed += 1
            print(f"FAIL  {name}: {exc}")
        else:
            print(f"ok    {name}")
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
