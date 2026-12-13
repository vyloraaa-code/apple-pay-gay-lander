# QC: EP01 CLIPS gate
QC downloads each clip and checks: the frames at 4–8 fps, face and mouth crops, the audio levels over time (ffmpeg astats), and ffprobe.
**Limitation:** this session can't download a speech-to-text model (huggingface.co is blocked by the network policy), so **QC can't transcribe the words automatically.** QC checks that speech is present, its timing against the mouth, and that there's one speaker by the shape of the audio. **The exact words need one human listen**, or allowing huggingface.co in the environment so QC can run Whisper locally for free.

## Pilot: shot 01, c92532ae (veo3_1, 4 s), 2026-12-13
**Technical:** 720×1280, 24 fps, H.264, AAC 48 kHz stereo, 4.0 s. No burned-in text or subtitles seen ✅. No music bed: the quiet parts sit around −35 dB with no sustained tone ✅.

| Check | Result | Findings |
|---|---|---|
| **Character consistency** | ✅ | Oalgo matches sheet 4963a161 in every frame: the egg dome, puffy cheeks, pouting lip and tan skin. No morphing. Suit: blue ring, flag on the left arm, the orange master patch, the two-button box and white gloves, all stable ✅. The keys are gold Oalgo-faced Keyalgos ✅. |
| **The spoken line is present** | ⚠️ timing OK, words unverified | The audio has speech-like bursts at **0.0–0.6 s** (loud, about −18 dB, which fits "Help!") and **1.4–2.9 s** (a −19 to −26 dB run, which fits "The keys are chasing me!"). After that it's quiet (−30 to −38 dB) to the end. That's the right shape and length for the 6-word line. **Needs one human listen to confirm the words.** |
| **Lip sync** | ✅ likely | The mouth is wide open in a shout at 0–0.9 s and keeps opening and closing through about 1.0–2.6 s. It closes and settles after about 2.6 s, in step with the speech bursts. There's no talking with a closed mouth, and no mouth movement during the silence. |
| **Only ONE voice** | ✅ likely | One continuous voice-like energy pattern with no overlapping second speaker, no chanting and no crowd voices. The swarm screams aren't audible as separate voices; only a low ambience is under the speech. To confirm on the same human listen. |
| **Will the voice swap to "Oalgo clean" work?** | ✅ good candidate | The voice is isolated, with a low and steady background (about −35 dB) and no music, which is the best input for voice_change. **Tip:** normalize the clip's audio first (the mean is −25 dB and the peak −8.9 dB) or swap on the extracted stem, and trim to 0.0–3.0 s before swapping so the room tone after the line isn't revoiced. |
| **Swarm thinning at the end** | ⚠️ moderate | Dense swarm from 0 to about 2.0 s. It **thins from about 2.0 s**, there are **only 1–2 keys at 2.4–2.75 s**, and it's **an empty corridor from about 2.9 s to 4.0 s**. Oalgo's face also relaxes to neutral after about 2.6 s. **Impact on the cut:** the edit uses roughly 1.8–2.5 s, so trim to **0.0–2.6 s** (or 0.0–2.9 s to finish "…chasing me!"). Only the last ~0.3 s of the trimmed part is sparse. **This is acceptable, and no retake is needed.** If the end looks bare, the Editor can freeze-extend the last dense frame for the tail, or cut on "chasing" and let shot 02 carry the swarm. |
| **Resolution** | ⚠️ for the Editor | Veo basic outputs 720×1280. The final has to be 1080×1920 (bible §7), so it needs an upscale. QC will check sharpness at the final gate. |
| Ledger | ✅ | Logged: 16 credits. Pilot total: 2 stills + 16 = 18 of 40. |

**VERDICT: PASS (conditional) → see the transcription update below: PASS (final).** It's usable as is with a trim of 0.0–2.6/2.9 s. The conditions:
1. Someone **listens once** and confirms the words "Help! The keys are chasing me!" and that there's a single voice. Or allow huggingface.co so QC can transcribe it.
2. ~~The clip is logged in LEDGER.md~~ ✅ done.

### Clip 01: transcription verified (2026-12-13, openai-whisper small.en, run locally for free)
`[0.00–2.32] "Help! The keys are chasing me!"`, no_speech 0.08. The words are timed: Help! 0.00–0.34 · The 0.90 · keys 1.06 · are 1.32 · chasing 1.54 · me! 1.90–2.32. Word confidence is 0.95–1.00, except "Help!" at 0.75 (it's shouted). **The exact script line is confirmed ✅.** Only one transcript stream, so a single voice ✅.
**Trim:** the line ends at about 2.3 s (energy tails to about 2.9 s). The Showrunner accepted **0.0–2.9 s**. 0.0–2.6 s would also keep the whole line with fewer sparse frames, so that's the Editor's call.
**Clip 01: PASS (final).** Both conditions are closed.

**Method from now on:** every clip is transcribed with whisper small.en (script: QC scratch `asr2.py`), and the words are compared exactly with the script line.

## Pilot: shot 03, 594a7e0f (wan2_7, 720p, 5 s; user exception per bible §5), 2026-12-13
**Technical:** 718×1282 (an odd size), **30 fps** (the Veo clips are 24 fps), H.264 and AAC, 5.0 s. No burned-in text ✅.
**Transcript (whisper small.en):** `[0.00–1.90] "Quiz, Quiz, Quiz!"` (that's Whisper mishearing "Keys! Keys! Keys!", with the words at 0.00, 0.78 and 1.16–1.90 s), then `[2.42–4.28] "O algo! O algo!"`. That matches the source audio 81dab365 ("KIES KIES KIES, O ALGO O ALGO", per ASSETS).

| Check | Result | Findings |
|---|---|---|
| The chant is present and in sync | ✅ | Three chant hits at about 0.0, 0.8 and 1.2–1.9 s. The keys' screaming mouths are open throughout, so the sync reads well enough for a swarm. The audio **fades in from silence over the first ~0.25 s**, so the first "Keys" is soft (confidence 0.46). |
| No other voices | ✅ | Only the chant audio. No character speech or extra voices. **Note:** the source also carries an **"Oalgo! Oalgo!"** chant at 2.4–4.3 s. It's part of the meme sound, not another character, and it's **outside the trim** below. It's fine either way, since the user approved the chant. |
| Keys on model | ✅ | Gold modern keys with round heads, notched blades and screaming Oalgo faces in every frame. Some motion blur and squash at 2.0–3.0 s, which is normal for a lunge. |
| Watermark band (banner composited) | ✅ per option (a) | The blurred foreground key sits behind the banner from 0 to about 1.25 s and **has left by about 1.5 s** (exiting left, not up-left). The Showrunner accepted that. A second big key crosses the lower-middle at about 2.0–3.25 s, outside the trim. |
| Ledger | ✅ | 7.5 credits logged. **Pilot total: 1 + 1 + 16 + 7.5 = 25.5 of 40** ✅. |

**Recommended trim: 0.15–1.95 s** (about 1.8 s, the bible's average shot length). It covers all three "Keys!", skips the silent fade-in and drops the "Oalgo" chant. The foreground key is behind the banner for the first ~1.1 s of that window, which is accepted.
**Note for the Editor:** conform the frame rate (30 → the project fps) and scale 718×1282 to 1080×1920 (a slight non-uniform stretch, or crop 1 px or pad to 720×1280 first).

**VERDICT: PASS.**

## The pilot so far: shots 01 and 03, both stills and both clips PASS. 25.5 of 40 credits. Next up per the bible: the user's review of the pilot.

## Wan 2.7 (03) vs Veo 3.1 fast (01): QC's frank comparison (2026-12-13)
Method: full-resolution frames at several points in time, side by side and cropped, plus an edge-detail measure (variance of an edge filter at 720×1280).
- **Edge detail over time.** Veo 01: 427 → 386 → 292 (at 0.5, 1.5 and 2.5 s). The drop is mostly real motion blur from the running; texture holds. Wan 03: **1349 → 560 → 427 → 364** (at 0.5, 1.5, 3.5 and 4.5 s). The first ~0.5 s is basically the crisp still, then **detail decays steadily**.
- **What the eye sees.** In the first ~1.5 s, Wan looks as good as the still, with crisp gold, readable faces and clean corridor lines. After about 2 s, the key faces go soft and blotchy, the proportions drift from Oalgo's face, the mouths smear, and lunges squash and warp. Veo keeps Oalgo's face, the suit patch and the lighting **stable for the whole 4 s**, and its motion has real weight (the running gait, cloth, parallax). Wan's motion is floatier.
- **Format.** Wan outputs 30 fps at 718×1282, against Veo's 24 fps at 720×1280. That's fixable in the edit, but it's one more conform step.

**Verdict:** Wan is fine for **non-character or abstract shots trimmed to the first ~1.5–2 s**, where we only use the part that's still close to the still: the Keys swarm (03, 22, 28), the hull exterior (17), the ship near Jupiter (13) and maybe the silent kid wides (05). **QC wouldn't use Wan for close-ups or reactions of the main cast** (Oalgo, Piegengoo, Bex, Kid Oalgo close-up 07). Likeness is what the post sells, and Wan's face drift after about 1.5 s would look cheaper next to the Veo shots. If credits are tight, **A/B one character reaction shot first** (about 7.5 credits) before committing. Savings if Wan is limited to those 6 shots: about 6 × (16 − 7.5) ≈ 51 credits.

---

## Pilot v3: shot 03, d5ba14d9 (veo3_1, 4 s, start_image 6d8b98c1, no words), 2026-12-13
**Technical:** 720×1280, 24 fps, 4.0 s. No burned-in text ✅.
| Check | Result | Findings |
|---|---|---|
| **No speech** | ✅ | Whisper small.en returns **no segments at all**. The audio is low room tone (−35 to −24 dB) with one loud non-speech burst (whoosh or scream, up to about −14 dB) at about 1.5–2.3 s, outside the trim. The Editor lays in the meme chant; mute the Veo track under it or duck it low. |
| **Keys on model** | ✅ in the trim | 0–1.3 s: the ornate brass bows with screaming Oalgo faces match 6d8b98c1 exactly, with only a gentle drift. From about 1.5 s the center key swings at the lens, and at 2.0–3.0 s one key turns side-on and shows a **bow with no face** (its back) while smearing. That's all outside the trim. |
| **Watermark band** | ✅ | 0–1.3 s: only the blurred foreground shaft is behind the banner, as in the approved still, and every face is above the band. |
| **Trim** | ✅ | The Video Creator's **0.0–1.3 s** is right. 1.3 s is a bit under the bible's average of about 1.8 s, but this is a fast hook beat and the chant carries it. Don't go past about 1.4 s, where the center key starts its swing. |

**VERDICT: PASS** (trim 0.0–1.3 s).

## Shot 03 rework clip: 1c072b87 (veo3_1, 4 s, start_image 15558a86), 2026-12-13. Replaces d5ba14d9.
**Technical:** 720×1280, 24 fps, 4.0 s. No text ✅.
| Check | Result | Findings |
|---|---|---|
| **No speech** | ✅ | Whisper finds no real speech. The only output is four zero-length junk tokens at 4.00 s ("bit of a quick", confidence 0.04–0.73), which is a typical Whisper hallucination on the end of the noise. The audio is whooshes and rattle. |
| **Faces at trim length** | ⚠️ acceptable | 0.00–0.33 s: the hero key's screaming Oalgo face is **sharp and clearly readable**, coming straight at the lens. About **0.4–0.55 s: it hits the lens as a huge blurred scream**, which is a strong jump moment. From about 0.6 s the stream becomes many **small** keys; some faces are still readable at 0.8–1.4 s (screaming bows, left and center), but they're small. So the Video Creator is right that the *big* face is only in the first ~0.5 s. In a ~1.5 s hook that's enough: face, lens hit, then the swarm, the same grammar the meme uses. |
| **Speed and chase** | ✅ | The camera is locked off and the keys stream nonstop with no hover or pause. That matches the user's rework. |
| **Look: "flat white"** | ⚠️ for the Editor | The corridor is lit mostly white and the red is limited to the beacons, so it's less red than the still. **Fix in the edit, not a retake:** a red alarm strobe and pulse plus a slight vignette and contrast over the shot, the same treatment as the chase shots 01 and 25 for continuity. |
| **Watermark band** | ✅ | The lens-hit face crosses the band for about 2 frames (about 0.08 s, fully blurred). That's a fly-by, not a held face, so it's acceptable. Everything else in the band is floor or small keys. |

**Recommended trim: 0.0–1.5 s** (the sharp face, the lens hit, then about 1 s of swarm under the chant). **VERDICT: PASS**, with the Editor's red grade.
**User approval (2026-12-13):** the user approved clip 1c072b87. QC's verdict and trim stand: **in 0.00 s, out 1.50 s** (1.70 s at most). From frame 0 it's fast, with no static hold or whip, and no text or logos. The set is the white padded corridor with red beacons, and only the Keys fly, which is correct under the normal-gravity rule.

---

## Shot 01 final pilot clip: 845e9b67 (veo3_1, 4 s, start_image 5338b6f4), 2026-12-13. Replaces c92532ae; c3e7f13e is gone.
**Technical:** 720×1280, 24 fps, 4.0 s. No text or logos ✅.
**Whisper:**
- small.en, full clip: `[0.00–2.00] "The keys are chasing me!"`.
- small.en on the 0–1 s head: `"Help the key."` ("Help" at 0.00–0.34, confidence 0.17).
- base.en, full clip: `[0.00–1.94] "help the keys are chasing me."` ("help" 0.00–0.32 at 0.31 · the 0.32 · keys 0.76 · are 0.96 · chasing 1.22 · me 1.52–1.94, the last four at 0.95–1.00).
- Audio levels: a loud burst at 0.00–0.32 s ("Help!"), a dip, then speech at about 1.1–2.6 s, then quiet.

| Check | Result | Findings |
|---|---|---|
| **The line starts ≤ 0.5 s** | ✅ | "Help!" starts at **0.00 s**. |
| **Word accuracy** | ✅ (soft note) | All 6 words are present in script order. "keys are chasing me" is very clear (0.95–1.00). **"Help!" is a short shouted bark**, so whisper's confidence on it is low (0.17–0.31) and small.en drops it on the full pass, but both models catch it. Readability is backed by the on-screen hook text and the one-word captions ("HELP!"). Recheck it after the voice swap. |
| **Speech window for cuts.py** | — | **Speech 0.00–2.60 s** (the words end at about 1.94–2.0 s by whisper, with energy tailing to about 2.6 s). |
| **Oalgo matches 4963a161** | ✅ | The egg dome, inflated cheeks, pouting lip and tan skin in every frame, with no drift. Patch: the orange master design, no rings, no NASA ✅. Blue ring, two-button box, gloves ✅. |
| **Normal gravity** | ✅ | He runs on the deck, with his boots landing stride after stride. Only the keys fly. |
| **Set** | ✅ | The white padded corridor with red beacons, matching the still and shot 03. |
| **Watermark band** | ✅ | Only his knees and boots pass behind the banner. His face stays at about 10–35% of the height. |
| Keys | ✅ | Brass keys swirl all around him the whole time, so the swarm never thins out (that was the problem in the old c92532ae). |

**Recommended trim: IN 0.00 s, OUT 2.70 s.** That's the full line plus a breath. Cut at 2.0 s instead if the Editor wants a snappier pace; it ends right on "me!".
**VERDICT: PASS.**

---

# FULL EP01 CLIPS, batch 1 (22 Veo clips, all 720×1280, 24 fps, 4 s), 2026-12-13
Method: frames at 3 fps with the band drawn, mouth crops where lip sync was in doubt, whisper small.en word timestamps (base.en as a second opinion on doubtful lines), and audio levels over time.

| Shot | Job ID | Heard (whisper) | Line start | Result | Trim IN–OUT (s) | Notes |
|---|---|---|---|---|---|---|
| 02 | 8738a8db | "Ka! Who opened the door?" (Cuh) | 0.00 | ✅ | 0.00–1.70 | Piegengoo running at the camera, on model. |
| 05 | 82d00ffb | (silent; junk tokens) | — | ✅ | 0.00–2.00 | Kid at the telescope ✅. **Mute the clip audio:** there's an unexplained sound burst at about 2.0–2.5 s. The adult voice-over goes on top. |
| 06 | 520cda83 | "Jupiter? You can't even ride a bike!" ✅ exact | 0.00 | ✅ | 0.00–2.90 | The kids laugh and point. Composition shifts after about 3.3 s, so stay before that. |
| 07 | 4e11a2c4 | (silent) ✅ | — | ✅ | 0.00–2.20 | Kid wipes a tear and looks up. Voice-over on top. |
| 08 | c39b7ae0 | "We're going for launch, Captain, bro." (go) | **1.34** | ✅ (late start) | 1.20–3.00 | Oalgo and Bex walking on the gantry, on model. The line is late, so the trim starts it. |
| 09 | ed7a895e | "Hahahaha! Told ya all I'd make it!" | 1.54 (laugh first) | ✅ | 1.30–3.80 | Oalgo laughing at liftoff ✅. A single voice (his laugh plus the line). |
| 10 | 66849c59 | "Cuh smile! I'm filming this on Cantina." ✅ | 0.00 | ✅ | 0.00–3.50 | **AD (a):** the app screen stays steady and readable throughout, and Piegengoo's lips sync. |
| 12 | f4a635e6 | "Jupiter here we come. History bro!" ✅ exact | 0.00 | ✅ | 0.00–3.20 | Bex lounging. |
| 13 | b8bc82c3 | "That's Jupiter, that's really Jupiter." | 0.00 | ✅ (soft) | 0.00–2.90 | The ship at Jupiter, a voice-over. *Soft:* the "Cuh" is missing or unheard, so add it in the voice swap if possible. |
| 15 | b0e94146 | "Cool, I'm proud of you, Far." (Cuh… fr) | 0.00 | ✅ | 0.00–1.90 | Hand on the shoulder at the window ✅. |
| 16 | 71fac035 | "Nobody unlocks this door, bro." ✅ exact | **1.68** | ✅ (late start) | 1.50–3.60 | Bex at the red panel. |
| 18 | ecb6d3a4 | "Open it in Earth's mind, bro?" (and Earth's mine) | 0.00 | ✅ | 0.00–2.90 | The Earth hologram and the key are visible. |
| 19 | 2c50e043 | "A deal, bro. A debt." | 0.60 | ✅ (trim) | 0.50–1.60 | "Deal bro" is at about 0.6–1.1 s. A **stray second mumble at about 2.6–3.1 s ("a debt")** sits outside the trim. |
| 20 | 21caa4bf | "Come back what you doing?" (Cuh Bex) | 0.00 | ✅ (trim) | 0.00–2.50 | **The phone vanishes at about 3.4 s**, so don't go past 2.5. |
| 21 | 5b212261 | "Nothing personal, bro." ✅ exact | **1.16** | ✅ (late start) | 1.00–2.70 | Bex pulling the lever. |
| 23 | 13c02567 | "Bex, what did you do?!" ✅ exact | 0.94 | ✅ | 0.80–3.50 | Oalgo jolts in the bunk with keys flying, on model. |
| **24** | 60e3be51 | small.en: "Enjoy, Slingzilly shooting, Jupiter bro!" · base.en: "Enjoying the silly suits and be better bro." | ~0.9–1.3 | ⚠️ **AUDIO FAIL / visual PASS** | 0.80–3.70 | The picture is good: Bex waves from the pod as it blasts away. But **the line is garbled** under a constant thruster roar (−24 dB the whole time), and neither model gets "Enjoy Jupiter bro". **Fix without a retake:** Bex's face is tiny in the porthole, so lip sync isn't visible. The **Voice stage makes a clean "Enjoy Jupiter bro."** in Bex's voice and the **Editor replaces the clip dialogue**, keeping the thruster SFX lower. |
| 25 | ce6a6f08 | "Bijengo run!" (Piegengoo RUN!) | 0.00 | ✅ | 0.00–1.60 | The loop: Oalgo running, like 01. Single voice ✅. |
| 27a | 85e4396b | "If anyone finds this black box..." ✅ exact | 0.00 | ✅ | 0.00–2.30 | Oalgo at the recorder, on model. |
| 27b | f0923073 | "It was Bex." ✅ exact | 0.00 | ✅ | 0.00–1.40 | Mouth crops: his lips open and move at about 0.25–0.75 s, in sync with the line ✅. After about 1.0 s his hand goes to his chin ("pensive"), so **cut by 1.4 s** and it reads as a grim whisper into the recorder. |
| **28** | 225e1e8d | (one junk "You" at 1.96) | — | ✅ (**short trim**) | **0.00–1.25** | 0–1.25 s: brass keys screaming silently, on model ✅. **At about 1.33 s the image glitches into static, and from about 1.67 s it morphs into an off-model giant egg-head**, while loud audio (possible voices) starts at about 1.2 s. Cut at 1.25 s and go straight into the Editor's static and "RECORDING ENDS". The Video Creator's ≤2.0 s is too long, since the glitch and egg-head are visible by 1.33–1.67 s. Mute the clip audio; the chant goes on top. |
| **29** | 9e8441b3 | "Part two, download Cantina." ✅ | 0.00 | ✅ (trim) | 0.00–3.20 | **The ending ad:** Oalgo with the "Made with cantina" banner in both hands, Jupiter behind, a push-in, and the banner readable and above the band ✅. **At about 3.3 s he drops the banner and a NASA logo appears on his chest. Never go past 3.2 s.** |

**Batch: 21 PASS (with trims), 1 audio-fix (24).** None need a video retake.
Shots with **late starts (08, 16, 21; 09 laughs first)** are fine because the trims start the line. The Writer's "≤0.5 s" cue was missed on these, but trimming costs nothing.
**Ledger:** the EP01 clips are logged under the "ep01" stage (Video Creator, 432 so far) ✅.
Still to come: clips 11, 14, 17, 22 and 26.

## Last 5 clips, 2026-12-13
| Shot | Job ID | Heard (whisper) | Result | Trim IN–OUT | Notes |
|---|---|---|---|---|---|
| 11 | 4714920f | "Download Cantina." ✅ (the §4b-B line) | ✅ | 0.00–2.00 | AD (b): the app screen is readable and steady. **The phone vanishes at about 3.3 s**, so stay before it. |
| 14 | c97c4725 | "Mama, your telescope kid made it." ✅ exact, 0.00–3.42 | ✅ | 0.00–3.40 | A crying face, with subtle tears that read as emotional ✅. He hugs the cardboard helmet. **The helmet starts slipping at about 3.3 s.** If it shows, cut at 3.30, which clips only the tail of "it". |
| 17 | 313b98db | (silent) ✅ | ✅ | 0.00–2.00 | The hull covered in clinging keys, Jupiter's glow and a slow move. The band is empty. |
| 22 | 86f96d48 | (silent) ✅ | ✅ (**short trim**) | 0.00–1.80 | The door opens and the keys burst in ✅. **From about 2.0 s the keys drop to the floor and lie still** (it reads as dead keys), so cut by 1.8. Mute the clip; the chant goes on top. |
| 26 | 7c951112 | "Go keep the black box recording!" (Cuh…) 0.00–1.78 | ✅ | 0.00–2.00 | Piegengoo runs past the recorder (visible in the first ~0.7 s), on model, with the orange patch ✅. |

## EP01 CLIP SET: COMPLETE
All 29 generated clips (01–29 including 27a and 27b, without 04) are gated: **28 PASS with trims, plus 24 PASS on picture with its dialogue to be replaced.** No video retakes are needed.

## Shot 24 retake: 2afcb2b0 (veo3_1, same still 52345d9b), 2026-12-13. Replaces 60e3be51 for audio.
**Whisper:** small.en `[0.00–1.40] "Enjoy Jupiter, bro."` (Enjoy 0.95 · Jupiter 0.87 · bro 0.97), and base.en gives the same at 0.00–1.34. **Exact line, clear, starting at 0.00 ✅.** The audio peaks during the line (about −16 to −21 dB) and then fades, with no thruster roar over it.
**Picture:** Bex waves from the porthole as the pod pulls away and shrinks toward Jupiter, on model ✅. Only the thruster plume crosses the band, and no face does ✅.
**VERDICT: PASS. Trim 0.00–2.00** (the full line plus the pod receding). Drop the dialogue replacement and the caption fallback.
