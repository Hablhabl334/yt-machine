"""Music — fully synthesized locally with numpy. Zero copyright risk.

A slow ambient pad: three stacked sine voices, gentle chord progression,
soft amplitude drift, fade in/out. Mixed under the voiceover at low
volume. Duration adapts to the video length.
"""
from __future__ import annotations

import math
import wave

import numpy as np

SR = 44100

# chord progression (Hz): Am → F → C → G, an octave low, ambient
PROGRESSION = [
    (110.00, 164.81, 220.00, 329.63),   # A2 E3 A3 E4
    (87.31, 130.81, 174.61, 261.63),    # F2 C3 F3 C4
    (98.00, 130.81, 196.00, 293.66),    # G2 C3 G3 D4
    (130.81, 164.81, 196.00, 246.94),   # C3 E3 G3 B3
]


def _note(freq: float, dur: float, amp: float, rng) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    # fundamental + soft 2nd harmonic + breathy detune
    tone = (np.sin(2 * np.pi * freq * t)
            + 0.35 * np.sin(2 * np.pi * freq * 2.005 * t)
            + 0.18 * np.sin(2 * np.pi * freq * 0.997 * t))
    # slow attack/release envelope
    atk = min(int(0.25 * SR), n // 4)
    rel = min(int(0.6 * SR), n // 3)
    env = np.ones(n)
    env[:atk] = np.linspace(0, 1, atk)
    env[-rel:] = np.linspace(1, 0, rel)
    # gentle amplitude drift
    drift = 1 + 0.12 * np.sin(2 * np.pi * rng.uniform(0.05, 0.2) * t)
    return amp * tone * env * drift


def render_ambient(duration: float, out_path, seed: int = 0) -> str:
    rng = np.random.default_rng(seed)
    chord_dur = 6.0
    total_n = int(SR * duration)
    mix = np.zeros(total_n)

    t_cursor = 0.0
    while t_cursor < duration:
        chord = PROGRESSION[int(t_cursor / chord_dur) % len(PROGRESSION)]
        dur = min(chord_dur + 1.0, duration - t_cursor + 0.9)  # overlap
        for i, f in enumerate(chord):
            amp = 0.14 / (1 + i)
            seg = _note(f, dur, amp, rng)
            start = int(t_cursor * SR)
            end = min(start + len(seg), total_n)
            if start >= total_n:
                break
            mix[start:end] += seg[:end - start]
        t_cursor += chord_dur

    # global fade in/out
    fade_in = int(1.5 * SR)
    fade_out = int(2.5 * SR)
    if total_n > fade_in + fade_out:
        mix[:fade_in] *= np.linspace(0, 1, fade_in)
        mix[-fade_out:] *= np.linspace(1, 0, fade_out)
    mix = np.tanh(mix * 1.2) * 0.9          # soft clip
    pcm = (mix * 32767).astype(np.int16)

    with wave.open(str(out_path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return str(out_path)
