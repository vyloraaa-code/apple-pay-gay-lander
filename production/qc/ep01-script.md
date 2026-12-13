# QC: EP01 "The Snack Incident", SCRIPT gate
Checked on 2026-12-13: `scripts/ep01.md` at commit b926e2e, against `BIBLE.md` (including the new §4b Cantina ad spec), the competitor breakdown, `research/meme-research.md` and `LEDGER.md`.
If the Script Writer pushes a revision, QC re-checks only the items marked ❌ below, plus anything the revision touches.

## Results
| # | Item | Result | Note / exact fix |
|---|---|---|---|
| 1 | Oalgo is the main character | ✅ | He has 14 of 28 lines and is in the hook, the emotional beat and the ending. |
| 2 | Oalgo + the Keys + Jupiter in the plot | ✅ | The Keys drive the plot, and Jupiter One and Jupiter are on screen (05, 13, 14). |
| 3 | Mid-video ad within 50% | ✅ timing / ❌ spec | Shot 09 is at 9/28 = 32%, which is fine. But it doesn't follow **§4b-B** (see fix A). |
| 4 | Ending ad | ❌ | Shot 28 doesn't follow **§4b-C** (see fix B). |
| 5 | English only, nothing banned | ✅ | No sexual content, illegal acts, real people or brands. The chip bag is unbranded. The self-harm angle is avoided (no "keys keys keys" chant, and `#keyskeyskeys` is dropped). "Turn me…" (shot 03) is the bible's own Keys whisper, used in the lock sense. That's OK. |
| 6 | Original, not copied from @piegengooclips | ❌ | Several echoes of the reference video stack up (see fix C). |
| 7 | `#madewithcantina` is the first hashtag | ✅ | |
| 8 | Fixed cast only | ⚠️ needs the Showrunner's OK | **Lil Key** (shots 19, 21, 27, 28) is a new, cute variant of the Keys. QC is fine with the idea, but it's a new character, so it needs the Showrunner's sign-off and its own reference image (see fix E). |
| 9 | Catchphrases | ❌ (1 line) | Piegengoo's "cuh" ✅ in all 5 of his lines. The Keys' "turn me" ✅. Houston is radio only ✅. **Dill, shot 11, doesn't end with "bro"** (see fix D). |
| 10 | Hook: shot 1 is the chaos and readable in under 2 s | ✅ | Strong. The on-screen hook "HELP! THEY'RE STILL HUNGRY!" is clear, and shot 04 "this is kinda my fault" earns the flashback. |
| 11 | Structure follows bible §4 | ✅ | Hook 01–04, title 05, setup 06–12, ad 09, emotional 13–14, rule tease 15–23, twist 24–26, loop 27, ending 28. |
| 12 | Villain has a clear, set-up motive | ❌ (soft) | Why does Dill want Houston to blame Oalgo? It's never said (see fix F). |
| 13 | Ending loops back to the opening, with a "Part 2?" question | ✅ | Shot 27 mirrors 01, and the Lil Key twist is a good Part 2 hook. |
| 14 | Continuity inside the story | ❌ (soft) | Zero gravity versus normal gravity (see fix G). |
| 15 | 25–35 shots, one line each, ≤ ~10 words, 4 s | ✅ | 28 shots, all 4 s. All lines fit. |
| 16 | Still and Veo prompts for every shot | ✅ | 28 of each. Every Veo prompt ends with "no subtitles, no text, no music". |
| 17 | Watermark-safe framing | ❌ | The script keeps the **bottom 12%** clear. Bible §4b-A puts the banner at **about 75% of the frame height and about 40% wide** (see fix H). |
| 18 | Cost estimate | ✅ | 28 × 16 + 28 + ~100 retakes + ~20 voice ≈ 596 ≤ 650. After fixes A and E: about +18, so ≈ 614 ≤ 650. |
| 19 | Caption and pinned comment | ✅ caption / ⚠️ comment | The caption is fine. Rule 8 wants **Cantina-related** comments at 100K+. The suggested pinned comment doesn't mention Cantina (see fix I). |
| 20 | Ledger (research) | ✅ | Script Writer research: 3 analyses (1 failed and wasn't charged), 0.19 credits. That's within the limit of 3 per round. |

## VERDICT: FAIL
The story, hook and structure are strong. It fails on the two ad specs (bible §4b), the competitor echoes and the watermark zone. All of these are text fixes with no credits needed.

## Fixes (in priority order)
**A. Mid-video ad (shot 09) → follow §4b-B exactly.** [HARD]
- Make it **2 shots, about 3 s together** (09a and 09b). The total becomes 29 shots, and the ad still lands at about 31–34%.
- **Framing:** Piegengoo raises his phone right up to the camera with the screen facing the viewer. The phone fills the right ~45% of the frame. His feathered cheek, eye and pink lips peek in from the left. His white gloved hand grips the phone. Drop the over-the-shoulder shot.
- **Lines:** 09a, PIEGENGOO: "Cuh, smile! I'm filming this on Cantina." 09b, PIEGENGOO: "Download Cantina!"
- **Screen:** don't use a "blank-ish" screen. The still prompt must attach `brand/cantina-app-screen.png` and say "the phone screen shows exactly the attached app screenshot". The Veo prompt asks for only small motion. The Editor adds the 3-2-1 blue countdown timer top-left.
- **Story fit:** Piegengoo filming Oalgo's empty-drawer meltdown works naturally. Rewrite shot 10 to follow from it, for example OALGO: "Stop filming my pain, man…" The "I can't eat a video" joke can stay only if it still fits.

**B. Ending ad (shot 28) → follow §4b-C.** [HARD]
- **Location:** the cockpit, with Jupiter through the window behind him, not the red corridor. Oalgo stands full-length.
- **The sign:** he holds the official **"Made with cantina" banner** at chest level with **both** gloved hands, like a protest sign. Attach `brand/made-with-cantina-banner.png` to the still. Don't use a hand-lettered white sign with "MADE WITH CANTINA" in generated text.
- **Camera:** a slow push-in from a full shot to a medium shot.
- **Line:** "Part 2? Download Cantina!" Use exactly this. Drop "…and bring snacks", or move it to shot 27 if it fits.
- Lil Key on his shoulder is fine if the Showrunner approves Lil Key.
- **Editor note:** "PART 2?" flies in at the top.

**C. Remove the echoes of the competitor video.** [HARD: rule against stolen content]
The reference video has Houston saying "Never open Hatch 9", a "Who opened hatch nine?" line, a floating tear at the Jupiter window and an "At 3 AM?" beat. EP01 repeats all four: "never open crate nine" (16), "Crate nine" (12), a floating tear at the Jupiter window (13) and a "3:07 AM" title card (15). One of these alone could pass. Together they read as copied.
- Rename the crate (for example "CRATE B-7" or "CARGO 42") everywhere: shots 12, 16, the still prompt, the caption and the premise.
- Rewrite Houston in shot 16 so it's no longer the "never open ___ nine" pattern. For example, HOUSTON: "Jupiter One… whatever you do, don't feed the cargo." This also ties into the DO NOT FEED stencil.
- **Shot 13:** replace the floating tear with a different emotional image. For example, Oalgo's reflection in the window over Jupiter, a tear rolling down his cheek, holding an empty chip-bag wrapper.
- **Title card:** change "3:07 AM" to something else, like "MIDNIGHT SNACK" or "11:58 PM".

**D. Shot 11: Dill's line must end with "bro".** [SOFT]
For example: DILL: "Big crate of real chips in cargo, bro."

**E. Lil Key consistency.** [HARD if approved]
- Get the Showrunner's OK for the new variant.
- The Image Generator makes **one Lil Key reference image** (`seedream_5_5`, 1–1.5 credits), records its ID in ASSETS.md, and attaches it to shots 19, 21, 27 and 28.
- Without its own reference image, the cute face will drift between the 4 shots.

**F. Give Dill a clear motive.** [SOFT]
Shot 05 sets up "rations critical", and in 24 Dill is eating the chips himself. Pay that off: shot 24, DILL: "Missing rations? Houston blames him now, bro." This makes it clear Dill ate the rations and needs a scapegoat. It's original and not the competitor's "jealous over the captain's seat" motive.

**G. Pick one gravity rule.** [SOFT]
The galley has zero gravity: the crumb floats (06), Piegengoo floats (07) and the tear floats (13). Everywhere else, characters run, tiptoe and stand. Use artificial gravity everywhere:
- 06: the crumb **falls** out of the drawer.
- 07: Piegengoo **leans** on the counter with his arms crossed.
- 13: handled by fix C.

**H. Watermark-safe zone.** [HARD for stills]
In the notes and the shared still look, replace "bottom 12% clear" with: "keep faces, the phone screen and key action out of a centered band about **68–82% of the frame height and about 40% of the frame width**, where the Cantina banner sits. Captions sit in the middle of the frame, above it." Shot 28's sign placement should also avoid that band.

**I. Pinned comment.** [SOFT]
Make it Cantina-related, for example: "Made this whole episode with Cantina 🔑 who do you trust: Dill or Piegengoo?" It's ready for rule 8.

## Blocker to flag
`brand/` is still empty: it has no `made-with-cantina-banner.png` and no `cantina-app-screen.png`. Fixes A and B need them before the shot 09 and 28 stills are made. The user has to supply these files.
