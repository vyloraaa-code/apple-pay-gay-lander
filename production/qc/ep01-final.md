# QC: EP01 "The 2011 Jupiter Incident, Part 1", FINAL PRE-POST GATE
Checked on 2026-12-13: **v1 render**, Higgsfield media `740ea149-17f2-4aa0-b683-618026e66bda` (edit list `production/edit/ep01.json` @ 6b25520).
Method:
- ffprobe and EBU R128 loudness;
- frames every 0.5 s (143 frames), plus an automatic watermark-presence check on every one;
- 1 fps contact sheets;
- a banner zoom for the corners;
- a full-video transcript (whisper small.en);
- the last frame and the closing audio checked separately.

## Technical
| Item | Result | Value |
|---|---|---|
| Resolution, fps, codecs | ✅ | 1080×1920, 30 fps, H.264 / AAC 48 kHz stereo |
| Length | ✅ | 71.53 s (target 60–95) |
| Loudness | ✅ | −15.7 LUFS integrated, peak −0.5 dBFS |
| Shots | ✅ | 29 clips + 3 cards ("RECOVERED BLACK BOX…", "25 YEARS EARLIER"/"2011", "RECORDING ENDS"), about 2.3 s average |

## Campaign rules: the pre-post checklist
| # | Rule | Result | Evidence |
|---|---|---|---|
| 1 | **Watermark visible by 5 s and to the end** | ✅ | The "Made with cantina" banner is detected in **all 143 sampled frames, 0.0 s → 71.5 s**, plus the very last frame. It's centered at about 75% height and about 40% width, matching §4b-A. |
| 1b | No black corners | ✅ | The zoomed banner shows clean transparent rounded corners over the background. |
| 2 | **Mid-video Cantina ad in the first 50%** | ✅ | Shots 10–11 run **21.50–26.91 s (30–38%)**: Piegengoo's phone shows the real Cantina app screen ("Create a video", Featured Bots), with the **3-2-1 badge** at 22–24 s. Lines heard: "Cuh smile! I'm filming this on Cantina." / "Download Cantina." It fits the story (he's filming the launch). |
| 3 | **Ending ad** | ✅ | Shot 29 runs 68.42–71.53 s: Oalgo in the cockpit with Jupiter behind him holds the **"Made with cantina" banner** in both hands. **"PART 2?"** flies in at the top. Heard: "Part 2. Download Cantina." (at 69.0–72.0 s). The NASA-logo tail of the raw clip is cut ✅. |
| 4 | **Oalgo is the main character, in his Cantina voice** | ✅ (per the Voice stage) | Oalgo carries the hook, the backstory voice-overs, the emotional beat, the last words and the ending. The Voice stage reports all Oalgo lines swapped to the Cantina voice ("Oalgo clean"), loudness-matched, plus the 05/07 voice-over in the same voice. *QC can't compare voice identity against the Cantina sample automatically. **The user should do one listen** to confirm it's his official voice before posting.* |
| 5 | **Keys + Jupiter + Oalgo in the plot** | ✅ | Brass Oalgo-faced Keys chase him (hook, door breach, loop), and Jupiter is reached and shown (13–15, 24, 29). It's built on the meme's black-box/traitor lore. |
| 6 | **English only** | ✅ | The full transcript is English. Captions and cards are English. |
| 7 | **Nothing banned** | ✅ with recorded waivers | No sexual content, nothing aimed at kids, nothing illegal, no self-harm lines (the chant has no taunt meaning in context), no real brands or agency logos (the NASA tail is cut; the patches are the master design). The mild kid teasing is shown as wrong. **Accepted user risks, as recorded:** (a) the closeness of the story and "Bex" to the competitor's Part 1 (bible §3), (b) the original **meme chant audio** for the Keys (bible §3). |
| 8 | **`#madewithcantina` is the first hashtag** | ✅ | See the caption below. |
| 9 | **Caption ready** | ✅ | Below. |
| — | Hook in the first 2 s | ✅ | 0.00 s: Oalgo running from the swarm, "HELP! THE KEYS ARE CHASING ME!" |
| — | Captions | ✅ | One word at a time, bold white uppercase with a shadow, centered above the banner. Kept clear of the banner. |
| — | All script lines present | ✅ | All 23 dialogue lines and both voice-overs are heard in order (with "Cuh" heard as "Kha"). The chant is at 03, 22 and 28. |
| — | Normal gravity, on-model cast | ✅ | Every clip was gated individually (`ep01-clips.md`); the final cut uses only the approved trims. |

## Soft notes (don't block posting)
1. **The last word is tight.** "Cantina" in the closing line ends at about 71.4–72.0 s against a 71.53 s end, and the audio is still at −19 to −26 dB on the last frame. It transcribes fully (0.95), but a **0.3–0.5 s tail hold** on the final frame would keep it from feeling clipped.
2. The "PART 2?" title isn't on the very last frame (it's on 69–71 s). Fine, or hold it through the tail above.
3. Piegengoo's S26 voice swap is pending per the Voice stage. If it ships raw, his voice in 26 may differ slightly from his other shots. Minor.

## Budget
The all-in ledger is **687.61**. Excluding the one-time cast sheets, references, research and the music library (about 45), **EP01 ≈ 642 of the 650 cap** ✅. That includes the pilot iterations and the user-approved overages.

## VERDICT: ✅ PASS, ready to post
This assumes the user's one listen confirms Oalgo's Cantina voice. Applying soft note 1 is recommended (free, in the edit).

## Caption and hashtags (copy-paste)
```
The 2011 Jupiter Incident 🔑 He dreamed of Jupiter his whole life… then someone opened the door 👀 Part 2?

#madewithcantina #jupiterincident #jupiter2011 #keyskeyskeys #oalgo #2011jupiterincident #aistory
```
Pinned comment (Cantina-related, rule 8): `Made this with Cantina 🔑 Would YOU have trusted Bex? 👀`

## After posting (rules 8 and 10)
- Submit the post link right away. Never delete a post. No fake engagement.
- At 100K+ views: pin a Cantina comment and reply (Instagram and YouTube), or like and reply (TikTok).
- Watch that at least 35% of viewers come from the US, UK and Canada.

---

## Re-check: v1.1, media `6c90a5f5-8083-4839-900c-336ba4b0dddb` (2026-12-13)
- **72.00 s**, 1080×1920, 30 fps, −15.7 LUFS, peak −0.4 dBFS ✅.
- **Content unchanged:** I compared 14 sampled frames across 0–67.5 s with v1 and the pixel difference is 0.0, so every v1 gate result carries over ✅.
- **Watermark:** present in all 144 frames sampled every 0.5 s, 0.0 → 71.5 s ✅.
- **Soft note 1, the tail, is fixed:** "Download Cantina." finishes (Cantina at 0.94), the audio decays to silence (−inf dB) over the final ~0.3 s, and the last frame holds ✅.
- **Soft note 2 is fixed:** "PART 2?" flies in and stays to the final frame, high at the top, clear of Oalgo's face ✅. The "CANTINA!" caption lands on the word ✅.
- S26's Piegengoo swap is included (per the Editor), so soft note 3 is closed.

**VERDICT v1.1: ✅ PASS. This is the version to post.** The only remaining pre-post step is the user's one listen to confirm Oalgo's official Cantina voice. The caption and hashtags above are unchanged.
