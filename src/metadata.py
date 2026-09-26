"""Title / description / tags — template-based, fully offline."""
from __future__ import annotations

import random

TITLE_PATTERNS = [
    "{title} 🤯 #shorts",
    "{title} — wait until the end 😳",
    "Did you know: {title} 🧠",
    "{title} (yes, really) 🔥 #shorts",
    "This can't be real: {title} 😱",
]


def build_metadata(cfg: dict, script: dict, rng: random.Random) -> dict:
    pattern = rng.choice(TITLE_PATTERNS)
    title = pattern.format(title=script["title"])[:95]

    hashtags = " ".join(cfg.get("hashtags", [])[:6])
    description = (
        f"{script['hook']}\n\n"
        f"{cfg.get('description_cta', '')}\n\n"
        f"{hashtags}"
    )[:4800]

    tags = ([w for w in script["title"].lower().split() if len(w) > 3]
            + ["facts", "did you know", "shorts", "amazing facts",
               "mind blowing", "daily facts"])[:25]

    return {"title": title, "description": description, "tags": tags,
            "categoryId": cfg.get("category_id", "27")}
