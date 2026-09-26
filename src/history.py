"""Topic history — the machine never repeats itself.

data/history.json tracks which bank topics were used and when. When every
topic has been used, the cycle resets and the bank starts a fresh rotation
(scenes get a different order of presentation via the scriptwriter, so
repeat cycles still feel different).
"""
from __future__ import annotations

import datetime
import json

from .config import DATA_DIR, HISTORY_FILE


def _load() -> dict:
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {"cycle": 1, "used": {}}


def _save(data: dict) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_FILE.write_text(json.dumps(data, indent=1), encoding="utf-8")


def used_ids() -> set[str]:
    return set(_load()["used"].keys())


def current_cycle() -> int:
    return int(_load().get("cycle", 1))


def mark_used(topic_id: str) -> None:
    data = _load()
    data["used"][topic_id] = datetime.date.today().isoformat()
    _save(data)


def reset_if_complete(bank_ids: list[str]) -> None:
    """If every topic has been used, start a new cycle."""
    data = _load()
    if set(bank_ids) <= set(data["used"].keys()):
        data = {"cycle": int(data.get("cycle", 1)) + 1, "used": {}}
        _save(data)
