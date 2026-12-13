#!/usr/bin/env python3
"""Generate free dummy inputs for testing assemble.py (no credits spent).

Creates in production/out/test-assets/ (gitignored, never committed):
  - clip1..clip4.mp4: colour-bar / test-pattern clips with a tone as "dialogue",
    in mixed sizes (1080x1920, 720x1280, 1920x1080, 1280x720) to exercise normalisation;
    clip3 has NO audio track to exercise the silent-audio fallback
  - music.m4a: a soft two-note pad as a stand-in music bed
  - whoosh.wav: a noise sweep as a stand-in SFX
  - phone.mp4 + phone-truth.json: a synthetic hand-held "phone" (garbled screen, moving with
    perspective) at 1080x1920 for testing the paste-over tracker against known corners
"""
from __future__ import annotations

import subprocess
from pathlib import Path

EDIT = Path(__file__).resolve().parent
OUT = EDIT.parent / "out" / "test-assets"


def ff(*args: str) -> None:
    subprocess.run(["ffmpeg", "-y", "-v", "error", *args], check=True)


def make_phone_clip(seconds: float = 3.0) -> None:
    """Synthetic phone moving/tilting across a busy background; writes ground-truth screen corners."""
    import json

    import cv2
    import numpy as np

    rng = np.random.default_rng(7)
    W, H, fps = 1080, 1920, 30
    bg = cv2.resize(rng.integers(0, 255, (48, 27, 3), dtype=np.uint8), (W, H), interpolation=cv2.INTER_NEAREST)
    bg = cv2.GaussianBlur(bg, (0, 0), 25)  # soft background like a cockpit out of focus
    sw, sh = 420, 860  # screen size in the phone's own plane
    body = np.zeros((sh + 80, sw + 40, 3), np.uint8) + 25
    screen = cv2.resize(rng.integers(0, 255, (43, 21, 3), dtype=np.uint8), (sw, sh), interpolation=cv2.INTER_NEAREST)
    for _ in range(25):  # fake "garbled AI text" lines
        y = int(rng.integers(20, sh - 20)); cv2.line(screen, (20, y), (int(rng.integers(80, sw - 20)), y), (255, 255, 255), 6)
    body[40:40 + sh, 20:20 + sw] = screen
    src = np.float32([[0, 0], [body.shape[1] - 1, 0], [body.shape[1] - 1, body.shape[0] - 1], [0, body.shape[0] - 1]])
    scr = np.float32([[20, 40], [20 + sw - 1, 40], [20 + sw - 1, 40 + sh - 1], [20, 40 + sh - 1]]).reshape(-1, 1, 2)
    out = cv2.VideoWriter(str(OUT / "phone_raw.mp4"), cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))
    truth = []
    for f in range(int(seconds * fps)):
        t = f / fps
        cx, cy = 600 + 90 * np.sin(t * 1.7), 900 + 60 * np.sin(t * 2.3)
        sc = 1.0 + 0.08 * np.sin(t * 1.1)
        tilt = 40 * np.sin(t * 1.4)  # pseudo-perspective: one side taller than the other
        bw, bh = body.shape[1] * sc, body.shape[0] * sc
        dst = np.float32([[cx - bw / 2, cy - bh / 2 + tilt], [cx + bw / 2, cy - bh / 2 - tilt],
                          [cx + bw / 2, cy + bh / 2 + tilt], [cx - bw / 2, cy + bh / 2 - tilt]])
        M = cv2.getPerspectiveTransform(src, dst)
        frame = bg.copy()
        warped = cv2.warpPerspective(body, M, (W, H))
        mask = cv2.warpPerspective(np.full(body.shape[:2], 255, np.uint8), M, (W, H))
        frame[mask > 0] = warped[mask > 0]
        out.write(frame)
        truth.append(cv2.perspectiveTransform(scr, M).reshape(-1, 2).round(1).tolist())
    out.release()
    ff("-i", str(OUT / "phone_raw.mp4"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(OUT / "phone.mp4"))
    (OUT / "phone_raw.mp4").unlink()
    (OUT / "phone-truth.json").write_text(json.dumps(truth))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    clips = [
        ("clip1.mp4", "testsrc2", "1080x1920", 440, True),
        ("clip2.mp4", "smptebars", "720x1280", 550, True),
        ("clip3.mp4", "rgbtestsrc", "1920x1080", 0, False),
        ("clip4.mp4", "smptehdbars", "1280x720", 660, True),
    ]
    for name, src, size, hz, audio in clips:
        args = ["-f", "lavfi", "-i", f"{src}=s={size}:r=24:d=5"]
        if audio:
            # beeping tone so you can hear where cuts land
            args += ["-f", "lavfi", "-i", f"sine=f={hz}:d=5:beep_factor=2:sample_rate=44100",
                     "-c:a", "aac", "-shortest"]
        ff(*args, "-c:v", "libx264", "-pix_fmt", "yuv420p", str(OUT / name))

    ff("-f", "lavfi", "-i", "sine=f=220:d=12", "-f", "lavfi", "-i", "sine=f=330:d=12",
       "-filter_complex", "[0][1]amix=2,volume=0.6,tremolo=f=0.5:d=0.4", "-c:a", "aac", str(OUT / "music.m4a"))
    ff("-f", "lavfi", "-i", "anoisesrc=d=0.6:c=pink:a=0.6",
       "-af", "highpass=f=800,afade=t=in:d=0.25,afade=t=out:st=0.3:d=0.3", str(OUT / "whoosh.wav"))

    make_phone_clip()
    print(f"test assets in {OUT}")


if __name__ == "__main__":
    main()
