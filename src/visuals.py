"""Visuals — background + caption PNGs, all rendered locally with Pillow.

Design: vertical 1080x1920, three-stop gradient, floating bokeh dots,
soft vignette. Ken Burns zoom is applied later by ffmpeg (zoompan) so
Pillow only renders ONE background image per video — fast.
Caption chunks render as transparent PNGs, overlaid by ffmpeg with
`enable=between(t,start,end)`.
"""
from __future__ import annotations

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .config import H, W


def _hex2rgb(s: str) -> tuple[int, int, int]:
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore


def render_background(cfg: dict, out: Path, seed: int = 0) -> Path:
    pal = cfg["palette"]
    top, mid, bot = (_hex2rgb(pal["bg_top"]), _hex2rgb(pal["bg_mid"]),
                     _hex2rgb(pal["bg_bottom"]))
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        if t < 0.5:                     # top → mid
            k = t / 0.5
            c = tuple(int(top[i] + (mid[i] - top[i]) * k) for i in range(3))
        else:                           # mid → bottom
            k = (t - 0.5) / 0.5
            c = tuple(int(mid[i] + (bot[i] - mid[i]) * k) for i in range(3))
        for x in range(0, W, 4):
            px[x, y] = c
            if x + 1 < W: px[x + 1, y] = c
            if x + 2 < W: px[x + 2, y] = c
            if x + 3 < W: px[x + 3, y] = c

    rng = random.Random(seed)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    accent = _hex2rgb(pal["accent"])
    for _ in range(int(cfg.get("bokeh", 24))):
        r = rng.randint(60, 260)
        x = rng.randint(-r, W + r)
        y = rng.randint(-r, H + r)
        a = rng.randint(14, 42)
        warm = rng.random() < 0.35
        col = (accent[0], accent[1], accent[2], a) if warm else (255, 255, 255, a)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    layer = layer.filter(ImageFilter.GaussianBlur(60))
    img = Image.alpha_composite(img.convert("RGBA"), layer)

    # vignette
    vig = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(vig)
    dv.ellipse([-W * 0.25, -H * 0.18, W * 1.25, H * 1.18], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(220))
    black = Image.new("RGBA", (W, H), (0, 0, 0, 115))
    img = Image.composite(img, Image.alpha_composite(img, black), vig)

    img.convert("RGB").save(out, quality=92)
    return out


def _wrap(draw: ImageDraw.ImageDraw, text: str, font, max_w: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_caption(cfg: dict, text: str, out: Path, from_config) -> Path:
    """One transparent caption PNG (white bold text, accent underline bar)."""
    font_path, size = from_config
    font = ImageFont.truetype(str(font_path), size)
    pal = cfg["palette"]
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    lines = _wrap(d, text.upper(), font, W - 180)
    line_h = int(size * 1.14)
    total_h = line_h * len(lines)
    y = int(H * 0.60) - total_h // 2
    max_line_w = max(d.textlength(l, font=font) for l in lines)
    for line in lines:
        x = (W - d.textlength(line, font=font)) // 2
        # soft shadow
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ds = ImageDraw.Draw(sh)
        ds.text((x + 5, y + 7), line, font=font, fill=(0, 0, 0, 200))
        sh = sh.filter(ImageFilter.GaussianBlur(8))
        img = Image.alpha_composite(img, sh)
        d = ImageDraw.Draw(img)
        d.text((x, y), line, font=font, fill=_hex2rgb(pal["text"]) + (255,))
        y += line_h
    # accent bar under the caption block
    bar_w = min(int(max_line_w * 0.55), 420)
    d.rectangle([(W - bar_w) // 2, y + 18, (W + bar_w) // 2, y + 30],
                fill=_hex2rgb(pal["accent"]) + (230,))
    img.save(out)
    return out


def render_hook_title(cfg: dict, title: str, out: Path, from_config) -> Path:
    """Big title card near the top (shown during the first seconds)."""
    font_path, size = from_config
    font = ImageFont.truetype(str(font_path), int(size * 0.78))
    pal = cfg["palette"]
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    lines = _wrap(d, title.upper(), font, W - 160)
    line_h = int(size * 0.78 * 1.12)
    y = int(H * 0.13)
    for line in lines:
        x = (W - d.textlength(line, font=font)) // 2
        d.text((x + 4, y + 5), line, font=font, fill=(0, 0, 0, 190))
        d.text((x, y), line, font=font, fill=_hex2rgb(pal["accent"]) + (255,))
        y += line_h
    img.save(out)
    return out
