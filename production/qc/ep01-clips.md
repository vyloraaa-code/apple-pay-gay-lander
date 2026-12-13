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
| Ledger | ⏳ | Not yet in LEDGER.md when QC checked. The Video Creator must log it (16 credits). |

**VERDICT: PASS (conditional).** It's usable as is with a trim of 0.0–2.6/2.9 s. The conditions:
1. Someone **listens once** and confirms the words "Help! The keys are chasing me!" and that there's a single voice. Or allow huggingface.co so QC can transcribe it.
2. The clip is **logged in LEDGER.md**.
