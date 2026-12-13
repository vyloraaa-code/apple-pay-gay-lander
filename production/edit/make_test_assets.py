#!/usr/bin/env python3
"""Generate free dummy inputs for testing assemble.py (no credits spent).

Creates in production/out/test-assets/ (gitignored, never committed):
  - clip1..clip4.mp4: colour-bar / test-pattern clips with a tone as "dialogue",
    in mixed sizes (1080x1920, 720x1280, 1920x1080, 1280x720) to exercise normalisation;
    clip3 has NO audio track to exercise the silent-audio fallback
  - music.m4a: a soft two-note pad as a stand-in music bed
  - whoosh.wav: a noise sweep as a stand-in SFX
And in production/edit/assets/:
  - watermark-placeholder.png: transparent rounded badge reading
    "MADE WITH CANTINA / PLACEHOLDER" (swap for the official PNG when it arrives)
"""
from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

EDIT = Path(__file__).resolve().parent
OUT = EDIT.parent / "out" / "test-assets"


def ff(*args: str) -> None:
    subprocess.run(["ffmpeg", "-y", "-v", "error", *args], check=True)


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

    # Placeholder watermark: rounded badge on a fully transparent canvas.
    (EDIT / "assets").mkdir(exist_ok=True)
    w, h, r = 900, 260, 70
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((4, 4, w - 5, h - 5), r, fill=(255, 255, 255, 235), outline=(255, 90, 40, 255), width=8)
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 78)
        f2 = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 40)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    d.text((w / 2, 105), "MADE WITH CANTINA", font=f1, fill=(20, 20, 20, 255), anchor="mm")
    d.text((w / 2, 190), "PLACEHOLDER WATERMARK", font=f2, fill=(255, 90, 40, 255), anchor="mm")
    img.save(EDIT / "assets" / "watermark-placeholder.png")
    print(f"test assets in {OUT}\nplaceholder watermark in {EDIT / 'assets'}")


if __name__ == "__main__":
    main()
