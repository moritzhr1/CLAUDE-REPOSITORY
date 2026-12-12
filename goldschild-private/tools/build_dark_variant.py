#!/usr/bin/env python3
"""Build the image assets of the dark ("night") design variant.

Inputs (in ../source):
  goldschild-shield-original.png   client logo, in its original colours
  manhattan-night-unsplash-IRXYNAMlUtw.jpg
                                   Photo by Joshua Newton, Unsplash License.
                                   https://unsplash.com/photos/IRXYNAMlUtw
Outputs (in ../variants/dark/site):
  assets/img/goldschild-shield.png, favicon.ico, assets/icons/*
  assets/img/manhattan-night-{w}.jpg|webp
Run: python3 tools/build_dark_variant.py
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
OUT = ROOT / "variants" / "dark" / "site"
IMG = OUT / "assets" / "img"
ICONS = OUT / "assets" / "icons"
BG = (11, 11, 12, 255)  # --paper of the dark variant

import importlib.util
spec = importlib.util.spec_from_file_location("ba", ROOT / "tools" / "build_assets.py")
ba = importlib.util.module_from_spec(spec); spec.loader.exec_module(ba)


def main() -> None:
    IMG.mkdir(parents=True, exist_ok=True); ICONS.mkdir(parents=True, exist_ok=True)
    shield = ba.trimmed_logo()
    h = 176; w = round(shield.width * h / shield.height)
    shield.resize((w, h), Image.LANCZOS).save(IMG / "goldschild-shield.png", optimize=True)
    sizes = [16, 32, 48]
    frames = [ba.square(shield, s, 0.0) for s in sizes]
    frames[-1].save(OUT / "favicon.ico", sizes=[(s, s) for s in sizes], append_images=frames[:-1])
    ba.square(shield, 32, 0.0).save(ICONS / "favicon-32x32.png", optimize=True)
    ba.square(shield, 192, 0.06).save(ICONS / "icon-192.png", optimize=True)
    ba.square(shield, 180, 0.12, BG).convert("RGB").save(ICONS / "apple-touch-icon.png", optimize=True)

    photo = Image.open(SRC / "manhattan-night-unsplash-IRXYNAMlUtw.jpg").convert("RGB")
    for wd in (800, 1280, 1920, 2560):
        ht = round(photo.height * wd / photo.width)
        im = photo.resize((wd, ht), Image.LANCZOS)
        im.save(IMG / f"manhattan-night-{wd}.jpg", quality=80, optimize=True, progressive=True)
        im.save(IMG / f"manhattan-night-{wd}.webp", quality=78, method=6)
        print("hero", wd, ht)


if __name__ == "__main__":
    main()
