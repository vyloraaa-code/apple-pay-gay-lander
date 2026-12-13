# QC: EP01 "The 2011 Jupiter Incident, Part 1", SCRIPT gate
Checked on 2026-12-13: `scripts/ep01.md` at commit d9430af. It was checked against `BIBLE.md` (Houston removed at 223471a; cast per 1d972fa; §4b ad spec), the user's decisions as the Script Writer reported them, the brand files and `LEDGER.md`.
Earlier EP01 versions ("The Snack Incident" and "The King of the Keys") and their QC reports are in git history (590c9fb, c651f01).

## The user's decisions QC applied (reported by the Script Writer; the Showrunner should confirm them in writing)
- **The copy risk against the competitor's Part 1 is accepted:** keep Bex, the backstory and the door betrayal (see `qc/ep01-v3-outline-early.md`).
- The Keys **speak** the "Keys! Keys! Keys!" chant in shots 03 and 22.
- No Houston. A crew of 3. No commas or ellipses in voice lines.

QC treats these as waivers. It does **not** re-fail the items they cover, but the originality risk stays on record.

## Results
| # | Item | Result | Note |
|---|---|---|---|
| 1 | Oalgo is the main character | ✅ (soft note) | It's his life story, from a kid's dream to captain to his last words. Adult Oalgo has 7 lines, Kid Oalgo 2, Piegengoo 8 and Bex 6. Oalgo is clearly the lead, but see item 2. |
| 2 | **Oalgo uses his Cantina voice** | ⚠️ needs a decision | **Kid Oalgo (05, 07) speaks in Veo's generic boy voice.** Under rule 1, Oalgo must use his official Cantina voice. A reviewer could read the kid as Oalgo speaking in another voice. See fix 1. |
| 3 | Oalgo + the Keys + Jupiter | ✅ | All three are central, and it's built on the meme's real black-box and traitor lore. |
| 4 | Mid-video ad | ✅ | Shots 10–11 are at 10/29 = 34% (about 33% by time, with the 2 s title card). They follow §4b-B: the phone right at the lens, `cantina-app-screen.png` attached, the exact lines and small motion. |
| 5 | Ending ad | ✅ | Shot 29 follows §4b-C: the cockpit with Jupiter, the banner PNG attached and held in both hands, a push-in, and "Part 2? Download Cantina!". |
| 6 | English, nothing banned | ✅ | The bullying in 06 is shown as wrong, and the kid answers it with resolve. That's OK under rule 9. No real people or brands, and nothing self-directed in any line. The chant is a user decision. |
| 7 | Originality | ⚠️ waived by the user | The 7 shared beats with the competitor's Part 1 remain (see the early read). QC recommends no further spending on this episode until the Showrunner records the user's acceptance in the bible. |
| 8 | `#madewithcantina` first, caption, Cantina pinned comment | ✅ | |
| 9 | Catchphrases | ❌ 1 line | Bex: 08, 12, 16, 19 and 24 end with "bro" ✅, but **shot 21 ends "They made me an offer."** Piegengoo uses "Cuh" in 6 of his 7 dialogue lines. Shot 11 "Download Cantina!" is the §4b-B line, so that's OK. |
| 10 | Hook | ✅ | The meme line, the swarm, then "who opened the door?!" Shot 04's black-box title card is a strong second hook. |
| 11 | Structure and payoffs | ✅ | The cardboard helmet is planted (05–07) and pays off (14). Bex's own rule (16) sets up his betrayal (21). The black box is set up (26) and pays off (27–28). The loop is 25 → 01. |
| 12 | Voice constraint | ✅ | Oalgo's shots (01, 09, 14, 23, 25, 27, 29) have no other voices. The chant is only in 03 and 22. |
| 13 | Format | ✅ | 28 generated shots plus 1 title card from the edit. There's a still and a Veo prompt for every generated shot, all 28 Veo prompts end with "no subtitles, no text, no music", and all lines fit 4 s. |
| 14 | Cast descriptors | ✅ | Piegengoo is per §3 and b912c5d5, the Keys are gold Keyalgo keys, and Bex has his sheet and reference attached. No pink, brass or Houston text left. |
| 15 | Watermark band | ✅ | 68–82% height, about 40% width, in the notes and the shared look. |
| 16 | Budget | ✅ | 28 + 448 + 1.5 (the Kid Oalgo reference) ≈ 478, plus ~100 retakes and ~20 voice ≈ 598 ≤ 650. |

## VERDICT: PASS, with conditions (stills may start once 1 and 3 are settled; 2 is a one-word text fix)
1. **Kid Oalgo's voice (decide before the clips for 05 and 07).** Either:
   - **(a)** run voice_change on 05 and 07 with Oalgo's Cantina voice sample, so every Oalgo line is the official voice, **or**
   - **(b)** QC's preference: make 05 and 07 **adult Oalgo voice-overs** in his Cantina voice, generated silent in Veo with the line added in the edit. For example, 05 V.O. "I was nine. I picked a planet." and 07 V.O. "They laughed. I kept looking up." This also fits the black-box framing.
   - Keeping a generic kid voice risks rule 1.
2. **Shot 21:** Bex: "Nothing personal bro. They made me an offer bro." Or shorter: "They made me an offer bro."
3. **The Showrunner records the user's originality waiver** in the bible or in the script's "User decisions" (it currently lists "Keep Bex" but not "copy risk accepted"). Then the decision is on record if the campaign questions the post.
4. *(Image Generator)* Before stills 05 and 07, make the Kid Oalgo reference (approved, about 1.5 credits). Before any Piegengoo stills, the Piegengoo head retake from `qc/char-sheets.md` is still open.

## Condition status (updated 2026-12-13)
- 1. Kid Oalgo's voice: option (b) is applied (cc3cb41) ✅. Shots 05 and 07 are adult-Oalgo voice-overs, and the Veo prompts say there's no dialogue. **Note for the Voice and Editor stages:** these two voice-over lines aren't in any clip, so they must be produced separately in Oalgo's Cantina voice and laid over 05 and 07 in the edit.
- 2. Shot 21 "…offer bro." ✅
- 3. The waiver is recorded in bible §3, in Bex's row ✅

**All conditions are closed. EP01 SCRIPT: PASS (final).** Stills may start once the Kid Oalgo reference and the Piegengoo head retake have passed QC.

## Re-check of 5017e0c (Keys voiceless; shots 18 and 28 changed), 2026-12-13
| Shot | Result | Note |
|---|---|---|
| 18 | ✅ | The key is silent, with an Earth hologram as the offer, and Bex says it aloud: "Let you in and Earth is mine bro?" It ends with "bro" ✅. The offer now reads visually and in words, and 19 "Deal bro." follows cleanly. Bex is the only voice in the clip ✅. |
| 28 | ✅ | A silent lunging scream, then the edit cuts hard to static with "RECORDING ENDS". The cliffhanger still lands. |
| 03, 17, 22 | ✅ | No generated voices. The chant is SFX added in the edit. |

**Two conditions on the chant SFX and the bible (they don't block stills):**
1. **The "keys chant meme" SFX must be our own audio.** Generate it (`generate_audio` or a voice-cloned chant), or record it. **Don't rip it from an existing meme video or someone else's post**: that's copyrighted or stolen audio (rule 9 and the stolen-content ban). The Editor should log where it came from in `edit/AUDIO-PLAN.md`.
2. **Bible §3** still says the Keys "whisper 'turn me…'" and are "cloned from the @keyalgo Cantina voice". The Showrunner should update it to match the episode decision (no Keys voice in EP01, the chant as SFX), or mark it as per-episode, so later stages don't add whispers back.

EP01 SCRIPT stays **PASS**.

## Waiver recorded (2026-12-13): the meme chant audio
**User decision (bible §3):** the Keys use the original meme chant audio (media 81dab365). The copyright risk was explained and accepted. This supersedes QC's earlier condition that the chant SFX had to be our own audio. QC won't fail clips or the final cut for it, but it stays noted as an accepted risk in the final pre-post report.

## Re-check: pacing pass 02269a2 (30 shots), 2026-12-13
| Check | Result | Note |
|---|---|---|
| Line length | ✅ | Every line is ≤ 6 words, except 06 (7, an off-screen kid) and 10 (7, the exact bible §4b-B line). |
| Fast line start | ✅ | The cue "Right away, within the first half second, the line starts" is in 23 Veo prompts, covering every dialogue shot. Non-dialogue shots don't need it. |
| Changed lines 06, 08, 14, 16, 18, 20, 21 | ✅ | The meaning holds. 06's new bully line "You can't even ride a bike!" is mild teasing, not abuse ✅. Bex: 08, 12, 16, 18, 19, 21 and 24 all end with "bro" ✅. Piegengoo's "Cuh" ✅. 21 lost "They made me an offer", but 18–19 (the Earth deal) still carry the motive ✅. |
| 27a/27b split | ✅ | "If anyone finds this black box" / "It was Bex." The reveal gets its own beat, which is stronger. Both are Oalgo-only voice ✅. 27b is an extreme close-up, so no patch is needed ✅. |
| Ads | ✅ | 10–11 are at 10/30 = 33%. Ending ad 29 unchanged ✅. |
| Format | ✅ | 30 shots: 04 is made in the edit and the other 29 have a still and a Veo prompt each. All 29 Veo prompts end with "no subtitles, no text, no music" ✅. |
| Budget | ✅ | Estimate: 29 stills × 1.25 (gpt_image_2) ≈ 36, clips ≈ 23 Veo × 16 + 6 Wan × 7.5 ≈ 413, so about 449. With ~100 retakes and ~20 voice that's about 569, which is ≤ 650 ✅. |

**EP01 SCRIPT stays PASS.**

## Re-check of shot 03 rewrite b10cb8f (2026-12-13)
✅ **PASS.**
- The keys streak at the lens from frame 1, with a locked-off camera and no pause or hover. That matches the user's direction and fixes the drift and swing seen in pilot clip d5ba14d9.
- No voices. The chant is SFX in the edit ✅.
- Still prompt: "all key faces in the top 60% of the frame" keeps the watermark band clear ✅.
- The Veo prompt ends with "no subtitles, no text, no music" ✅.

*Soft note (no change required):* heavy motion blur on the **start still** can make Veo smear the whole clip, and the screaming Oalgo faces are what sells the Keys. Consider adding to the still: "the nearest 2–3 keys sharp enough that their screaming faces read clearly; blur on the rest".
