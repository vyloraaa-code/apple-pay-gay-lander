"""Ransom-note title cards ("3 DAYS EARLIER") rendered with Pillow.

Each letter is cut out on its own paper scrap with a random font, colour,
size and tilt, the way magazine-letter ransom notes look. The result is a
transparent RGBA PNG so it can be overlaid on video without black corners.
The layout is seeded by the text, so the same title always renders the same.
"""
from __future__ import annotations

import hashlib
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

# Bold, chunky fonts that read well cut out. Missing ones are skipped, so the
# list works on Linux and macOS; set RANSOM_FONTS_DIR to add your own .ttf/.otf.
CANDIDATE_FONTS = [
    "/usr/share/fonts/opentype/inter/Inter-Black.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf",
    "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf",
    "/usr/share/fonts/truetype/crosextra/Carlito-BoldItalic.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf",
    "/System/Library/Fonts/Supplemental/Impact.ttf",
    "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    "/System/Library/Fonts/Supplemental/Courier New Bold.ttf",
    "C:/Windows/Fonts/impact.ttf",
    "C:/Windows/Fonts/ariblk.ttf",
    "C:/Windows/Fonts/georgiab.ttf",
]

# (paper, ink) pairs: newsprint, yellow, red, black, magazine pastel.
PALETTE = [
    ((245, 242, 232), (15, 15, 15)),
    ((255, 221, 0), (10, 10, 10)),
    ((210, 20, 30), (255, 255, 255)),
    ((15, 15, 15), (255, 255, 255)),
    ((255, 255, 255), (200, 10, 20)),
    ((120, 200, 255), (10, 10, 40)),
    ((255, 140, 180), (20, 10, 10)),
    ((230, 230, 230), (20, 60, 160)),
]


def _fonts() -> list[str]:
    found = [f for f in CANDIDATE_FONTS if os.path.exists(f)]
    extra = os.environ.get("RANSOM_FONTS_DIR")
    if extra and os.path.isdir(extra):
        found += [str(p) for p in Path(extra).iterdir() if p.suffix.lower() in (".ttf", ".otf")]
    if not found:
        raise SystemExit("ransom.py: no usable fonts found; set RANSOM_FONTS_DIR")
    return found


def _letter_tile(ch: str, font_path: str, size: int, paper, ink, rng: random.Random) -> Image.Image:
    font = ImageFont.truetype(font_path, size)
    l, t, r, b = font.getbbox(ch)
    pad_x, pad_y = int(size * 0.14), int(size * 0.12)
    w, h = (r - l) + 2 * pad_x, (b - t) + 2 * pad_y
    tile = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    # Slightly irregular "scissor cut" quad for the paper scrap.
    j = lambda: rng.randint(0, max(2, size // 14))
    d.polygon([(j(), j()), (w - 1 - j(), j()), (w - 1 - j(), h - 1 - j()), (j(), h - 1 - j())], fill=paper + (255,))
    d.text((pad_x - l, pad_y - t), ch, font=font, fill=ink + (255,))
    return tile.rotate(rng.uniform(-9, 9), resample=Image.BICUBIC, expand=True)


def render(text: str, out_path: str | os.PathLike, max_width: int = 980, base_size: int = 120) -> str:
    """Render `text` as a ransom-note PNG (transparent background) and return its path."""
    rng = random.Random(int(hashlib.md5(text.encode()).hexdigest(), 16))
    fonts = _fonts()
    text = text.upper()

    def build(scale: float) -> list[list[Image.Image]]:
        lines: list[list[Image.Image]] = [[]]
        width = 0
        for word in text.split():
            tiles = []
            for ch in word:
                paper, ink = rng.choice(PALETTE)
                size = int(base_size * scale * rng.uniform(0.85, 1.15))
                tiles.append(_letter_tile(ch, rng.choice(fonts), size, paper, ink, rng))
            word_w = sum(t.width for t in tiles) - 6 * (len(tiles) - 1)
            gap = int(base_size * scale * 0.35)
            if lines[-1] and width + gap + word_w > max_width:
                lines.append([])
                width = 0
            if lines[-1]:
                lines[-1].append(None)  # word gap marker
                width += gap
            lines[-1].extend(tiles)
            width += word_w
        return lines

    scale = 1.0
    while True:
        state = rng.getstate()
        lines = build(scale)
        widest = max(_line_width(l, base_size * scale) for l in lines)
        if widest <= max_width or scale < 0.4:
            break
        rng.setstate(state)
        scale *= 0.9

    line_imgs = []
    for line in lines:
        lw = _line_width(line, base_size * scale)
        lh = max(t.height for t in line if t is not None)
        img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
        x = 0
        for t in line:
            if t is None:
                x += int(base_size * scale * 0.35)
                continue
            img.alpha_composite(t, (x, (lh - t.height) // 2 + rng.randint(-6, 6) if lh - t.height > 12 else (lh - t.height) // 2))
            x += t.width - 6
        line_imgs.append(img)

    margin = 30
    W = max(i.width for i in line_imgs) + 2 * margin
    H = sum(i.height for i in line_imgs) + 2 * margin + 10 * (len(line_imgs) - 1)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = margin
    for i in line_imgs:
        canvas.alpha_composite(i, ((W - i.width) // 2, y))
        y += i.height + 10

    # Soft drop shadow under the scraps so they lift off any background.
    alpha = canvas.getchannel("A")
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shadow.putalpha(alpha.point(lambda a: int(a * 0.55)).filter(ImageFilter.GaussianBlur(8)))
    final = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    final.alpha_composite(shadow, (6, 8))
    final.alpha_composite(canvas)
    final.save(out_path)
    return str(out_path)


def _line_width(line, size) -> int:
    w = 0
    for t in line:
        w += int(size * 0.35) if t is None else t.width - 6
    return w + 6


if __name__ == "__main__":
    import sys

    render(sys.argv[1] if len(sys.argv) > 1 else "3 DAYS EARLIER", sys.argv[2] if len(sys.argv) > 2 else "ransom.png")
