"""Config loading — single source of truth: channel.yaml."""
from __future__ import annotations

import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS_DIR = ASSETS / "fonts"
WORK = ROOT / "work"
DATA_DIR = ROOT / "data"
HISTORY_FILE = DATA_DIR / "history.json"

W, H, FPS = 1080, 1920, 30          # vertical Shorts


def _load_env_files() -> None:
    """Merge machine.env / .env (repo root) into os.environ (env wins)."""
    for name in ("machine.env", ".env"):
        path = ROOT / name
        if not path.exists():
            continue
        try:
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, _, val = line.partition("=")
                key, val = key.strip(), val.strip()
                if key and not os.environ.get(key):
                    os.environ[key] = val
        except Exception:
            pass


_load_env_files()


def load_channel() -> dict:
    cfg = yaml.safe_load((ROOT / "channel.yaml").read_text(encoding="utf-8"))
    cfg.setdefault("display_name", "Fact Orbit")
    cfg.setdefault("voice", "en-US-GuyNeural")
    cfg.setdefault("voice_rate", "+0%")
    cfg.setdefault("caption_font", "Anton")
    cfg.setdefault("caption_size", 92)
    cfg.setdefault("palette", {})
    cfg["palette"].setdefault("bg_top", "#070b1a")
    cfg["palette"].setdefault("bg_mid", "#12224e")
    cfg["palette"].setdefault("bg_bottom", "#1b357a")
    cfg["palette"].setdefault("accent", "#f6c453")
    cfg["palette"].setdefault("text", "#ffffff")
    cfg.setdefault("bokeh", 24)
    cfg.setdefault("hashtags", ["#shorts"])
    cfg.setdefault("description_cta", "Follow for more.")
    cfg.setdefault("engagement_question", "Comment below.")
    cfg.setdefault("visibility", "public")
    cfg.setdefault("category_id", "27")
    return cfg


def font_path(cfg: dict) -> Path:
    f = FONTS_DIR / f"{cfg['caption_font']}-Regular.ttf"
    if f.exists():
        return f
    for fb in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
               "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        p = Path(fb)
        if p.exists():
            return p
    raise RuntimeError("no usable font found")


def work_dir() -> Path:
    import datetime
    d = WORK / datetime.date.today().isoformat()
    d.mkdir(parents=True, exist_ok=True)
    return d
