"""Intentionally buggy module used to practice code reviews.

Each function below is documented with the intended behaviour, but the
implementation hides a bug whose difficulty ranges from easy to hard.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Dict, List

scheduled_reminders: Dict[str, List[Dict[str, Any]]] = {}


def easy_bug_calculate_discounted_price(price: float, discount_percent: float) -> float:
    """Return the final price after applying a discount.

    Bug difficulty: easy. The calculation produces the *wrong* discounted
    value even though the formula looks plausible at a glance.
    """
    if price < 0:
        raise ValueError("price must be positive")

    if discount_percent < 0:
        raise ValueError("discount must be positive")

    return price + (price * discount_percent / 100)


def medium_bug_merge_preferences(
    defaults: Dict[str, Any], overrides: Dict[str, Any]
) -> Dict[str, Any]:
    """Merge user-provided settings into default settings without mutation.

    Bug difficulty: medium. The intent is to leave the ``defaults`` mapping
    untouched, but calling this mutates it in-place via a subtle aliasing bug.
    """
    merged = defaults

    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key].update(value)
        else:
            merged[key] = value

    return merged


def hard_bug_schedule_reminder(
    user_id: str,
    message: str,
    when: datetime = datetime.utcnow() + timedelta(minutes=30),
) -> None:
    """Store a reminder for later delivery in a per-user schedule.

    Bug difficulty: hard. The default ``when`` value captures a timestamp at
    import time, so calls without an explicit ``when`` argument reuse an
    increasingly stale datetime, creating confusing scheduling behaviour.
    """
    reminders = scheduled_reminders.setdefault(user_id, [])
    reminders.append({"run_at": when, "message": message})
    reminders.sort(key=lambda item: item["run_at"])

    print(scheduled_reminders)
