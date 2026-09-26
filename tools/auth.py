"""The connection-link tool — mints your forever refresh token.

HOW IT WORKS (3 steps, ~2 minutes):

  1. python tools/auth.py
     → prints a Google connection link (or use the one your assistant
       builds for you in chat)

  2. Open the link in a browser signed in with the Google account that
     OWNS your YouTube channel → click Allow.
     The browser then lands on a page like:
        http://localhost:1/?code=4/0AaaBbbCcc...
     That "dead" page is NORMAL. Copy the code (the part after code=
     and before any &) — or paste the whole URL to your assistant.

  3. python tools/auth.py --exchange PASTE_THE_CODE_HERE
     → exchanges it for a refresh token. That token runs forever
     (the OAuth app must be PUBLISHED to production — see
     YOUTUBE-API-SETUP.md).

Credentials can come from client_secret.json (downloaded from Google
Cloud) or from env vars YT_CLIENT_ID / YT_CLIENT_SECRET.
"""
from __future__ import annotations

import argparse
import json
import sys

import requests

SCOPES = ("https://www.googleapis.com/auth/youtube.upload "
          "https://www.googleapis.com/auth/youtube.readonly")
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
REDIRECT = "http://localhost:1"          # loopback: the code lands in the address bar


def _creds(secret_path: str) -> tuple[str, str]:
    if secret_path:
        data = json.load(open(secret_path))
        installed = data.get("installed") or data.get("web") or {}
        return installed["client_id"], installed["client_secret"]
    import os
    cid = os.environ.get("YT_CLIENT_ID", "")
    csec = os.environ.get("YT_CLIENT_SECRET", "")
    if not (cid and csec):
        print("Need --client-secret client_secret.json (from Google Cloud) "
              "or YT_CLIENT_ID + YT_CLIENT_SECRET env vars")
        sys.exit(1)
    return cid, csec


def connection_link(cid: str) -> str:
    from urllib.parse import urlencode
    return AUTH_URL + "?" + urlencode({
        "client_id": cid,
        "redirect_uri": REDIRECT,
        "response_type": "code",
        "scope": SCOPES,
        "access_type": "offline",
        "prompt": "consent",
    })


def exchange(cid: str, csec: str, code: str) -> dict:
    code = code.strip()
    if "code=" in code:                  # user pasted the whole redirect URL
        from urllib.parse import urlparse, parse_qs
        q = parse_qs(urlparse(code).query)
        code = q.get("code", [code])[0]
    r = requests.post(TOKEN_URL, data={
        "code": code,
        "client_id": cid,
        "client_secret": csec,
        "redirect_uri": REDIRECT,
        "grant_type": "authorization_code",
    }, timeout=30)
    if r.status_code != 200:
        print(f"exchange failed ({r.status_code}): {r.text[:300]}")
        print("hint: codes are single-use and expire in ~10 minutes — "
              "open the link again and copy a fresh code")
        sys.exit(1)
    return r.json()


def main() -> int:
    ap = argparse.ArgumentParser(description="OAuth connection-link helper")
    ap.add_argument("--client-secret", default="client_secret.json",
                    help="client_secret JSON downloaded from Google Cloud")
    ap.add_argument("--exchange", metavar="CODE",
                    help="exchange this authorization code for tokens")
    args = ap.parse_args()

    cid, csec = _creds(args.client_secret)

    if args.exchange:
        tokens = exchange(cid, csec, args.exchange)
        rt = tokens.get("refresh_token")
        print("\n" + "=" * 64)
        if rt:
            print("Add these 3 GitHub repo secrets (Settings → Secrets → Actions):")
            print(f"  YT_CLIENT_ID      = {cid}")
            print(f"  YT_CLIENT_SECRET  = {csec}")
            print(f"  YT_REFRESH_TOKEN  = {rt}")
            print("=" * 64)
            print("⚠ never commit these to the repo — repo secrets only.")
        else:
            print("no refresh token returned (app already authorized once?)")
            print("re-open the link and pick the account again to force consent.")
        return 0

    link = connection_link(cid)
    print("\n🔗 CONNECTION LINK — open this in your browser:\n")
    print(link)
    print("\n1. sign in with the Google account that OWNS the channel")
    print("2. click Allow")
    print("3. the browser will show a dead localhost page — NORMAL.")
    print("   copy the code from the address bar (after code=, before &)")
    print("4. run:  python tools/auth.py --exchange THE_CODE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
