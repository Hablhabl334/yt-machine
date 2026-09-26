# 🤖 THE MACHINE

**One YouTube channel. One machine. Zero APIs — except YouTube and GitHub.**

Every day, on GitHub's servers, for free, forever:

1. 🧠 picks a topic from its **offline content bank** (30 banked scripts — no AI, no API)
2. 🎙️ records a **neural voiceover** (free Edge-TTS, no key)
3. 💬 burns **timed captions** (word-synced, Shorts-style)
4. 🎨 renders a **1080×1920 Short** — gradient background, Ken Burns zoom, bokeh
5. 🎵 mixes a **locally-synthesized ambient track** (numpy — zero copyright risk)
6. 🚀 uploads to YouTube with the **forever refresh token**
7. 🗃️ remembers the topic — **never repeats itself** (data/history.json)

## The only credentials it ever needs

| Service | Credential | Where |
|---|---|---|
| YouTube Data API v3 | `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` | GitHub repo secrets |
| GitHub | the repo itself + Actions | already there |

No Gemini. No OpenAI. No API keys. No accounts. No cost.

## Setup (once — ~10 minutes)

Follow **[YOUTUBE-API-SETUP.md](YOUTUBE-API-SETUP.md)** — the exact
click-by-click ritual that ends with a refresh token that **runs forever**
(publish the OAuth app to production with your website URL in the branding
section — that's the trick).

## Run it

The schedule runs itself daily at 17:00 UTC (GitHub Actions cron).
Manual runs:

- **Actions → daily-short → Run workflow** — render + upload now
  (tick *dry run* to preview without uploading)
- **Actions → verify-token → Run workflow** — is my token still alive?
- Locally: `python main.py --dry-run`

## Make it yours

Everything lives in **channel.yaml** — channel name, voice, colors,
caption size, hashtags, visibility, posting time (in the workflow's cron).

Swap the niche: edit `src/content_bank.py` (30 topics = 30 days of
content; the machine rotates and re-shuffles them after a full cycle).

## Repo layout

```
channel.yaml              the channel's DNA
main.py                   the pipeline (topic → video → upload)
src/content_bank.py       the offline brain (30 banked scripts)
src/history.py            never-repeat memory
src/tts.py                voice (Edge-TTS, free)
src/visuals.py            background + captions (Pillow)
src/music.py              ambient track (numpy, copyright-free)
src/assemble.py           ffmpeg renderer (~20 s per video)
src/youtube.py            the ONLY API call: the upload
tools/auth.py             OAuth connection-link helper
tools/check_token.py      credential verifier
.github/workflows/        daily-short.yml (schedule) + verify-token.yml
```
