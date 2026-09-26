"""Captions — groups word timings into readable on-screen chunks.

A chunk is 1-4 words and never longer than ~1.6s: the classic Shorts
caption rhythm. Rendered as transparent PNGs by visuals.py.
"""
from __future__ import annotations


def build_chunks(words: list[dict], max_words: int = 4, max_len: float = 1.6) -> list[dict]:
    chunks: list[dict] = []
    cur: list[dict] = []
    for w in words:
        if cur:
            span = w["end"] - cur[0]["start"]
            too_long = span >= max_len or len(cur) >= max_words
            ends_sentence = cur[-1]["word"].rstrip().endswith((".", "!", "?", ","))
            if too_long or ends_sentence:
                chunks.append(_mk(cur))
                cur = []
        cur.append(w)
    if cur:
        chunks.append(_mk(cur))
    return chunks


def _mk(cur: list[dict]) -> dict:
    text = " ".join(w["word"] for w in cur).strip()
    return {"text": text, "start": cur[0]["start"], "end": cur[-1]["end"]}


def total_duration(chunks: list[dict], tail: float = 0.6) -> float:
    if not chunks:
        return 5.0
    return chunks[-1]["end"] + tail


def estimate(text: str, wps: float = 2.6) -> float:
    """Rough duration estimate (used before TTS runs)."""
    return max(4.0, len(text.split()) / wps + 1.0)
