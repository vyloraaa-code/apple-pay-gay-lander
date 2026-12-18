#!/usr/bin/env python3
"""Mix-and-match takes of the same Cantina prompt.

Cantina renders the same prompt differently each time, and some shots come out
broken. Generate the prompt 2-4 times, then:

  1) split   - cut every take into shots and make a contact sheet per take
       python3 mixmatch.py split out/mm take_a.mp4 take_b.mp4 take_c.mp4

  2) pick    - write a pick list (JSON) naming the best shot for each beat, in order:
       [{"take": "a", "shot": 1}, {"take": "c", "shot": 2, "in": 0.2, "out": 2.4}, ...]
     ("in"/"out" are optional trims in seconds inside that shot)

  3) build   - join the picked shots into one video, normalised to 1080x1920/30fps
       python3 mixmatch.py build out/mm picks.json out/mm/joined.mp4

The joined video then goes through the normal finishing pass (watermark, music,
middle + final CTA, captions).
"""
import json
import os
import re
import subprocess
import sys

W, H, FPS = 1080, 1920, 30
THRESH = 0.15  # scene-change score; lower = more cuts


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "csv=p=0", path]).stdout.strip()
    return float(out)


def scene_cuts(path, thresh=THRESH):
    """Return the times (s) where a new shot starts, using ffmpeg scene scores."""
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", path, "-vf",
         f"select='gt(scene,{thresh})',showinfo", "-an", "-f", "null", "-"],
        text=True, capture_output=True)
    times = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    cuts, last = [], -10.0
    for t in times:
        if t - last >= 0.6:  # ignore flashes / double hits
            cuts.append(t)
            last = t
    return cuts


def split(outdir, takes):
    os.makedirs(outdir, exist_ok=True)
    index = {}
    for i, path in enumerate(takes):
        tag = chr(ord("a") + i)
        dur = duration(path)
        bounds = [0.0] + [c for c in scene_cuts(path) if 0.3 < c < dur - 0.3] + [dur]
        shots = []
        for n in range(len(bounds) - 1):
            s, e = bounds[n], bounds[n + 1]
            if e - s < 0.4:
                continue
            mid = s + (e - s) / 2
            thumb = os.path.join(outdir, f"{tag}_{len(shots)+1:02d}.jpg")
            run(["ffmpeg", "-y", "-v", "error", "-ss", f"{mid:.2f}", "-i", path,
                 "-frames:v", "1", "-vf", "scale=270:-1", thumb])
            shots.append({"shot": len(shots) + 1, "start": round(s, 2),
                          "end": round(e, 2), "thumb": thumb})
        index[tag] = {"file": os.path.abspath(path), "duration": round(dur, 2),
                      "shots": shots}
        # contact sheet with shot numbers burned in
        thumbs = [s["thumb"] for s in shots]
        cols = 6
        rows = (len(thumbs) + cols - 1) // cols
        inputs, filt = [], []
        for k, t in enumerate(thumbs):
            inputs += ["-i", t]
            filt.append(f"[{k}:v]drawtext=text='{tag}{k+1}':x=8:y=8:fontsize=28:"
                        f"fontcolor=white:box=1:boxcolor=black@0.6[t{k}]")
        if thumbs:
            pad = cols * rows - len(thumbs)
            labels = "".join(f"[t{k}]" for k in range(len(thumbs)))
            if pad:
                filt.append(f"color=black:s=270x480:d=1[blank]")
                filt.append(f"[blank]split={pad}" + "".join(f"[p{j}]" for j in range(pad)))
                labels += "".join(f"[p{j}]" for j in range(pad))
            filt.append(f"{labels}xstack=inputs={cols*rows}:layout=" + "|".join(
                f"{(k % cols)*270}_{(k // cols)*480}" for k in range(cols * rows))
                + ":fill=black[out]")
            run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex",
                 ";".join(filt), "-map", "[out]", "-frames:v", "1",
                 os.path.join(outdir, f"sheet_{tag}.jpg")])
        print(f"take {tag}: {len(shots)} shots, {dur:.1f}s  ({path})")
    with open(os.path.join(outdir, "index.json"), "w") as f:
        json.dump(index, f, indent=2)
    print("wrote", os.path.join(outdir, "index.json"))


def build(outdir, picks_path, out_path):
    index = json.load(open(os.path.join(outdir, "index.json")))
    picks = json.load(open(picks_path))
    parts = []
    for n, p in enumerate(picks):
        take = index[p["take"]]
        shot = take["shots"][p["shot"] - 1]
        s = shot["start"] + float(p.get("in", 0))
        e = shot["start"] + float(p["out"]) if "out" in p else shot["end"]
        part = os.path.join(outdir, f"part_{n:02d}.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-to", f"{e:.3f}",
             "-i", take["file"],
             "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1",
             "-af", "aresample=48000,aformat=channel_layouts=stereo",
             "-c:v", "libx264", "-preset", "fast", "-crf", "17",
             "-c:a", "aac", "-b:a", "192k", part])
        parts.append(part)
        print(f"{n+1:2d}. take {p['take']} shot {p['shot']}  {s:.2f}-{e:.2f}s")
    lst = os.path.join(outdir, "parts.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.abspath(x)}'\n" for x in parts)
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", out_path])
    print(f"wrote {out_path} ({duration(out_path):.1f}s)")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "split":
        split(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) == 5 and sys.argv[1] == "build":
        build(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        print(__doc__)
        sys.exit(1)
