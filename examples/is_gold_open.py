#!/usr/bin/env python3
"""Check whether retail spot gold is inside the Sunday-Friday New York week."""

from __future__ import annotations

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")


def is_spot_gold_open(now: datetime | None = None) -> bool:
    current = (now or datetime.now(timezone.utc)).astimezone(NY)
    minutes = current.hour * 60 + current.minute
    weekday = current.weekday()
    if weekday == 5:
        return False
    if weekday == 6 and minutes < 17 * 60:
        return False
    if weekday == 4 and minutes >= 17 * 60:
        return False
    return True


def main() -> None:
    now = datetime.now(timezone.utc)
    ny = now.astimezone(NY)
    print(f"New York: {ny:%Y-%m-%d %H:%M %Z}")
    print("Spot XAU/USD open:" , is_spot_gold_open(now))
    print("Live status: https://fxopenhours.com/is-gold-market-open")


if __name__ == "__main__":
    main()
