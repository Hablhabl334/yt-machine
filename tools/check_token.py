#!/usr/bin/env python3
"""Verify the forever token — "does my connection still work?"

  python tools/check_token.py

Exit codes: 0 = verified OK (or nothing to check), 1 = broken.
Costs 1 quota unit. Reads env vars / .env / machine.env.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
TOKEN_URL = "https://oauth2.googleapis.com/token"
CHANNELS_URL = "https://www.googleapis.com/youtube/v3/channels"
SCOPES = "https://www.googleapis.com/auth/youtube.readonly"


def load_env() -> None:
    for name in ("machine.env", ".env"):
        p = ROOT / name
        if not p.exists():
            continue
        for line in p.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, _, v = line.partition("=")
                if k.strip() and not os.environ.get(k.strip()):
                    os.environ[k.strip()] = v.strip()


def main() -> int:
    load_env()
    cid = os.environ.get("YT_CLIENT_ID", "").strip()
    csec = os.environ.get("YT_CLIENT_SECRET", "").strip()
    rt = os.environ.get("YT_REFRESH_TOKEN", "").strip()

    if not (cid and csec and rt):
        print("no credentials found — nothing to verify yet "
              "(add YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN)")
        return 0

    r = requests.post(TOKEN_URL, data={
        "grant_type": "refresh_token", "refresh_token": rt,
        "client_id": cid, "client_secret": csec,
    }, timeout=30)
    if r.status_code != 200:
        err = ""
        try:
            err = r.json().get("error", "")
        except Exception:
            err = r.text[:200]
        if err == "invalid_client":
            print("❌ invalid_client — client ID/secret wrong")
        elif err == "invalid_grant":
            print("❌ invalid_grant — token revoked/expired (Testing status?")
            print("   Fix: OAuth consent screen → PUBLISH APP, then re-run "
                  "tools/auth.py for a new token.")
        else:
            print(f"❌ token endpoint {r.status_code}: {err}")
        return 1

    at = r.json().get("access_token", "")
    api = requests.get(CHANNELS_URL,
                       params={"part": "snippet,statistics", "mine": "true"},
                       headers={"Authorization": f"Bearer {at}"}, timeout=30)
    if api.status_code != 200:
        print(f"❌ YouTube API {api.status_code}: {api.text[:200]}")
        return 1
    items = api.json().get("items", [])
    if not items:
        print("❌ token works but this account has no YouTube channel")
        return 1
    it = items[0]
    s = it.get("statistics", {})
    print(f"✅ token verified — channel: {it['snippet']['title']} | "
          f"subs: {s.get('subscriberCount', '?')} | "
          f"videos: {s.get('videoCount', '?')} | "
          f"views: {s.get('viewCount', '?')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
