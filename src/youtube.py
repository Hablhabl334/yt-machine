"""YouTube upload — Data API v3 with the forever refresh token.

The ONLY external API this machine uses. Env vars:
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN

Upload cost: 1,600 quota units (free tier: 10,000/day).
"""
from __future__ import annotations

import os
import time

from .utils import log

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
TOKEN_URI = "https://oauth2.googleapis.com/token"
UPLOAD_UNITS = 1600


def _credentials():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request

    cid = os.environ.get("YT_CLIENT_ID", "").strip()
    csec = os.environ.get("YT_CLIENT_SECRET", "").strip()
    rt = os.environ.get("YT_REFRESH_TOKEN", "").strip()
    if not (cid and csec and rt):
        raise RuntimeError(
            "missing YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN — "
            "add them as GitHub repo secrets (or a local .env) first")
    creds = Credentials(token=None, refresh_token=rt, client_id=cid,
                        client_secret=csec, token_uri=TOKEN_URI, scopes=SCOPES)
    creds.refresh(Request())
    return creds


def _service():
    from googleapiclient.discovery import build
    return build("youtube", "v3", credentials=_credentials(),
                 cache_discovery=False)


def upload(cfg: dict, video_path, meta: dict) -> str:
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload

    yt = _service()
    body = {
        "snippet": {
            "title": meta["title"],
            "description": meta["description"],
            "tags": meta["tags"],
            "categoryId": meta["categoryId"],
        },
        "status": {
            "privacyStatus": cfg.get("visibility", "public"),
            "selfDeclaredMadeForKids": False,
            "embeddable": True,
        },
    }
    media = MediaFileUpload(str(video_path), chunksize=8 * 1024 * 1024,
                            resumable=True, mimetype="video/mp4")

    request = yt.videos().insert(part="snippet,status", body=body,
                                 media_body=media)
    response = None
    retries = 0
    while response is None:
        try:
            status, response = request.next_chunk()
            if status:
                log(f"   upload: {int(status.progress() * 100)}%")
        except HttpError as e:
            if e.resp.status in (500, 502, 503) and retries < 3:
                retries += 1
                time.sleep(3 * retries)
                continue
            _explain(e)
            raise
        except OSError:
            time.sleep(5)
            continue

    video_id = response["id"]
    log(f"   ✓ uploaded: https://youtu.be/{video_id} "
        f"(visibility={cfg.get('visibility')})")
    return video_id


def _explain(e) -> None:
    code = getattr(getattr(e, "resp", None), "status", 0)
    msg = str(e).lower()
    if code == 403 and "quota" in msg:
        log("   ✗ daily quota exceeded (10,000 units). Retry after midnight Pacific.")
    elif code == 401:
        log("   ✗ auth failed — refresh token revoked? Re-run the auth flow.")
    elif code == 403 and "forbidden" in msg:
        log("   ✗ 403 forbidden — the OAuth app may be in Testing status or the")
        log("     account isn't a test user. Publish the app & re-check access.")
    else:
        log(f"   ✗ YouTube API error {code}: {str(e)[:300]}")


def channel_info() -> dict | None:
    """Small verification call (1 quota unit) — used by tools/check_token.py."""
    yt = _service()
    ch = yt.channels().list(part="snippet,statistics", mine=True).execute()
    items = ch.get("items", [])
    if not items:
        return None
    it = items[0]
    return {
        "name": it.get("snippet", {}).get("title", "?"),
        "subscribers": it.get("statistics", {}).get("subscriberCount", "?"),
        "videos": it.get("statistics", {}).get("videoCount", "?"),
        "views": it.get("statistics", {}).get("viewCount", "?"),
    }
