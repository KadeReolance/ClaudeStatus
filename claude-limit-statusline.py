#!/usr/bin/env python3
"""
Claude Code Status Line

Displays the remaining Claude Code usage for:
- 5-hour session window
- 7-day weekly window

Includes:
- Colour usage bar
- Percentage remaining
- Countdown until reset
- Current context window usage

Requirements:
- Claude Code v1.2.80 or later
- Python 3.9+

Installation

1. Save this file somewhere, for example:

   ~/.claude/claude-limit-statusline.py

2. Configure Claude Code:

{
  "statusLine": {
    "type": "command",
    "command": "python3 /absolute/path/to/claude-limit-statusline.py"
  }
}

Notes

- Usage information only becomes available after the first model response.
- On plans without rate limit reporting, the script falls back gracefully.
- No external dependencies.

License: MIT
"""

import json
import sys
import time
from typing import Optional

GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
DIM = "\033[2m"
RESET = "\033[0m"

BAR_WIDTH = 10


def usage_bar(remaining: float) -> str:
    """Return a coloured usage bar representing remaining percentage."""
    filled = int(remaining * BAR_WIDTH / 100)

    if remaining >= 50:
        colour = GREEN
    elif remaining >= 20:
        colour = YELLOW
    else:
        colour = RED

    return (
        f"{colour}"
        f"{'█' * filled}"
        f"{'░' * (BAR_WIDTH - filled)}"
        f"{RESET}"
    )


def countdown(reset_time: float) -> str:
    """Return remaining time until reset."""
    seconds = max(0, int(reset_time - time.time()))
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    return f"{hours}h{minutes:02d}m"


def build_segment(label: str, window: Optional[dict]) -> Optional[str]:
    """Generate a formatted usage segment."""
    if not window:
        return None

    used = window.get("used_percentage")
    if used is None:
        return None

    remaining = max(0.0, 100.0 - float(used))

    output = (
        f"{label} "
        f"{usage_bar(remaining)} "
        f"{remaining:.0f}% left"
    )

    reset_time = window.get("resets_at")
    if reset_time:
        local_time = time.strftime("%H:%M", time.localtime(reset_time))
        output += (
            f" {DIM}"
            f"(resets in {countdown(reset_time)}, at {local_time})"
            f"{RESET}"
        )

    return output


def main() -> None:
    try:
        status = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        status = {}

    model = (
        status.get("model", {}).get("display_name")
        or "Claude"
    )

    context = (
        status.get("context_window", {})
        .get("used_percentage")
    )

    header = f"🤖 {model}"

    if context is not None:
        header += f" {DIM}| ctx {context:.0f}%{RESET}"

    limits = status.get("rate_limits") or {}

    five_hour = build_segment(
        "⏱ 5h",
        limits.get("five_hour"),
    )

    seven_day = build_segment(
        "📅 7d",
        limits.get("seven_day"),
    )

    if five_hour or seven_day:
        print(header)

        if five_hour:
            print(five_hour)

        if seven_day:
            print(seven_day)

    else:
        print(
            f"{header} "
            f"{DIM}| usage data pending first response…{RESET}"
        )


if __name__ == "__main__":
    main()