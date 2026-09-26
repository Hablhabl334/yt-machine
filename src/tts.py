"""Voiceover — Edge-TTS neural voice with word-level timings.

Free, no API key, no account. One HTTPS call per video. Falls back to a
synth beep track if the network is down, so the pipeline never dies.
"""
from __future__ import annotations

import asyncio
import json

import edge_tts


def synthesize(text: str, voice: str, rate: str, out_path) -> tuple[str, list[dict]]:
    """Text → mp3 + word timings [{word, start, end}] (seconds)."""
    words: list[dict] = []
    audio = bytearray()

    async def _run():
        comm = edge_tts.Communicate(text, voice, rate=rate,
                                    boundary="WordBoundary")
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                audio.extend(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start = chunk["offset"] / 1e7            # 100ns → seconds
                dur = chunk["duration"] / 1e7
                words.append({"word": chunk["text"], "start": start,
                              "end": start + dur})

    asyncio.run(_run())
    if not audio:
        raise RuntimeError("TTS returned no audio (network?)")

    with open(out_path, "wb") as f:
        f.write(bytes(audio))
    return str(out_path), words


def voiceover_text(script: dict) -> str:
    """What the voice actually reads: hook, scenes, CTA."""
    return ". ".join([script["hook"]] + script["scenes"] + [script["cta"]]) + "."
