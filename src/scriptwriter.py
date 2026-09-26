"""Script assembly — turns a bank topic into today's script.

100% deterministic + offline. The only "AI" here is good writing that was
banked in advance. Order of scenes is rotated by (cycle + day) so even a
second rotation of the same topic doesn't play identically.
"""
from __future__ import annotations

import datetime

from . import history
from .content_bank import BANK


def _day_number() -> int:
    return datetime.date.today().toordinal()


def pick_topic() -> dict:
    """Pick the next unused topic; reset the cycle when the bank is spent."""
    ids = [t["id"] for t in BANK]
    history.reset_if_complete(ids)
    used = history.used_ids()
    cycle = history.current_cycle()
    # offset start position per cycle so rotations begin at different topics
    order = (cycle - 1) * 7 % len(BANK)
    ordered = BANK[order:] + BANK[:order]
    for topic in ordered:
        if topic["id"] not in used:
            return topic
    # fallback (shouldn't happen): first topic
    return BANK[0]


def write_script(cfg: dict) -> dict:
    topic = pick_topic()
    scenes = list(topic["scenes"])

    # rotate scene order slightly per cycle/day (keeps hook + CTA fixed)
    if len(scenes) > 3:
        shift = (history.current_cycle() + _day_number()) % (len(scenes) - 2)
        middle = scenes[1:-1]
        middle = middle[shift:] + middle[:shift]
        scenes = [scenes[0]] + middle + [scenes[-1]]

    script = {
        "topic_id": topic["id"],
        "title": topic["title"],
        "hook": scenes[0],
        "scenes": scenes,
        "cta": cfg.get("engagement_question", "Comment below."),
    }
    return script
