# 🎯 YouTube API — the exact setup (forever refresh token)

~10 minutes, once. Ends with a token that never expires.

> **The one fact that matters:**
>
> | OAuth consent screen status | Refresh token lifetime |
> |---|---|
> | Testing | dies after **7 days** |
> | **In production** (published) | **runs forever** |
>
> Publishing requires an app home page + privacy policy in branding.
> Yours are already live:
> - Home page: `https://hablhabl334.github.io`
> - Privacy policy: `https://hablhabl334.github.io/privacy.html`

---

## 1. Google Cloud project (5 min)

1. Go to **https://console.cloud.google.com** with the Gmail that owns
   your YouTube channel.
2. Top bar → project picker → **New project** → name: `yt-machine` →
   **Create** → make sure it's selected in the top bar.
   (Skip billing if asked — the free 10,000 units/day quota needs none.)
3. **https://console.cloud.google.com/apis/library** → search
   **YouTube Data API v3** → **Enable**.

## 2. OAuth consent screen (where the branding URL goes)

**APIs & Services → OAuth consent screen** (or "Google Auth Platform"):

| Field | Enter |
|---|---|
| App name | `Fact Machine` (anything) |
| User support email | your Gmail |
| Audience / user type | **External** |
| **App home page** | `https://hablhabl334.github.io` |
| **App privacy policy** | `https://hablhabl334.github.io/privacy.html` |
| Authorized domain | `hablhabl334.github.io` |
| Developer contact | your Gmail |

Then:
- **Scopes** → add `…/auth/youtube.upload` and `…/auth/youtube.readonly`
- **Test users** → **+ Add users** → your own Gmail
- Back on the summary page →

### 🚀 THE FOREVER STEP — PUBLISH APP

**PUBLISH APP → Confirm.** The status must read **In production**.

- "Verification required" warning? **Ignore it.** Verification matters
  only for apps with 100+ external users — you are the only user.
- If it stays in Testing, tokens die after 7 days.

## 3. OAuth client (2 min)

**APIs & Services → Credentials → + Create credentials → OAuth client ID**:

| Field | Enter |
|---|---|
| Application type | **Desktop app** |
| Name | `yt-machine` |

→ **Create** → **Download JSON**. The file contains your
`client_id` and `client_secret`.

## 4. Mint the forever token

**With your assistant (preferred — they do the rest):**

1. Send your assistant the `client_id` and `client_secret`.
2. They build the **connection link** and send it to you.
3. Open the link → sign in with the channel's Gmail → **Allow**
   (if warned "app isn't verified": Advanced → Go to app → Allow).
4. The browser lands on a dead `localhost` page — **that's normal**.
   Copy the code from the address bar (the part after `code=`).
5. Send the code to your assistant — they exchange it, set the GitHub
   secrets, and turn on the schedule. Done.

**Or fully locally:**

```bash
pip install -r requirements.txt
python tools/auth.py --client-secret client_secret_xxx.json
# → open the printed link → Allow → copy the code from the address bar
python tools/auth.py --client-secret client_secret_xxx.json --exchange THE_CODE
# → prints the refresh token
```

Then add the three GitHub repo secrets:
**Settings → Secrets and variables → Actions:**

```
YT_CLIENT_ID     = ...apps.googleusercontent.com
YT_CLIENT_SECRET = ...
YT_REFRESH_TOKEN = 1//0g...   (minted AFTER you clicked PUBLISH APP)
```

## 5. Prove it works

**Actions → verify-token → Run workflow.**
Green ✅ with your channel name = the forever token is alive.
**Actions → daily-short → Run workflow** = your first Short goes live.

## When the token dies (and how to avoid it)

It lives **forever** as long as:
1. it's used at least once every 6 months (the daily schedule does that),
2. you don't revoke it (Google account → Security → Third-party access),
3. you don't flip the consent screen back to **Testing**,
4. you don't delete the Google Cloud project,
5. you don't change the Google account password (if a 401 ever appears,
   just re-run the auth flow — 2 minutes).

Quota: 1 upload/day = 1,600 of your free 10,000 daily units. Nothing else
costs quota except the 1-unit verify call.
