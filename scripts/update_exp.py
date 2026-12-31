#!/usr/bin/env python3
"""Refresh the static EXP fallback value inside it-ahmadi.svg.

The SVG itself also contains a small JavaScript timer that ticks every second
when the SVG is rendered in an environment where scripts are allowed. GitHub
serves README images through <img>/camo (scripts disabled), so this script
keeps the static fallback (years / months / days) up to date via GitHub Actions.
"""
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

# Experience start date (UTC). Change this if needed.
START = datetime(2017, 4, 17, tzinfo=timezone.utc)

SVG = Path(__file__).resolve().parent.parent / "it-ahmadi.svg"
PATTERN = re.compile(r'(<tspan\b[^>]*\bid="exp-timer"[^>]*>)(.*?)(</tspan>)')


def elapsed(now: datetime) -> str:
    y = now.year - START.year
    m = now.month - START.month
    d = now.day - START.day
    if d < 0:
        prev_month_last = (now.replace(day=1) - timedelta(days=1)).day
        d += prev_month_last
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return f"+{y}y {m}m {d}d"


def main() -> None:
    now = datetime.now(timezone.utc)
    value = elapsed(now)
    text = SVG.read_text(encoding="utf-8")
    new_text, n = PATTERN.subn(lambda mo: mo.group(1) + value + mo.group(3), text)
    if n != 1:
        raise SystemExit(f"expected exactly one #exp-timer span, found {n}")
    if new_text != text:
        SVG.write_text(new_text, encoding="utf-8", newline="")
        print(f"updated exp-timer to {value}")
    else:
        print(f"exp-timer already up to date: {value}")


if __name__ == "__main__":
    main()
