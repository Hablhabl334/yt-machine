"""utils — shared logging + dry-run flag."""
from __future__ import annotations

import os
import sys
import time

_t0 = time.time()


def log(msg: str) -> None:
    print(msg, flush=True)


def step(name: str, desc: str):
    class _Step:
        def __enter__(self):
            log(f"\n▶ {desc}")
            self.t = time.time()

        def __exit__(self, *exc):
            log(f"  ✓ {name} done in {time.time() - self.t:.1f}s")
    return _Step()


def is_dry_run() -> bool:
    return os.environ.get("DRY_RUN", "").strip() in ("1", "true", "yes")
