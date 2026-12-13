# Edit

The Editor keeps its edit decision lists and ffmpeg scripts here. Rendered videos go in `../out/` (gitignored) and are **never committed**.

## Files
| File | What it does |
|---|---|
| `assemble.py` | Builds an episode from a JSON edit list: download → trim → normalize to 1080x1920 at 30 fps → hard-cut concat → one-word captions → ransom title cards → watermark → music/SFX mix → H.264/AAC mp4. |
| `cuts.py` | Suggests tight in/out points from each clip's speech (reference rhythm: ~1.8 s shots, line starts at once); `--apply` writes them, plus word-timed `speech` segments, into the edit list. |
| `fx.py` | Animated overlays for the bible §4b ad beats: the 3-2-1 countdown circle, the "PART 2?" fly-in, and the screen/banner paste-over (fixed, keyframed or auto-tracked 4-point warp). |
| `make_sfx.py` → `sfx/*.wav` | Our own synthesized SFX library (alarm, whoosh, boom, hatch, rumble, shutter, countdown beeps, key jingle, riser). 0 credits, no license risk. |
| `stems/` | Audio prepared for the Voice session, e.g. the normalized dialogue cut from a clip before the Oalgo voice swap. |
| `ep01-pilot.json` | Pilot cut: shots 01 + 03 (waiting on clip 03 and the swapped voice). |
| `music/` | Our generated music cues (chase, swell, drone, flashback, sting). See `music/README.md`. |
| `AUDIO-PLAN.md` | Music/SFX sourcing plan with credit quotes (awaiting approval). |
| `ransom.py` | Renders ransom-note title PNGs ("3 DAYS EARLIER") with a transparent background. Run it alone to preview: `python3 ransom.py "3 DAYS EARLIER" /tmp/t.png`. |
| `make_test_assets.py` | Makes free dummy inputs (4 colour-bar clips, a music bed, a whoosh, and a synthetic moving "phone" clip with ground-truth corners for the tracker) in `../out/test-assets/`. |
| `ep00-test.json` | End-to-end test edit list built on the dummy clips. |
| `assets/made-with-cantina-banner.png` | Official "Made with cantina" watermark (2000x736, alpha). Copy of `../brand/`. |
| `assets/cantina-app-screen.png` | Official app screenshot for the mid-video phone ad (bible §4b-B). |
| `epNN.json` | One edit list per real episode. |

## Requirements
`ffmpeg` + `ffprobe` (with libass and libx264), Python 3.10+, `pip install pillow opencv-python-headless numpy` (OpenCV is only needed for `paste` effects and the test phone clip), `curl` for clip URLs.
Caption font: **Inter Black** (installed system-wide here; elsewhere install Inter or set `captions.font` / `captions.fonts_dir`).

## Run it
From the repo root:
```bash
# one-time test, costs nothing
python3 production/edit/make_test_assets.py
python3 production/edit/assemble.py production/edit/ep00-test.json        # -> production/out/ep00-test.mp4

# a real episode
python3 production/edit/assemble.py production/edit/ep01.json             # -> production/out/ep01.mp4
python3 production/edit/assemble.py production/edit/ep01.json --keep      # keep segments, captions.ass, filter graph for debugging
```
At the end the script verifies the export (1080x1920, 30 fps, H.264 yuv420p, AAC, expected duration) and fails loudly if anything is off.
Downloaded clips are cached in `production/out/cache/`, so re-running after an edit only re-encodes.

## Edit list format (`epNN.json`)
Relative paths resolve against the JSON file's folder. Times are seconds.
```jsonc
{
  "episode": "ep01",
  "output": "../out/ep01.mp4",                 // optional; default ../out/<json name>.mp4
  "dialogue_volume": 1.0,                       // gain on all clip audio
  "captions": { "font": "Inter Black", "size": 104, "y": 0.55,   // y = fraction of frame height
                "shadow_blur": 9, "shadow_offset": 6, "shadow_alpha": "50" },
  "watermark": { "path": "assets/made-with-cantina-banner.png",   // PNG with alpha; URL also OK
                 "width": 432, "y": 0.75, "start": 0, "opacity": 1.0 },  // y = centre height; or "margin_bottom": px
  "music": { "path": "music/bed.m4a", "volume": 0.18, "duck": true, "fade": 1.0,
             "start": 0, "end": 95, "offset": 0 },   // or a list of cues for swells/drones
  "sfx": [ { "path": "sfx/alarm.wav", "at": 0.0, "volume": 0.6 } ],  // global timeline
                                                // optional per SFX: "offset" (s into the file), "duration", "fade" (out)
  "shots": [
    {
      "id": "S01",
      "clip": "https://.../veo_clip.mp4",      // URL or local path
      "in": 0.4, "out": 2.3,                    // trim to the spoken line (out defaults to clip end)
      "text": "Help! The keys are chasing me!", // captioned one word at a time
      "speech": [0.1, 1.8],                     // optional: when the line is spoken, relative to the trimmed shot
                                                // or phrase segments: [[0.0, 0.6, "Help!"], [1.4, 2.9, "The keys are chasing me!"]]
      "volume": 1.0, "mute": false, "captions": true,
      "lufs": -16,                              // optional: loudness-match this shot's audio (Wan chant clips vs Veo dialogue)
      "audio": { "path": "stems/ep01_s01_oalgo.wav", "offset": 0.0 },   // optional: replace the clip's sound (voice-swapped line);
                                                // offset = clip time where the file starts
      "title": { "text": "3 DAYS EARLIER", "mode": "card", "duration": 1.5, "background": "blur" },
      "sfx": [ { "path": "sfx/jingle.wav", "at": 0.2, "volume": 0.5 } ],  // relative to shot start
      "fx": [ ... ]                             // animated overlays, see below
    }
  ]
}
```
- **Captions:** words are spread evenly across `speech` (default: the whole shot). Punctuation at word ends is stripped except `?` and `!`.
- **Title `mode: "card"`** inserts a standalone segment *before* the shot (ransom title over a blurred, darkened frame of that shot, or `"background": "black"`). **`mode: "overlay"`** draws it on top of the first `duration` seconds of the shot at height `y` (default 0.25). `"title": "TEXT"` is shorthand for a 1.5 s card.
- **Watermark** (bible §4b-A) is centred horizontally, ~40% of the width (432 px), centred at 75% of the frame height, from `start` (default 0 s) to the last frame. Alpha is preserved, so there are no black corners. Rule 5 needs it visible by 5 s; keep `start` at 0.
- **Music** loops if shorter than its cue, fades in and out, and by default ducks under dialogue (sidechain compression). Set `"duck": false` for stingers. Use a list of cues for orchestral swells or a suspense drone.
- Audio is mixed without normalization and then peak-limited at -0.4 dBFS.

## Movie look and pacing (user direction, 2026-12-13)
```jsonc
"grade": { "strength": 1.0, "grain": 5, "vignette": true },   // global light film grade + luma grain; omit for none
"pacing": { "avg": 1.8, "max": 5.2, "line_start": 0.5 },        // optional; these are the defaults (from the reference)
// per shot:
"look": "alarm",   // flashback | night | alarm | warm | none: a per-scene grade so one scene's clips match
"lock": true       // cuts.py leaves this shot's in/out alone (chant, action, SFX-only shots)
"zoom": 1.15       // centre punch-in; or [1.0, 1.2] for a smooth push-in across the shot
"hold": 0.45       // freeze the last frame this long while the audio finishes (a line that outlasts a forced picture cut)
```
- The grade runs on the picture **before** paste-overs, captions, titles and the watermark, so the app screen and banner stay pixel-exact.
- After every render `assemble.py` prints a **pacing report** and warns when the average shot is over ~1.8 s × 1.25, a shot runs over 5.2 s, or a line starts later than 0.5 s into its shot.
- Workflow for a tight cut: fill `epNN.json` with clips → `python3 production/edit/cuts.py production/edit/epNN.json` (check the bursts it prints) → `--apply` → render → read the pacing report. Lock any shot where ambience, screams or the chant fool the speech detector.

## Ad-beat effects (`fx`, bible §4b)
Shot-level list. `at` is seconds from the start of that shot. An effect may run past the shot's end into the next shots; the countdown does this across the 2-shot phone ad. Coordinates are in the 1080x1920 output frame.
```jsonc
// 4b-B: blue 3-2-1 countdown circle, top-left, over the phone-ad shots
{ "type": "countdown", "at": 0.0, "duration": 3.0, "from": 3, "size": 150, "x": 48, "y": 170 }

// 4b-C: "PART 2?" letters fly in, overshoot, settle, then idle-wobble until the shot ends
{ "type": "flyin", "text": "PART 2?", "at": 0.0, "y": 0.15, "style": "ransom" }   // style "bold" = caption font

// Fallback when Veo warps the phone screen or the banner sign: paste the exact PNG onto a quad.
// corners are TL, TR, BR, BL in the frame.
{ "type": "paste", "image": "assets/cantina-app-screen.png", "track": true, "radius": 0.06,
  "corners": [[390,470],[810,470],[810,1330],[390,1330]] }               // auto-track from these starting corners
{ "type": "paste", "image": "assets/made-with-cantina-banner.png",
  "keys": [ { "t": 0.0, "corners": [[260,1050],[820,1030],[830,1250],[250,1260]] },
            { "t": 3.0, "corners": [[200,1020],[880,995],[895,1265],[185,1285]] } ] }   // keyframed (e.g. slow push-in)
```
- Layering: paste-over → captions → titles / countdown / fly-in → watermark (on top of everything, so it is never covered).
- **Tracking** uses OpenCV optical flow with a per-frame RANSAC homography on features in and around the screen (bezel, hand). On the synthetic test phone it held **≤0.7 px corner error** over 3 s of movement and tilt. To get starting corners, grab the first frame of the trimmed shot (`ffmpeg -ss <in> -i clip.mp4 -vf scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920 -frames:v 1 f.png`) and read the 4 screen corners off it. With `--keep`, each paste writes its per-frame `quads.json` for checking. If tracking drifts on a real clip, fall back to `keys`.
- `duration` defaults to the rest of the shot for `paste` and `flyin`. `radius` rounds the pasted image's corners (phone screens about 0.06).

## Audio rules
- The Keys' only sound is the **meme chant** `../voice/keys_chant_meme.mp3` (Higgsfield audio 81dab365): a **user decision with the copyright/claim risk accepted** (BIBLE §3). It is laid in by the Editor or baked into the Wan clips for the Keys shots (03/22/28). Level-match those clips with `"lufs"`.
- SFX come from `sfx/` (ours). Epidemic Sound SFX are **on hold** until the license for monetized, sponsored campaign posts is confirmed (see `AUDIO-PLAN.md`).

## Before a real export
1. Add the music and SFX files (sourcing plan in `AUDIO-PLAN.md`), then set their volumes (a bed at about 0.15–0.2 sits under dialogue).
2. Fill `epNN.json` from the approved script's shot list and the clip IDs/URLs in `../ASSETS.md`.
