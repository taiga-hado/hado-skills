#!/usr/bin/env python3
"""Resize a generated PNG and save it as WebP for the LP.
usage: to_webp.py IN.png OUT.webp [--width 1080] [--quality 82]
Prints the final width x height (use them for the <img width height> attributes).
Needs Pillow: pip3 install pillow"""
import argparse, os, sys
try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow がありません: pip3 install pillow")
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--width", type=int, default=1080)
ap.add_argument("--quality", type=int, default=82)
a = ap.parse_args()
im = Image.open(a.src).convert("RGB")
if im.width != a.width:
    im = im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS)
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
im.save(a.out, "WEBP", quality=a.quality, method=6)
print(f"{a.out} {im.width}x{im.height} {os.path.getsize(a.out)//1024}KB")
