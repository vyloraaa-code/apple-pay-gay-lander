# Voice & Lip Sync plan: Oalgo's Cantina voice

Status: **planning only, 0 credits spent.** All prices below come from Higgsfield's free `estimate_*` tools (2026-12-13).

## 0. Something already in the workspace
`list_voices` shows a cloned voice that already exists:

| Name | voice_id | voice_type |
|---|---|---|
| **Oalgo clean** | `73867e00-f8d4-42b8-a998-a9d8e06b1298` | element |
| Peigengoo clean | `f2e8ab12-7c62-4ba3-af11-9a9f5a94dbdf` | element |

**The user must confirm that "Oalgo clean" was cloned from a recording of the official Cantina Oalgo bot.**
If it was, step A costs nothing and the user doesn't need to record anything. If they're not sure, record a new sample (section 3) and clone it again.

## 1. Pipeline (cheapest reliable)

**A. Build the reusable voice (one time only)**
- Tool: `create_voice`, a widget that uploads the recording and clones it in one step. It needs clean speech, about 10 s to 3 min long.
- Result: a `voice_id` with `voice_type: element`. Wait until `list_voices` reports it as ready (`completed`) before using it.
- Cost: a one-time voice-clone fee charged on success. No estimate tool covers it, so the widget shows the price.
- Record the ID in the `ASSETS.md` voice section.

**B. Convert each Oalgo line in a finished Veo clip (every Oalgo shot)**
- Tool: `voice_change` with `video_id` (the Veo job ID), `voice_id` (Oalgo), and `voice_type: element`.
- It replaces the spoken voice but **keeps the original timing** and re-merges the audio, so the mouth movements Veo made still match. That usually means no re-sync is needed.
- **Cost: 1 credit per clip** (quoted the same for 4 s and 6 s).
- ⚠️ voice_change revoices **every** voice in the clip. Use it only on shots where Oalgo is the only speaker. The bible's "one spoken line per shot" rule already ensures that. The Script Writer and Video Creator must keep other characters silent in Oalgo's shots. Background SFX/jingles may come out changed. If they do, the Editor puts the SFX back in post.

**C. Re-sync the lips (only when QC flags a drift)**
- Default tool: `sync_so` (Sync Lipsync 3). Inputs: `input_video` = the voice-changed clip and `input_audio` = its audio track. Use `active_speaker_detection` with a point on Oalgo's face when other faces are in frame.
  **Cost: 3.6 credits per second, so 14.4 for 4 s and 21.6 for 6 s.**
- Alternative tool: `intone` in video-to-video mode (one source video plus one recording). It can only be priced with real media, so I'll quote it on the first real clip and use whichever is cheaper.
- We expect to need it rarely. Voice change preserves the timing, so a re-sync is needed only when the new voice's phrasing lands visibly off the lips.

**D. Fallback when voice_change sounds wrong (e.g. Veo's delivery is too different)**
1. Generate the line directly in Oalgo's voice with TTS: `elevenlabs_v4_turbo` (**0.15 cr/line**) or `seed_audio` (**0.4 cr/line**), using `voice_type: element`.
2. Lip-sync the clip to it with `sync_so` (14.4 cr per 4 s).
That makes **~14.6 cr per line**. Use it only per flagged line, and the flagged line also uses up its one retake.

## 2. Cost

| Item | Credits |
|---|---|
| Voice clone (one time) | clone fee; **0 if "Oalgo clean" is confirmed** |
| voice_change, per Oalgo line | **1** |
| sync_so re-sync, per flagged 4 s line | 14.4 |
| TTS + sync fallback, per flagged 4 s line | ~14.6 |

**Per episode (~12 Oalgo lines):**
- Base case: 12 × 1 = **12 cr**
- With 1 re-sync: 12 + 14.4 = **~26 cr**. This is over the ~20 voice line in the bible's budget. Any 2nd re-sync goes to the Showrunner for approval.
- Worst sensible case: 12 + 2 × 14.4 = **~41 cr** (taken from the retakes pool, with the Showrunner's OK).

Rules: quote before every batch, log every paid call in `LEDGER.md`, one retake per shot, never loop.

## 3. What the user must provide

1. **Yes/no: was the "Oalgo clean" voice cloned from the official Cantina Oalgo bot?** If yes, nothing else is needed.
2. If no or unsure: **a clean 30–60 second recording of the Oalgo bot speaking, exported from the Cantina app** (cantina.com/users/oalgoo), with no music, no other voices and no notification sounds.

**How to record it on a phone:**
- Open a chat with Oalgo in the Cantina app and ask him for long answers. For example: "Tell me the full story of the Jupiter Incident in detail" or "Describe your favourite meal for a whole minute". Try to get a mix of calm, excited and sad lines.
- Turn on Do Not Disturb, set the volume to max, and use no headphones.
- **Best:** use the phone's built-in screen recorder with *internal audio*. On iPhone, open Control Centre → Screen Recording; the mic stays off and the app's sound is captured. On Android, use Screen recorder → "Media sounds" / "Device audio" only. The video file is fine because we only use its audio.
- **Backup:** play the voice from one phone and record it with a voice-memo app on a second phone held about 20 cm away, in a quiet room with soft furnishings.
- Keep only the Oalgo speech. Trim out your own messages and silences longer than 1 s. Aim for 30–60 s in total; several short clips are fine.
- Send it as m4a, mp3, wav or mp4. The upload goes through the `create_voice` widget's Upload tab.

## 4. Inputs needed from other stages
- The Video Creator's Veo job IDs for every Oalgo shot (from `ASSETS.md`), with each shot's line text.
- Confirmation that no one else speaks in those shots.
