#!/usr/bin/env python3
"""Suggest tight in/out points from each clip's speech (reference rhythm: ~1.8 s shots, line starts at once).

    python3 production/edit/cuts.py production/edit/ep01.json            # report only
    python3 production/edit/cuts.py production/edit/ep01.json --apply    # write in/out/speech into the edit list
    python3 production/edit/cuts.py some_clip.mp4                        # one clip

How it works: 20 ms RMS energy on the clip audio, a noise floor from the quietest 10%, speech = runs at
least 12 dB above the floor (short gaps < 0.25 s bridged, blips < 0.12 s dropped). The suggested cut is
in = first onset - pre-roll (default 0.08 s), out = last offset + tail (default 0.30 s, so a reaction can
land). The phrase segments go into "speech" so captions sit on the actual words.

Notes:
- Shots with "lock": true, or with no speech (pure action/SFX), are left alone; set those by eye.
- Veo/Wan ambience or a screaming swarm can read as speech. Check the report and the bursts it prints.
- Clips whose speech starts later than 0.5 s are flagged: the Video Creator prompt asks for "immediately".
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assemble import DEFAULT_CACHE, fetch  # noqa: E402

SR = 16000
HOP = 0.02


def energy(path: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    if x.size == 0:
        return np.zeros(0)
    # band-limit to the voice range so rumble and hiss don't count as speech
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(x.size, 1 / SR)
    X[(f < 120) | (f > 5000)] = 0
    x = np.fft.irfft(X, x.size)
    n = int(HOP * SR)
    frames = x[: x.size // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((frames ** 2).mean(1)) + 1e-9)


def bursts(e: np.ndarray, margin_db: float = 12, bridge: float = 0.25, min_len: float = 0.12) -> list[list[float]]:
    if e.size == 0:
        return []
    floor = np.percentile(e, 10)
    on = e > max(floor + margin_db, -50)
    segs, start = [], None
    for i, v in enumerate(np.append(on, False)):
        if v and start is None:
            start = i
        elif not v and start is not None:
            segs.append([start * HOP, i * HOP])
            start = None
    merged: list[list[float]] = []
    for s in segs:
        if merged and s[0] - merged[-1][1] < bridge:
            merged[-1][1] = s[1]
        else:
            merged.append(s)
    return [s for s in merged if s[1] - s[0] >= min_len]


def suggest(path: Path, pre: float, tail: float, clip_len: float) -> dict | None:
    b = bursts(energy(path))
    if not b:
        return None
    t_in = max(0.0, b[0][0] - pre)
    t_out = min(clip_len, b[-1][1] + tail)
    return {"in": round(t_in, 2), "out": round(t_out, 2), "bursts": b,
            "speech_rel": [[round(s - t_in, 2), round(e - t_in, 2)] for s, e in b], "late_start": b[0][0] > 0.5}


def clip_len(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout
    return float(out.strip() or 0)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", type=Path, help="edit list .json or a single clip")
    ap.add_argument("--pre", type=float, default=0.08)
    ap.add_argument("--tail", type=float, default=0.30)
    ap.add_argument("--apply", action="store_true", help="write in/out (and speech segments) into the edit list")
    a = ap.parse_args()

    if a.target.suffix.lower() != ".json":
        p = a.target.resolve()
        s = suggest(p, a.pre, a.tail, clip_len(p))
        print(json.dumps(s, indent=1) if s else "no speech found")
        return

    edl_path = a.target.resolve()
    edl = json.loads(edl_path.read_text())
    base = edl_path.parent
    cache = Path(edl.get("cache_dir", DEFAULT_CACHE))
    cache = cache if cache.is_absolute() else base / cache
    total_old = total_new = 0.0
    for i, shot in enumerate(edl["shots"]):
        sid = shot.get("id", f"S{i + 1:02d}")
        if shot.get("card") or not shot.get("clip"):
            print(f"{sid:6} skip ({'title card' if shot.get('card') else 'no clip yet'})")
            continue
        src = fetch(shot["clip"], base, cache)
        L = clip_len(src)
        old = (float(shot.get("in", 0)), float(shot.get("out", L)))
        total_old += old[1] - old[0]
        s = None if shot.get("lock") else suggest(src, a.pre, a.tail, L)
        if s is None:
            why = "locked" if shot.get("lock") else "no speech found (set by eye)"
            print(f"{sid:6} keep {old[0]:.2f}-{old[1]:.2f} ({old[1] - old[0]:.2f}s)  {why}")
            total_new += old[1] - old[0]
            continue
        d = s["out"] - s["in"]
        total_new += d
        flag = "  LATE START (>0.5s in the clip)" if s["late_start"] else ""
        print(f"{sid:6} {old[0]:.2f}-{old[1]:.2f} -> {s['in']:.2f}-{s['out']:.2f} ({d:.2f}s)  "
              f"bursts {[[round(x, 2) for x in b] for b in s['bursts']]}{flag}")
        if a.apply:
            shot["in"], shot["out"] = s["in"], s["out"]
            text = (shot.get("text") or "").split()
            segs = s["speech_rel"]
            if len(segs) == 1 or not text:
                shot["speech"] = segs[0] if len(segs) == 1 else [segs[0][0], segs[-1][1]]
            else:  # spread the words over the bursts by burst length
                lens = np.array([e - b for b, e in segs])
                counts = np.maximum(1, np.round(lens / lens.sum() * len(text))).astype(int)
                while counts.sum() > len(text):
                    counts[counts.argmax()] -= 1
                while counts.sum() < len(text):
                    counts[counts.argmax()] += 1
                out, k = [], 0
                for (b, e), c in zip(segs, counts):
                    if c > 0:
                        out.append([b, e, " ".join(text[k:k + c])])
                        k += c
                shot["speech"] = out
    n = len(edl["shots"])
    print(f"\ntotal {total_old:.1f}s -> {total_new:.1f}s, avg shot {total_old / max(1, n):.2f}s -> {total_new / max(1, n):.2f}s "
          f"(reference ~1.84s)")
    if a.apply:
        edl_path.write_text(json.dumps(edl, indent=2) + "\n")
        print(f"written: {edl_path}")


if __name__ == "__main__":
    main()
