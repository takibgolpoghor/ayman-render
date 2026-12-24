#!/usr/bin/env python3
"""Deterministic proof composition: dark cinematic gradient, moving seal
ring, frame counter. Renders frames [lo, hi) as JPEGs. No external assets,
no fonts beyond Pillow default — safe for a public repo."""
import math
import os
import sys

from PIL import Image, ImageDraw

W, H = 1080, 1920
TOTAL = 300


def frame(i: int) -> Image.Image:
    t = i / TOTAL
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(0, H, 4):
        r = int(8 + 20 * (y / H))
        g = int(14 + 26 * (y / H))
        b = int(28 + 44 * (1 - y / H))
        for x in range(0, W, 4):
            for dy in range(4):
                for dx in range(4):
                    px[x + dx, y + dy] = (r, g, b)
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, H // 2
    # Morphing seal ring: radius + rotation are pure functions of frame index
    radius = 260 + 90 * math.sin(t * math.pi * 2)
    for k in range(24):
        a = t * math.pi * 2 + k * (math.pi * 2 / 24)
        x = cx + radius * math.cos(a)
        y = cy + radius * math.sin(a)
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(212, 175, 55, 255))
    d.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], outline=(240, 220, 160), width=6)
    d.text((cx - 40, cy - 10), f"{i:03d}", fill=(255, 255, 255))
    # Progress bar
    d.rectangle([90, H - 180, 90 + int((W - 180) * t), H - 150], fill=(212, 175, 55))
    return img


if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    out = os.path.join(os.path.dirname(__file__), "frames")
    os.makedirs(out, exist_ok=True)
    for i in range(lo, hi):
        frame(i).save(os.path.join(out, f"f{i:04d}.jpg"), quality=90)
    print(f"rendered {lo}..{hi}")
