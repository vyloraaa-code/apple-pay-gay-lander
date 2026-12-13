"""Animated overlays for the Cantina ad beats (BIBLE.md section 4b).

Each effect renders a numbered RGBA PNG sequence at 30 fps that assemble.py
overlays on the final timeline (alpha kept, so nothing gets black boxes):

  countdown  (4b-B) small blue circle top-left counting 3, 2, 1 with a draining ring
  flyin      (4b-C) "PART 2?" letters fly in from off-screen, overshoot, settle, then hold
  paste      (4b-B/C fallback) the exact app screenshot / banner PNG warped onto a
             4-point quad: fixed corners, keyframed corners, or corners auto-tracked
             through the clip with optical flow (needs opencv-python-headless)

Coordinates are always in the normalized 1080x1920 output frame.
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import ransom

FPS = 30
W, H = 1080, 1920
BOLD_FONTS = [
    "/usr/share/fonts/opentype/inter/Inter-Black.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    "C:/Windows/Fonts/ariblk.ttf",
]


def _font(size: int) -> ImageFont.FreeTypeFont:
    for f in BOLD_FONTS:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def _shadowed(img: Image.Image, blur: int = 8, off: tuple[int, int] = (5, 7), strength: float = 0.55) -> Image.Image:
    pad = blur * 3
    out = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    a = Image.new("L", out.size, 0)
    a.paste(img.getchannel("A").point(lambda v: int(v * strength)), (pad + off[0], pad + off[1]))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(blur)))
    out.alpha_composite(sh)
    out.alpha_composite(img, (pad, pad))
    return out


# ------------------------------------------------------------------ countdown
def countdown(out_dir: Path, seconds: float = 3.0, start_from: int = 3, size: int = 150,
              color=(28, 132, 255)) -> tuple[Path, int, int]:
    """Blue circle with a white number and a ring that drains each second. Returns (dir, w, h)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    n = max(1, round(seconds * FPS))
    per = n / start_from
    ss = 3  # supersample for smooth edges
    S = size * ss
    font = _font(int(S * 0.55))
    for f in range(n):
        idx = min(start_from - 1, int(f // per))
        num = start_from - idx
        local = (f - idx * per) / per  # 0..1 within this digit
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.ellipse((0, 0, S - 1, S - 1), fill=color + (240,))
        ring = int(S * 0.07)
        box = (ring, ring, S - 1 - ring, S - 1 - ring)
        d.arc(box, -90, 270, fill=(255, 255, 255, 70), width=ring)
        d.arc(box, -90 + 360 * local, 270, fill=(255, 255, 255, 255), width=ring)
        # pop: number scales 1.35 -> 1.0 over the first 0.2 s of each digit
        pop = 1 + 0.35 * max(0.0, 1 - local * per / (0.2 * FPS))
        txt = str(num)
        l, t, r, b = font.getbbox(txt)
        tw, th = r - l, b - t
        timg = Image.new("RGBA", (tw + 20, th + 20), (0, 0, 0, 0))
        ImageDraw.Draw(timg).text((10 - l, 10 - t), txt, font=font, fill=(255, 255, 255, 255))
        timg = timg.resize((int(timg.width * pop), int(timg.height * pop)), Image.LANCZOS)
        img.alpha_composite(timg, ((S - timg.width) // 2, (S - timg.height) // 2))
        img = _shadowed(img.resize((size, size), Image.LANCZOS), blur=6, off=(3, 4), strength=0.5)
        img.save(out_dir / f"{f:04d}.png")
    return out_dir, img.width, img.height


# ------------------------------------------------------------------ fly-in title
def _ease_out_back(x: float, s: float = 1.9) -> float:
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def flyin(text: str, out_dir: Path, duration: float, style: str = "ransom", size: int = 150,
          stagger: float = 0.07, fly: float = 0.5) -> tuple[Path, int, int]:
    """Letters fly in from random off-screen points (spinning, oversized), overshoot and settle.

    style "ransom" = ransom-note scraps (matches the title cards); "bold" = white caption font.
    Returns (dir, w, h); the frame is full width (1080) so letters can enter from the sides.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(text)
    fonts = ransom._fonts()
    tiles: list[Image.Image | None] = []
    for ch in text.upper():
        if ch == " ":
            tiles.append(None)
        elif style == "ransom":
            paper, ink = rng.choice(ransom.PALETTE)
            tiles.append(ransom._letter_tile(ch, rng.choice(fonts), int(size * rng.uniform(0.9, 1.1)), paper, ink, rng))
        else:
            f = _font(size)
            l, t, r, b = f.getbbox(ch)
            im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((4 - l, 4 - t), ch, font=f, fill=(255, 255, 255, 255))
            tiles.append(im)
    gap = int(size * 0.35)
    total_w = sum(gap if t is None else t.width - 4 for t in tiles)
    scale = min(1.0, (W - 80) / max(1, total_w))
    if scale < 1:
        tiles = [None if t is None else t.resize((int(t.width * scale), int(t.height * scale)), Image.LANCZOS) for t in tiles]
        gap = int(gap * scale)
        total_w = sum(gap if t is None else t.width - 4 for t in tiles)
    fh = int(max(t.height for t in tiles if t is not None) * 1.6) + 60
    # final resting centres
    x = (W - total_w) // 2
    rest = []
    for t in tiles:
        if t is None:
            rest.append(None)
            x += gap
            continue
        rest.append((x + t.width / 2, fh / 2))
        x += t.width - 4
    starts = []
    for i, t in enumerate(tiles):
        if t is None:
            starts.append(None)
            continue
        ang = rng.uniform(0, 2 * math.pi)
        starts.append((W / 2 + math.cos(ang) * 1100, fh / 2 + math.sin(ang) * 900, rng.uniform(-200, 200), rng.uniform(1.8, 3.0)))
    n = max(1, round(duration * FPS))
    order = [i for i, t in enumerate(tiles) if t is not None]
    for f in range(n):
        tm = f / FPS
        frame = Image.new("RGBA", (W, fh), (0, 0, 0, 0))
        for k, i in enumerate(order):
            p = (tm - k * stagger) / fly
            if p <= 0:
                continue
            p = min(1.0, p)
            e = _ease_out_back(p)
            sx, sy, srot, ssc = starts[i]
            rx, ry = rest[i]
            cx = sx + (rx - sx) * e
            cy = sy + (ry - sy) * e
            rot = srot * (1 - e)
            sc = ssc + (1 - ssc) * min(1.0, p * 1.2)
            if p >= 1:  # settled: gentle idle wobble so the title feels alive
                rot = 2.5 * math.sin(tm * 5 + k)
                sc = 1 + 0.015 * math.sin(tm * 4 + k * 1.3)
            t = tiles[i]
            im = t.resize((max(1, int(t.width * sc)), max(1, int(t.height * sc))), Image.BILINEAR)
            im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
            _paste_clipped(frame, im, cx, cy)
        _shadowed(frame, blur=8).save(out_dir / f"{f:04d}.png")
    return out_dir, W + 48, fh + 48


def _paste_clipped(frame, im, cx, cy) -> None:
    x0, y0 = int(cx - im.width / 2), int(cy - im.height / 2)
    left, top = max(0, -x0), max(0, -y0)
    right, bottom = min(im.width, frame.width - x0), min(im.height, frame.height - y0)
    if right > left and bottom > top:
        frame.alpha_composite(im.crop((left, top, right, bottom)), (x0 + left, y0 + top))


# ------------------------------------------------------------------ paste-over
def _interp_corners(keys: list[dict], t: float) -> list[list[float]]:
    keys = sorted(keys, key=lambda k: k["t"])
    if t <= keys[0]["t"]:
        return keys[0]["corners"]
    for a, b in zip(keys, keys[1:]):
        if t <= b["t"]:
            u = (t - a["t"]) / max(1e-6, b["t"] - a["t"])
            return [[pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u] for pa, pb in zip(a["corners"], b["corners"])]
    return keys[-1]["corners"]


def _track(segment: Path, corners0, t0: float, n: int, cv2, np) -> list:
    """Track a quad through `n` frames from t0 with LK optical flow + per-frame RANSAC homography."""
    cap = cv2.VideoCapture(str(segment))
    cap.set(cv2.CAP_PROP_POS_FRAMES, round(t0 * FPS))
    ok, prev = cap.read()
    if not ok:
        raise SystemExit(f"paste: cannot read {segment}")
    prev_g = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)
    quad = np.float32(corners0).reshape(-1, 1, 2)

    def feats(gray, q):
        mask = np.zeros_like(gray)
        cv2.fillConvexPoly(mask, q.reshape(-1, 2).astype(np.int32), 255)
        mask = cv2.dilate(mask, np.ones((41, 41), np.uint8))  # include the phone bezel / hand edges
        return cv2.goodFeaturesToTrack(gray, 300, 0.01, 7, mask=mask)

    pts = feats(prev_g, quad)
    out = [quad.reshape(-1, 2).tolist()]
    for _ in range(1, n):
        ok, frame = cap.read()
        if not ok:
            out.append(out[-1])
            continue
        g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if pts is not None and len(pts) >= 8:
            nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev_g, g, pts, None, winSize=(31, 31), maxLevel=3)
            good_old, good_new = pts[st == 1], nxt[st == 1]
            if len(good_new) >= 8:
                Hm, inl = cv2.findHomography(good_old, good_new, cv2.RANSAC, 3.0)
                if Hm is not None:
                    quad = cv2.perspectiveTransform(quad, Hm)
                pts = good_new.reshape(-1, 1, 2)
        if pts is None or len(pts) < 40:  # refresh features when they thin out
            pts = feats(g, quad)
        out.append(quad.reshape(-1, 2).tolist())
        prev_g = g
    cap.release()
    return out


def paste(segment: Path, image: Path, out_dir: Path, start: float, duration: float,
          corners: list | None = None, keys: list[dict] | None = None, track: bool = False,
          radius: float = 0.0, opacity: float = 1.0) -> tuple[Path, int, int]:
    """Warp `image` onto a quad in every frame of `segment` from `start` for `duration` seconds.

    corners: [[x,y] TL, TR, BR, BL] (fixed, or the starting quad when track=True)
    keys:    [{"t": s, "corners": [...]}, ...] linear keyframes, t relative to `start`
    radius:  rounded-corner radius as a fraction of the image's short side (phone screens ~0.08)
    Output frames are full 1080x1920 RGBA.
    """
    try:
        import cv2
        import numpy as np
    except ImportError:
        raise SystemExit("paste needs: pip install opencv-python-headless numpy")
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Image.open(image).convert("RGBA")
    if radius > 0:
        m = Image.new("L", src.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, src.width - 1, src.height - 1), int(min(src.size) * radius), fill=255)
        src.putalpha(Image.fromarray(np.minimum(np.array(src.getchannel("A")), np.array(m))))
    arr = np.array(src)
    rgb = cv2.cvtColor(arr[:, :, :3], cv2.COLOR_RGB2BGR)
    alpha = (arr[:, :, 3].astype(np.float32) * opacity).astype(np.uint8)
    sw, sh = src.size
    src_q = np.float32([[0, 0], [sw - 1, 0], [sw - 1, sh - 1], [0, sh - 1]])
    n = max(1, round(duration * FPS))
    if track:
        if not corners:
            raise SystemExit("paste: track=true needs starting 'corners'")
        quads = _track(segment, corners, start, n, cv2, np)
    elif keys:
        quads = [_interp_corners(keys, f / FPS) for f in range(n)]
    elif corners:
        quads = [corners] * n
    else:
        raise SystemExit("paste: give 'corners' or 'keys'")
    (out_dir / "quads.json").write_text(json.dumps([[[round(v, 1) for v in pt] for pt in q] for q in quads]))
    for f, q in enumerate(quads):
        M = cv2.getPerspectiveTransform(src_q, np.float32(q))
        # Warp colour with edge-replicate and alpha with zero border so edges don't fringe dark.
        c = cv2.warpPerspective(rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        a = cv2.warpPerspective(alpha, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        rgba = np.dstack([cv2.cvtColor(c, cv2.COLOR_BGR2RGB), a])
        Image.fromarray(rgba, "RGBA").save(out_dir / f"{f:04d}.png", compress_level=1)
    return out_dir, W, H
