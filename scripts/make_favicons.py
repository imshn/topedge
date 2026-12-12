#!/usr/bin/env python3
"""Builds the favicon set from the light-bulb mark in dd.jpeg (needs Pillow).

Run from the repo root: python3 scripts/make_favicons.py
"""
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
src = Image.open(ROOT / "dd.jpeg").convert("RGB")
s = src.size[0] / 400  # crop box measured on a 400px copy
mark = src.crop(tuple(int(v * s) for v in (162, 26, 282, 146))).convert("RGBA")

out = ROOT / "icons"
out.mkdir(exist_ok=True)
for size, name in [(48, "favicon-48.png"), (96, "favicon-96.png"), (180, "apple-touch-icon.png"),
                   (192, "icon-192.png"), (512, "icon-512.png")]:
    mark.resize((size, size), Image.LANCZOS).save(out / name, optimize=True)
mark.resize((48, 48), Image.LANCZOS).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
(ROOT / "site.webmanifest").write_text(json.dumps({
    "name": "Top Edge Mediaworks - Digital Marketing Agency",
    "short_name": "Top Edge",
    "icons": [{"src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png"}],
    "theme_color": "#0b0b0b", "background_color": "#0b0b0b", "display": "standalone",
}, indent=2) + "\n", encoding="utf-8")
print("favicons written")
