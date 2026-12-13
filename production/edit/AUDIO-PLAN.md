# Music and SFX plan

Rule: no copyrighted music. Use only Higgsfield-generated tracks or a licensed library made available through Higgsfield.
Quotes were taken on 2026-12-13 with `estimate_audio_cost` (free). **APPROVED by the user (2026-12-13). Music generated: 23.26 credits; see `music/README.md`. The generated key scream and whisper were dropped (the Keys have no voice).**

## Music: generate once, reuse across every episode
Model: `elevenlabs_music_v2_5`, instrumental (`force_instrumental: true`), 1 variation each. Quoted at **~0.145 credits per second**.

| Cue | Use in the edit (bible §4) | Length | Credits |
|---|---|---|---|
| `chase.m4a` | Cold open plus the final loop back to the chase: driving percussion and brass stabs | 30 s | 4.36 |
| `swell.m4a` | Emotional beat (the Jupiter view, the tear): strings and choir swell | 30 s | 4.36 |
| `drone.m4a` | Suspense ("Never open Hatch 9", 3 AM): low synth and cello drone | 60 s | 8.72 |
| `flashback.m4a` | "X DAYS EARLIER" setup and triumph: warm, light, hopeful | 30 s | 4.36 |
| `sting.m4a` | Twist hit / betrayal reveal: one big orchestral hit | 10 s | ~1.45 |
| **Total (one-time)** | | | **~23.3** |

In the edit, each cue is a `music` list entry with `start`/`end`/`volume`. It ducks under dialogue automatically. Bed volume is about 0.15–0.2; the sting plays at about 0.5 with `duck: false`.

## SFX
1. **Epidemic Sound library (via Higgsfield `search_sound_effects`)**: licensed stock, not copyrighted-music territory. Found already:
   - alarm: "Scifi, Alarm, Spaceship, Alert Beeps, Loop" (4 s), "Scifi, Alarm, Red Alert, Distorted Digital Beep" (39 s)
   - key jingle: "Objects, Keys, Jingle, In The Air" (11 s), "Objects, Keys, Jingle, Hand" (9 s)
   - We'd still search for a whoosh, a hatch hiss/clunk, a rocket rumble and a radio squelch for Houston.
   - Each `download_sound_effect` call uses download allowance (one track per video, re-downloaded for every new video). I need confirmation of whether that allowance costs credits on our plan; the tool does not quote it.
2. **Generated (`mirelo_text_to_audio`)** for sounds stock won't have, such as the **tiny screaming keys** and the whispered "turn me…": **0.5 credits per 2 s sound** → about 4 sounds = **~2 credits**, one-time.
3. **Free (ffmpeg)**: countdown beeps for the 3-2-1 ad timer, whooshes and risers, sub-bass hits.

## Status, 2026-12-13
- **Music:** done (see `music/README.md`). 23.26 credits.
- **SFX:** made our own instead, with `make_sfx.py` → `sfx/*.wav`, 0 credits. These are synthesized from oscillators and noise, so we own them outright. They're cruder than stock recordings but carry no license risk.
- **Epidemic Sound: ON HOLD, not downloaded.** Their published terms do not clearly cover our use:
  - Commercial use of their SFX needs a valid Pro/Enterprise subscription.
  - Their developer (Scale) sublicense covers end users' social posts but says advertising agencies producing campaign content for brand clients are not covered, and our posts are paid Cantina campaign content.
  - Outside YouTube safelisting, Epidemic "may claim the video to collect its ad revenue".
  - The Higgsfield-specific terms are not public.

  Before any download, someone has to confirm with Higgsfield support that downloads via their tool are licensed for monetized, sponsored posts on TikTok, Instagram and YouTube.
- **Keys' chant:** source log (latest decision wins)
  | Date | Decision | By |
  |---|---|---|
  | 2026-12-13 | Meme chant banned; make our own `keys_chant_ours.mp3` instead | Showrunner (user approved making our own) |
  | 2026-12-13 | **Use the MEME chant** `voice/keys_chant_meme.mp3` (Higgsfield audio 81dab365, from YTSFX). **USER DECISION, RISK ACCEPTED**: the user was told about the copyright/claim risk (BIBLE §3). Ban removed from `assemble.py`. | **User**, relayed by the Showrunner |

  It's used in the Keys shots 03/22/28, laid in or baked into the Wan clips, level-matched with per-shot `"lufs"`.
  Risk on record: platforms may mute or claim the audio, and campaign rule 9 ("nothing else copyrighted") could get a post rejected. The user accepted this.

## Original ask (for reference)
About **25 credits one-time** for a reusable music + SFX library, plus Epidemic downloads per video (allowance to confirm).
After that, each episode's sound costs 0 credits.
