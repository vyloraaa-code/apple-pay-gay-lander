#!/usr/bin/env python3
"""Assemble an episode from a JSON edit list into a 1080x1920 H.264/AAC mp4.

    python3 production/edit/assemble.py production/edit/ep01.json

Pipeline (BIBLE.md section 4):
  1. download each shot's clip (URL or local path; cached),
  2. trim it to its line and normalize to 1080x1920 @ 30 fps, 48 kHz stereo,
  3. render optional ransom-note title cards as their own segments,
  4. concatenate everything with hard cuts,
  5. burn one-word-at-a-time captions (bold white uppercase, soft shadow, ~55% height),
  6. overlay ransom-note titles in "overlay" mode,
  7. overlay the Cantina watermark PNG centre-bottom from 0 s to the end (alpha kept),
  8. mix dialogue + optional music bed + SFX at set volumes (music can duck under dialogue),
  9. export H.264 (yuv420p, +faststart) / AAC.

See README.md for the edit-list format. Relative paths in the JSON resolve
against the JSON file's own directory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fx  # noqa: E402
import ransom  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
EDIT_DIR = Path(__file__).resolve().parent
DEFAULT_CACHE = EDIT_DIR.parent / "out" / "cache"


# ---------------------------------------------------------------- helpers
def run(cmd: list[str], quiet: bool = True) -> None:
    if not quiet:
        print("  $", " ".join(cmd))
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write(p.stderr[-4000:])
        raise SystemExit(f"command failed ({p.returncode}): {' '.join(cmd[:6])} ...")


def probe(path: str | Path) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout
    return json.loads(out)


def duration(path: str | Path) -> float:
    return float(probe(path)["format"]["duration"])


def has_audio(path: str | Path) -> bool:
    return any(s["codec_type"] == "audio" for s in probe(path)["streams"])


# Files that must never reach an edit. Empty for now: the meme Keys chant was banned briefly,
# then the USER chose it with the claim risk accepted (BIBLE §3, 2026-12-13), so it is allowed.
BANNED: tuple[str, ...] = ()


def fetch(src: str, base: Path, cache: Path) -> Path:
    """Return a local path for `src`, downloading URLs into the cache once."""
    if any(b in src for b in BANNED):
        raise SystemExit(f"refusing banned (unlicensed) input: {src}")
    if re.match(r"^https?://", src):
        cache.mkdir(parents=True, exist_ok=True)
        ext = Path(src.split("?")[0]).suffix or ".mp4"
        dest = cache / (hashlib.sha1(src.encode()).hexdigest()[:16] + ext)
        if not dest.exists() or dest.stat().st_size == 0:
            print(f"  downloading {src[:80]}")
            tmp = dest.with_suffix(dest.suffix + ".part")
            run(["curl", "-fsSL", "--retry", "3", "-o", str(tmp), src])
            tmp.rename(dest)
        return dest
    p = Path(src)
    p = p if p.is_absolute() else (base / p)
    if not p.exists():
        raise SystemExit(f"missing file: {p}")
    return p.resolve()


ENC_V = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS)]
ENC_A = ["-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2"]
NORM_V = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
          f"setsar=1,fps={FPS},format=yuv420p")
# Veo "basic" outputs 720x1280: after the lanczos upscale, add a light unsharp to win back crispness.
UPSCALE_SHARPEN = "unsharp=5:5:0.45:5:5:0.0"
NORM_A = f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,apad"


# ---------------------------------------------------------------- film look
# Per-shot scene looks (applied to the shot only, before the global grade). Light touch on purpose:
# Veo is already prompted for a cinematic grade; these keep scenes consistent across clips.
LOOKS = {
    "flashback": "eq=saturation=0.78:gamma=1.04:contrast=0.95,colorbalance=rs=0.05:gs=0.02:bs=-0.04:rh=0.06:gh=0.03:bh=-0.05,"
                 "curves=all='0/0.06 0.5/0.52 1/0.95'",                         # warm, faded, lifted blacks
    "night":     "eq=saturation=0.85:brightness=-0.03,colorbalance=rs=-0.04:bs=0.06:rm=-0.02:bm=0.03",  # cool, a touch darker
    "alarm":     "eq=contrast=1.08:saturation=1.08,colorbalance=rm=0.04:bm=-0.02",                       # punchier reds for the chase
    "warm":      "colorbalance=rm=0.03:gm=0.01:bm=-0.03",
    # red-alert chase: darker/contrastier, red-pushed shadows+mids, a 3 Hz red strobe pulse, heavy vignette
    "red_alert": "eq=contrast=1.12:saturation=1.15:gamma=0.97,"
                 "colorbalance=rs=0.10:bs=-0.03:rm=0.06:gm=-0.015:bm=-0.03:rh=0.02:bh=-0.02,"
                 "eq=gamma_r='1.08+0.10*sin(2*PI*3*t)':eval=frame,"
                 "vignette=angle=PI/4.6",
    # recovered black-box tape: chroma fringe, tape noise, faint scanlines (stack with others: ["red_alert", "blackbox"])
    "blackbox":  "rgbashift=rh=3:bh=-3,noise=c0s=9:c0f=t+u,drawgrid=w=iw:h=4:t=1:c=black@0.16",
    "none":      "",
}


def film_grade(cfg: dict) -> str:
    """Global light film grade: gentle S-contrast, teal shadows / warm highlights, soft vignette, fine grain."""
    strength = float(cfg.get("strength", 1.0))
    k = lambda v: round(v * strength, 4)
    parts = [
        f"eq=contrast={1 + k(0.05)}:saturation={1 - k(0.05)}",
        f"colorbalance=rs={-k(0.03)}:gs={-k(0.005)}:bs={k(0.035)}:rh={k(0.03)}:gh={k(0.01)}:bh={-k(0.03)}",
    ]
    if cfg.get("vignette", True):
        parts.append("vignette=angle=PI/5.5:mode=forward")
    grain = float(cfg.get("grain", 5))
    if grain > 0:
        parts.append(f"noise=c0s={grain}:c0f=t+u:c1s=0:c2s=0")  # luma-only temporal grain, like film
    return ",".join(parts)


# ---------------------------------------------------------------- segments
def render_shot(src: Path, t_in: float, t_out: float, out: Path, mute: bool, gain: float,
                lufs: float | None = None, audio: tuple[Path, float] | None = None, look: str = "none",
                zoom: float | list | None = None, af_extra: str = "", hold: float = 0.0) -> None:
    """audio=(file, offset): replace the clip's sound with `file` (e.g. the voice-swapped line),
    where `offset` is the clip time at which the file starts (a 0-3 s stem cut from the clip = 0).
    hold: freeze the last frame for this many extra seconds while the audio keeps playing
    (for a line that runs past a picture that must cut, e.g. before a Veo artefact)."""
    dur = t_out - t_in
    adur = dur + hold
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{t_in:.3f}", "-t", f"{dur:.3f}", "-i", str(src)]
    if audio is not None and not mute:
        a_path, a_off = audio
        rel = t_in - a_off
        if rel >= 0:
            cmd += ["-ss", f"{rel:.3f}", "-t", f"{adur:.3f}", "-i", str(a_path)]
            pre = ""
        else:  # file starts after the shot's in-point: delay it
            cmd += ["-t", f"{adur:.3f}", "-i", str(a_path)]
            pre = f"adelay={int(-rel * 1000)}:all=1,"
        amap = "1:a:0"
        ln = f"loudnorm=I={lufs}:TP=-1.5:LRA=11," if lufs is not None else ""
        af = f"{pre}{af_extra + ',' if af_extra else ''}{ln}volume={gain},{NORM_A}"
    elif mute or not has_audio(src):
        cmd += ["-f", "lavfi", "-t", f"{adur:.3f}", "-i", f"anullsrc=r={SR}:cl=stereo"]
        amap = "1:a"
        af = NORM_A
    else:
        amap = "0:a:0"
        # optional loudness match (e.g. Wan clips with the chant baked in) before the gain trim
        ln = f"loudnorm=I={lufs}:TP=-1.5:LRA=11," if lufs is not None else ""
        af = f"{af_extra + ',' if af_extra else ''}{ln}volume={gain},{NORM_A}"
    vstream = next(x for x in probe(src)["streams"] if x["codec_type"] == "video")
    vf = NORM_V + (f",{UPSCALE_SHARPEN}" if int(vstream["height"]) < H else "")
    vf += zoom_filter(zoom, t_out - t_in)
    for lk in ([look] if isinstance(look, str) else list(look or [])):
        if lk not in LOOKS:
            raise SystemExit(f"unknown look {lk!r}; choose from {sorted(LOOKS)}")
        if LOOKS[lk]:
            vf += "," + LOOKS[lk] + ",format=yuv420p"
    if hold > 0:
        vf += f",tpad=stop_mode=clone:stop_duration={hold:.3f}"
    cmd += ["-map", "0:v:0", "-map", amap, "-vf", vf, "-af", af, "-t", f"{adur:.3f}",
            *ENC_V, *ENC_A, str(out)]
    run(cmd)


def zoom_filter(zoom, dur: float) -> str:
    """Centre punch-in. zoom=1.15 holds a static punch-in; zoom=[1.0, 1.2] pushes in smoothly over the shot
    (the 2x supersample avoids zoompan's integer-pixel jitter)."""
    if not zoom:
        return ""
    if isinstance(zoom, (int, float)):
        z = float(zoom)
        return "" if z <= 1 else f",crop=iw/{z}:ih/{z},scale={W}:{H}:flags=lanczos,setsar=1"
    a, b = float(zoom[0]), float(zoom[1])
    n = max(1, round(dur * FPS) - 1)
    return (f",scale={W * 2}:{H * 2}:flags=lanczos,zoompan=z='{a}+({b}-{a})*on/{n}':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1")


def render_card(title_png: Path, dur: float, out: Path, bg_src, bg_in: float) -> None:
    """Standalone title card: ransom title over a blurred, darkened frame of the next shot (or black)."""
    cmd = ["ffmpeg", "-y", "-v", "error"]
    audio_src = f"anullsrc=r={SR}:cl=stereo"
    if bg_src == "static":  # VHS tape static: animated noise + scanlines + soft hiss
        cmd += ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", f"color=c=0x303030:s={W}x{H}:r={FPS}"]
        bg = ("[0:v]noise=alls=95:allf=t+u,eq=contrast=1.3:brightness=-0.08,hue=s=0,"
              "drawgrid=w=iw:h=4:t=2:c=black@0.35,format=yuv420p[bg]")
        audio_src = f"anoisesrc=r={SR}:c=white:a=0.05"
        bg_src = None
        static = True
    else:
        static = False
    if static:
        pass
    elif bg_src is not None:
        cmd += ["-ss", f"{bg_in:.3f}", "-t", f"{dur:.3f}", "-i", str(bg_src)]
        bg = f"[0:v]{NORM_V},boxblur=24:2,eq=brightness=-0.25:saturation=0.6[bg]"
    else:
        cmd += ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", f"color=c=black:s={W}x{H}:r={FPS}"]
        bg = "[0:v]format=yuv420p[bg]"
    cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", str(title_png),
            "-f", "lavfi", "-t", f"{dur:.3f}", "-i", audio_src,
            "-filter_complex",
            f"{bg};[1:v]format=rgba[t];[bg][t]overlay=(W-w)/2:(H-h)/2:format=auto,format=yuv420p[v];"
            f"[2:a]aformat=sample_fmts=fltp:sample_rates={SR}:channel_layouts=stereo[a]",
            "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", *ENC_V, *ENC_A, str(out)]
    run(cmd)


# ---------------------------------------------------------------- animated fx (BIBLE 4b)
def render_fx(e: dict, seg: Path, seg_dur: float, t0: float, out: Path, base: Path, cache: Path, sid: str):
    """Render one shot-level effect. Returns (layer, frames dir, x expr, y expr, global start)."""
    kind = e.get("type")
    at = float(e.get("at", 0.0))
    if kind == "countdown":
        dur = float(e.get("duration", 3.0))
        d, w, h = fx.countdown(out, dur, int(e.get("from", 3)), int(e.get("size", 150)))
        return ("over", d, str(int(e.get("x", 48))), str(int(e.get("y", 170))), t0 + at)
    if kind == "flyin":
        # default: hold until the end of this shot (the last shot = end of video)
        dur = float(e.get("duration") or (seg_dur - at + 0.1))  # +0.1 s so the title survives to the very last frame
        d, w, h = fx.flyin(e.get("text", "PART 2?"), out, dur, e.get("style", "ransom"), int(e.get("size", 150)))
        return ("over", d, "(W-w)/2", f"{int(H * float(e.get('y', 0.15)))}-h/2", t0 + at)
    if kind == "paste":
        dur = float(e.get("duration") or (seg_dur - at))
        d, w, h = fx.paste(seg, fetch(e["image"], base, cache), out, at, dur,
                           corners=e.get("corners"), keys=e.get("keys"), track=bool(e.get("track", False)),
                           radius=float(e.get("radius", 0.0)), opacity=float(e.get("opacity", 1.0)))
        return ("under", d, "0", "0", t0 + at)
    raise SystemExit(f"{sid}: unknown fx type {kind!r} (countdown | flyin | paste)")


def sfx_trim(c: dict) -> str:
    """Optional source trim for an SFX/stinger: "offset" (s into the file), "duration" (s), "fade" (s out-fade)."""
    off, dur, fade = float(c.get("offset", 0)), c.get("duration"), float(c.get("fade", 0.05))
    if not off and dur is None:
        return ""
    chain = f"atrim=start={off:.3f}" + (f":duration={float(dur):.3f}" if dur is not None else "") + ",asetpts=PTS-STARTPTS,"
    if dur is not None and fade > 0:
        chain += f"afade=t=out:st={max(0.0, float(dur) - fade):.3f}:d={fade:.3f},"
    return chain


# ---------------------------------------------------------------- captions
def ass_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace("{", "(").replace("}", ")")


def ts(t: float) -> str:
    t = max(0.0, t)
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def caption_words(text: str) -> list[str]:
    words = []
    for w in text.split():
        w = re.sub(r"^[\"'“”‘’(\[]+|[\"'“”‘’)\],.;:]+$", "", w).upper()
        if w and not re.fullmatch(r"[-–—…]+", w):
            words.append(w)
    return words


def write_ass(events: list[tuple[float, float, str]], path: Path, cfg: dict) -> None:
    font = cfg.get("font", "Inter Black")
    size = int(cfg.get("size", 104))
    x, y = W // 2, int(H * float(cfg.get("y", 0.55)))
    blur = cfg.get("shadow_blur", 9)
    off = cfg.get("shadow_offset", 6)
    # ASS alpha: 00 = opaque, FF = transparent.
    sh_alpha = cfg.get("shadow_alpha", "50")
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Word,{font},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for start, end, word in events:
        w = ass_escape(word)
        # Layer 0: blurred black copy = soft shadow. Layer 1: crisp white word (thin dark edge for bright frames).
        lines.append(f"Dialogue: 0,{ts(start)},{ts(end)},Word,,0,0,0,,"
                     f"{{\\pos({x + off},{y + off})\\1c&H000000&\\1a&H{sh_alpha}&\\3c&H000000&\\3a&H{sh_alpha}&\\bord4\\blur{blur}}}{w}")
        lines.append(f"Dialogue: 1,{ts(start)},{ts(end)},Word,,0,0,0,,"
                     f"{{\\pos({x},{y})\\bord1.5\\3c&H000000&\\3a&H90&}}{w}")
    path.write_text(head + "\n".join(lines) + "\n", encoding="utf-8")


def ff_filter_path(p: Path) -> str:
    """Escape a path for use inside an ffmpeg filtergraph option."""
    return str(p).replace("\\", "/").replace(":", "\\:").replace("'", "\\'").replace(",", "\\,")


# ---------------------------------------------------------------- main
def assemble(edl_path: Path, out_override: str | None, keep: bool) -> Path:
    edl = json.loads(edl_path.read_text())
    base = edl_path.parent.resolve()
    cache = Path(edl.get("cache_dir", DEFAULT_CACHE))
    cache = cache if cache.is_absolute() else base / cache
    out = Path(out_override or edl.get("output") or EDIT_DIR.parent / "out" / f"{edl_path.stem}.mp4")
    out = out if out.is_absolute() else (base / out)
    out.parent.mkdir(parents=True, exist_ok=True)

    work = Path(tempfile.mkdtemp(prefix="assemble-", dir=out.parent))
    print(f"episode {edl.get('episode', edl_path.stem)}: {len(edl['shots'])} shots -> {out}")

    segments: list[Path] = []
    seg_dur: list[float] = []
    captions: list[tuple[float, float, str]] = []
    overlays: list[tuple[Path, float, float, dict]] = []  # (png, start, end, cfg)
    sfx: list[tuple[Path, float, float, dict]] = []       # (file, global time, volume, cfg with offset/duration/fade)
    anims: list[tuple[str, Path, str, str, float]] = []   # (layer, frames dir, x expr, y expr, global start)
    shot_lens: list[tuple[str, float, float | None]] = []  # (id, duration, line start) for the pacing report
    t = 0.0
    dialogue_gain = float(edl.get("dialogue_volume", 1.0))

    shot_times: dict[str, tuple[float, float]] = {}
    missing: list[str] = []
    for i, shot in enumerate(edl["shots"]):
        sid = shot.get("id", f"S{i + 1:02d}")
        if shot.get("card"):  # clip-less title card shot (e.g. S04 black-box title, "RECORDING ENDS")
            c = shot["card"]
            png = work / f"card_{i:03d}.png"
            ransom.render(c["text"], png, max_width=int(c.get("max_width", 980)))
            seg = work / f"seg_{i:03d}_card.mp4"
            render_card(png, float(c.get("duration", 2.0)), seg, "static" if c.get("background") == "static" else None, 0)
            d = duration(seg)
            segments.append(seg)
            seg_dur.append(d)
            shot_times[sid] = (t, t + d)
            for s_ in shot.get("sfx", []):
                sfx.append((fetch(s_["path"], base, cache), t + float(s_.get("at", 0)), float(s_.get("volume", 0.8)), s_))
            print(f"  card  {sid:6} {d:5.2f}s @ {t:6.2f}  {c['text']!r}")
            t += d
            continue
        if not shot.get("clip"):  # not generated yet: grey slate so the episode still renders (animatic)
            missing.append(sid)
            pd = float(shot.get("dur", 1.8))
            src = work / f"slate_{i:03d}.mp4"
            label = f"{sid} MISSING" .replace(":", "")
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-t", f"{pd:.3f}", "-i", f"color=c=0x2a2a2a:s={W}x{H}:r={FPS}",
                 "-f", "lavfi", "-t", f"{pd:.3f}", "-i", f"anullsrc=r={SR}:cl=stereo",
                 "-vf", f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Black.otf:text='{label}':"
                        f"fontcolor=white@0.6:fontsize=80:x=(w-tw)/2:y=h*0.3",
                 "-shortest", *ENC_V, *ENC_A, str(src)])
            # keep a replacement "audio" (e.g. a V.O.) so the animatic already plays it
            shot = {**shot, "in": 0.0, "out": pd, "look": "none", "zoom": None, "fx": [],
                    "audio": ({**shot["audio"], "offset": 0.0} if shot.get("audio") else None)}
        else:
            src = fetch(shot["clip"], base, cache)
        t_in = float(shot.get("in", 0.0))
        t_out = float(shot["out"]) if "out" in shot else duration(src)
        if t_out <= t_in:
            raise SystemExit(f"{sid}: out ({t_out}) must be after in ({t_in})")

        title = shot.get("title")
        if isinstance(title, str):
            title = {"text": title}
        if title:
            png = work / f"title_{i:03d}.png"
            ransom.render(title["text"], png, max_width=int(title.get("max_width", 980)))
            mode = title.get("mode", "card")
            if mode == "card":
                cd = float(title.get("duration", 1.5))
                seg = work / f"seg_{i:03d}_card.mp4"
                bg = None if title.get("background", "blur") == "black" else src
                render_card(png, cd, seg, bg, t_in)
                d = duration(seg)
                segments.append(seg)
                seg_dur.append(d)
                for s in title.get("sfx", []):
                    sfx.append((fetch(s["path"], base, cache), t + float(s.get("at", 0)), float(s.get("volume", 0.8)), s))
                print(f"  card  {title['text']!r:28} {d:5.2f}s @ {t:6.2f}")
                t += d
            elif mode == "overlay":
                oat = float(title.get("at", 0.0))
                od = float(title.get("duration", min(1.5, t_out - t_in - oat)))
                overlays.append((png, t + oat, t + oat + od, title))
            else:
                raise SystemExit(f"{sid}: title mode must be 'card' or 'overlay'")

        seg = work / f"seg_{i:03d}.mp4"
        render_shot(src, t_in, t_out, seg, bool(shot.get("mute", False)),
                    dialogue_gain * float(shot.get("volume", 1.0)),
                    float(shot["lufs"]) if "lufs" in shot else None,
                    (fetch(shot["audio"]["path"], base, cache), float(shot["audio"].get("offset", 0.0)))
                    if shot.get("audio") else None,
                    shot.get("look", "none"), shot.get("zoom"), shot.get("af", ""), float(shot.get("hold", 0.0)))
        d = duration(seg)
        segments.append(seg)
        seg_dur.append(d)

        text = (shot.get("text") or "").strip()
        words = caption_words(text) if shot.get("captions", True) else []
        if words and shot.get("words"):
            # exact per-word timing (e.g. from a Whisper transcript), relative to the trimmed shot
            for s0, s1, w in shot["words"]:
                s0, s1 = max(0.0, float(s0)), min(d, float(s1))
                cw = caption_words(w)
                if cw and s1 > s0:
                    captions.append((t + s0, t + s1, " ".join(cw)))
        elif words:
            sp = shot.get("speech") or [0.0, d]
            # "speech" is either [start, end] for the whole line, or a list of phrase segments
            # [[start, end, "phrase"], ...] so words don't land in pauses (QC measures the bursts).
            segs = sp if sp and isinstance(sp[0], list) else [[sp[0], sp[1], text]]
            for s0, s1, phrase in segs:
                s0, s1 = max(0.0, float(s0)), min(d, float(s1))
                pw = caption_words(phrase)
                step = (s1 - s0) / max(1, len(pw))
                for k, w in enumerate(pw):
                    captions.append((t + s0 + k * step, t + s0 + (k + 1) * step, w))
        for s in shot.get("sfx", []):
            sfx.append((fetch(s["path"], base, cache), t + float(s.get("at", 0)), float(s.get("volume", 0.8)), s))
        sp0 = shot.get("speech")
        first = (sp0[0][0] if sp0 and isinstance(sp0[0], list) else (sp0[0] if sp0 else (0.0 if words else None)))
        shot_lens.append((sid, d, None if first is None else float(first)))
        for k, e in enumerate(shot.get("fx", [])):
            anims.append(render_fx(e, seg, d, t, work / f"fx_{i:03d}_{k}", base, cache, sid))
        shot_times[sid] = (t, t + d)
        print(f"  shot  {sid:6} {d:5.2f}s @ {t:6.2f}  {len(words):2d} words  {text[:40]!r}"
              + (f"  fx={[e['type'] for e in shot.get('fx', [])]}" if shot.get("fx") else ""))
        t += d

    total = t

    def anchor(sid_: str | None, end: bool = False) -> float:
        if sid_ is None:
            return 0.0
        if sid_ not in shot_times:
            raise SystemExit(f"cue refers to unknown shot {sid_!r}")
        return shot_times[sid_][1 if end else 0]

    def has_shots(c: dict, *keys: str) -> bool:
        miss = [c[k] for k in keys if k in c and c[k] not in shot_times]
        if miss:
            print(f"  skipping cue {Path(c['path']).name}: shot(s) {miss} not in this edit")
        return not miss

    for s in edl.get("sfx", []):
        if has_shots(s, "shot"):
            sfx.append((fetch(s["path"], base, cache), anchor(s.get("shot")) + float(s.get("at", 0)), float(s.get("volume", 0.8)), s))
    if missing:
        print(f"  NOTE: {len(missing)} shot(s) are grey slates (no clip yet): {', '.join(missing)}")

    # ---- concat with hard cuts (all segments share identical codec params)
    lst = work / "concat.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segments))
    joined = work / "joined.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined)])

    ass = work / "captions.ass"
    write_ass(captions, ass, edl.get("captions", {}))

    # ---- final pass: captions, title overlays, watermark, audio mix
    inputs = ["-i", str(joined)]
    n = 1
    fc = []
    cap_cfg = edl.get("captions", {})
    fontsdir = cap_cfg.get("fonts_dir")
    ass_opt = f"ass='{ff_filter_path(ass)}'" + (f":fontsdir='{ff_filter_path(Path(fontsdir))}'" if fontsdir else "")
    vlast = "0:v"

    def add_anims(layer: str) -> None:
        nonlocal n, vlast, inputs
        for k, (lay, d, x, y, st) in enumerate(anims):
            if lay != layer:
                continue
            inputs += ["-framerate", str(FPS), "-i", str(d / "%04d.png")]
            lbl = f"{layer}{k}"
            fc.append(f"[{n}:v]format=rgba,setpts=PTS-STARTPTS+{st:.3f}/TB[a{lbl}]")
            fc.append(f"[{vlast}][a{lbl}]overlay={x}:{y}:eof_action=pass:format=auto[v{lbl}]")
            vlast = f"v{lbl}"
            n += 1

    grade = edl.get("grade")
    if grade:
        fc.append(f"[{vlast}]{film_grade(grade if isinstance(grade, dict) else {})}[vg]")
        vlast = "vg"
    add_anims("under")  # screen/banner paste-overs sit under captions (and are NOT graded: exact brand pixels)
    fc.append(f"[{vlast}]{ass_opt}[v0]")
    vlast = "v0"

    for k, (png, a, b, cfg) in enumerate(overlays):
        inputs += ["-loop", "1", "-i", str(png)]
        y = float(cfg.get("y", 0.25))
        fc.append(f"[{n}:v]format=rgba[t{k}]")
        fc.append(f"[{vlast}][t{k}]overlay=(W-w)/2:{int(H * y)}-h/2:format=auto:"
                  f"enable='between(t,{a:.3f},{b:.3f})'[vt{k}]")
        vlast = f"vt{k}"
        n += 1

    add_anims("over")  # countdown, PART 2? fly-in

    wm = edl.get("watermark")
    if wm:
        wm_png = fetch(wm["path"], base, cache)
        inputs += ["-loop", "1", "-i", str(wm_png)]
        width = int(wm.get("width", 432))
        # Default per BIBLE 4b-A: centred at 75% of frame height. "margin_bottom" pins it to the bottom edge instead.
        wy = (f"H-h-{int(wm['margin_bottom'])}" if "margin_bottom" in wm
              else f"{int(H * float(wm.get('y', 0.75)))}-h/2")
        start = float(wm.get("start", 0))
        opacity = float(wm.get("opacity", 1.0))
        op = f",colorchannelmixer=aa={opacity}" if opacity < 1 else ""
        fc.append(f"[{n}:v]format=rgba,scale={width}:-1:flags=lanczos{op}[wm]")
        en = f":enable='gte(t,{start:.3f})'" if start > 0 else ""
        fc.append(f"[{vlast}][wm]overlay=(W-w)/2:{wy}:format=auto{en}[vw]")
        vlast = "vw"
        n += 1
    fc.append(f"[{vlast}]format=yuv420p[vout]")

    # audio
    fc.append(f"[0:a]aformat=sample_fmts=fltp:sample_rates={SR}:channel_layouts=stereo[dlg]")
    mix = []
    music = edl.get("music")
    music_list = music if isinstance(music, list) else ([music] if music else [])
    music_list = [m for m in music_list if has_shots(m, "from", "to")]
    duck_needed = [m for m in music_list if m.get("duck", True)]
    if duck_needed:
        fc.append(f"[dlg]asplit={1 + len(duck_needed)}" + "".join(f"[sc{j}]" for j in range(len(duck_needed))) + "[dlgm]")
        mix.append("[dlgm]")
    else:
        mix.append("[dlg]")
    di = 0
    for j, m in enumerate(music_list):
        mpath = fetch(m["path"], base, cache)
        inputs += ["-stream_loop", "-1", "-i", str(mpath)]
        m_start = anchor(m["from"]) + float(m.get("start", 0)) if "from" in m else float(m.get("start", 0))
        m_end = (anchor(m["to"], end=True) + float(m.get("end_pad", 0))) if "to" in m else float(m.get("end", total))
        m_end = min(m_end, total)
        vol = float(m.get("volume", 0.18))
        fade = float(m.get("fade", 1.0))
        seg_len = max(0.1, m_end - m_start)
        chain = (f"[{n}:a]aformat=sample_fmts=fltp:sample_rates={SR}:channel_layouts=stereo,"
                 f"atrim=start={float(m.get('offset', 0)):.3f}:duration={seg_len:.3f},asetpts=PTS-STARTPTS,"
                 f"volume={vol},afade=t=in:d={min(fade, seg_len / 2):.2f},"
                 f"afade=t=out:st={max(0, seg_len - fade):.3f}:d={min(fade, seg_len / 2):.2f},"
                 f"adelay={int(m_start * 1000)}:all=1")
        if m.get("duck", True):
            fc.append(chain + f"[mraw{j}]")
            fc.append(f"[mraw{j}][sc{di}]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m{j}]")
            di += 1
        else:
            fc.append(chain + f"[m{j}]")
        mix.append(f"[m{j}]")
        n += 1
    for j, (spath, at, vol, scfg) in enumerate(sfx):
        inputs += ["-i", str(spath)]
        fc.append(f"[{n}:a]aformat=sample_fmts=fltp:sample_rates={SR}:channel_layouts=stereo,"
                  f"{sfx_trim(scfg)}volume={vol},adelay={int(at * 1000)}:all=1[s{j}]")
        mix.append(f"[s{j}]")
        n += 1
    if len(mix) > 1:
        fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0:dropout_transition=0,"
                  "alimiter=limit=0.95:level=disabled[aout]")
    else:
        fc.append(f"{mix[0]}alimiter=limit=0.95:level=disabled[aout]")

    graph = work / "filter.txt"
    graph.write_text(";\n".join(fc))
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex_script", str(graph),
         "-map", "[vout]", "-map", "[aout]", "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-level", "4.2",
         "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", str(FPS * 2),
         *ENC_A, "-movflags", "+faststart", str(out)])

    if keep:
        print(f"  work dir kept: {work}")
    else:
        shutil.rmtree(work, ignore_errors=True)

    verify(out, total, len(edl["shots"]), len(captions))
    pacing_report(edl, shot_lens)
    return out


def pacing_report(edl: dict, shot_lens: list[tuple[str, float, float | None]]) -> None:
    """Warn against the reference rhythm: ~1.8 s average shot, <=5.2 s longest, line starts within 0.5 s."""
    pc = edl.get("pacing", {})
    target, longest, start_max = float(pc.get("avg", 1.8)), float(pc.get("max", 5.2)), float(pc.get("line_start", 0.5))
    lens = [d for _, d, _ in shot_lens]
    avg = sum(lens) / max(1, len(lens))
    print(f"pacing: avg shot {avg:.2f}s (target ~{target}s), longest {max(lens):.2f}s, {len(lens)} shots")
    warn = []
    if avg > target * 1.25:
        warn.append(f"average {avg:.2f}s is slow vs ~{target}s")
    for sid, d, st in shot_lens:
        if d > longest:
            warn.append(f"{sid} is {d:.2f}s (> {longest}s)")
        if st is not None and st > start_max:
            warn.append(f"{sid}: line starts at {st:.2f}s (> {start_max}s); move 'in' later")
    for w in warn:
        print(f"  PACING WARNING: {w}")


def verify(out: Path, expected: float, n_shots: int, n_words: int) -> None:
    info = probe(out)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    problems = []
    if (v["width"], v["height"]) != (W, H):
        problems.append(f"size {v['width']}x{v['height']}")
    if v["codec_name"] != "h264" or v.get("pix_fmt") != "yuv420p":
        problems.append(f"video {v['codec_name']}/{v.get('pix_fmt')}")
    if v["r_frame_rate"] not in (f"{FPS}/1",):
        problems.append(f"fps {v['r_frame_rate']}")
    if not a or a["codec_name"] != "aac":
        problems.append("audio not AAC")
    if abs(dur - expected) > 0.15:
        problems.append(f"duration {dur:.2f}s vs expected {expected:.2f}s")
    print(f"done: {out}  {dur:.2f}s  {v['width']}x{v['height']} {v['r_frame_rate']} "
          f"{v['codec_name']}+{a['codec_name'] if a else '-'}  shots={n_shots} caption-words={n_words}  "
          f"avg shot {dur / max(1, n_shots):.2f}s")
    if problems:
        raise SystemExit("VERIFY FAILED: " + "; ".join(problems))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edit_list", type=Path, help="episode JSON edit list, e.g. production/edit/ep01.json")
    ap.add_argument("-o", "--output", help="override the output path")
    ap.add_argument("--keep", action="store_true", help="keep the intermediate work dir (segments, captions.ass, filter graph)")
    args = ap.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            raise SystemExit(f"{tool} not found on PATH")
    assemble(args.edit_list.resolve(), args.output, args.keep)


if __name__ == "__main__":
    main()
