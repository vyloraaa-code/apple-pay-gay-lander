# QC: EP01 SHOT STILLS gate
QC downloads each still and checks it **with the real banner composited**: `brand/made-with-cantina-banner.png` at 40% width, centered at 75% height, with the 68–82% band drawn. It checks against the sheets (Oalgo 4963a161, Keys 70a1ba6b, Piegengoo 67b414c0, Bex a3f85761, Kid Oalgo 6a2e0439), the script prompts and the ledger.

## Pilot, 2026-12-13
Pilot ledger: 2 stills × 1 credit = 2, both logged ✅. The pilot cap is 40 for the stills and clips together.

| Shot | Job ID | Result | Findings |
|---|---|---|---|
| **01** | 54bdb754 | ✅ **PASS** | **Oalgo** matches sheet 4963a161: an egg-shaped bald dome, puffy cheeks, the heavy pouting lip and tan skin. Mid-scream, he reads at once. **Suit:** blue neck ring ✅, flag on his left arm ✅, the master patch (an orange disc with a rocket, no rings) ✅, the grey box with red and white buttons ✅, gloved hands ✅. **Keys:** gold Keyalgo keys screaming with Oalgo's face, pouring in behind ✅. A red-alarm corridor with low wide-angle framing, exactly per the prompt. **Watermark:** only his knee and boot sit behind the banner, and his face and the keys are clear ✅. The 9:16 framing is fine (752×1344). *Minor:* the patch lettering reads "JUPITER ONE" only loosely, which is invisible at phone size. No action needed. |
| **03** | 30ec83cd | ⚠️ **CONDITIONAL PASS** | **Keys** match 70a1ba6b: gold modern keys with round heads, notched blades, screaming Oalgo faces ✅. The red corridor and the lunge composition are good. **Watermark band:** the motion-blurred foreground key on the left (eyes at about 55–65% height, mouth at about 68–90%) has the **right part of its screaming mouth behind the banner**, and the blade tip of the center key touches the top edge of the band. That bends our band rule (no key action in the band). The rule isn't a campaign rule; it protects readability. Because the foreground key is blurred, its eyes are clear and the clip will move it anyway, QC accepts it **if the Showrunner agrees**. **Cheaper alternative for the clip:** in the Wan prompt, have the foreground key lunge **up and left** out of frame, so it leaves the banner area. **If the Showrunner wants it clean:** use the one allowed retake (1 credit), adding "the nearest blurred key in the upper-left third of the frame, nothing in the lower-middle". |

**VERDICT: shot 01 PASS · shot 03 PASS on condition** (the Showrunner accepts the band overlap, or uses the one 1-credit retake). Both may go to clips once that's decided.

**Note for the clips gate (Wan 2.7, shot 03, user exception per bible §5):** QC will check that the audio is **our generated chant** (its source logged), with no other voices. The clip runs 5 s and is trimmed to about 2 s in the edit, so the chant line has to land inside the trimmed part.

**Update (2026-12-13):** the Showrunner chose option (a) for shot 03: the band overlap is accepted with no retake, and the Wan prompt adds "the foreground key lunges up-left out of frame". **Shot 03: PASS.** Both pilot stills are cleared for clips. At the clips gate, QC checks that the foreground key really leaves the banner area within the trimmed window.

---

## Pilot stills v3 (the user's redesign), 2026-12-13. The earlier pilot clips c92532ae and 594a7e0f are superseded.
| Shot | Job ID | Result | Findings |
|---|---|---|---|
| **01** | 646703fc | ✅ **PASS** | The v3 Oalgo (stocky, not swollen) screaming and diving toward the lens down the new **white padded zero-G corridor** with red beacons. Suit: blue ring, flag on the left arm, two-button box, gloves ✅. The patch is the orange rocket design ✅. Its bottom text is a garbled "KUBA", meant to be "NASA". It's illegible at phone size, so it's acceptable here, but see the prompt fix in char-sheets v3. v3 brass keys swarm behind and around him ✅. **Watermark:** only his boot is behind the banner. The blurred foreground keys sit at the far left and right, outside the band ✅. |
| **03** | 65f23710 | ✅ **PASS** | The v3 brass skeleton keys, with large screaming Oalgo faces in the ornate bows, lunge through the white corridor ✅. **Watermark:** the blurred foreground key's face is at the left edge, outside the band ✅. Only the shaft and bit of the small center key pass behind the banner, and no faces ✅. Better than the old 03. |

Ledger: both stills are logged at 1 credit each ✅. **Pilot spend so far: 27.5 of 40** (including the 23.5 already spent on the now-superseded clips). Re-rendering both pilot clips would add about 16 + 7.5 = 23.5, for a total of about 51, which is **over the 40 pilot cap**. That needs the user's OK, or a re-render of only one clip (shot 01 on Veo, for 43.5). The Showrunner has said the user decides.

**Note for the Writer (continuity):** bible §3 now sets the main set as a **zero-G** corridor, and still 01 shows Oalgo floating and diving. The script's wording ("sprints", "runs", and fix E, which made the crew stand instead of float) is from before that. Decide on one rule, zero-G everywhere or artificial gravity, and align the action lines before the full stills batch, or the continuity will jump between shots.

**Update (2026-12-13, user correction):** Oalgo v3 86fb4697 was **rejected** by the user, so Oalgo stays on sheet 4963a161 (PASS), and the NASA-patch issue is moot. **Still 01 646703fc is VOID** because it used v3, and it has to be redone with 4963a161 plus the brass keys. **Still 03 65f23710: PASS stands.** Keys v3 a7758d46: PASS. Kid Oalgo: PASS (built on 4963a161). Gravity: bible §3 now says **normal gravity everywhere**, with no floating. QC will fail any still that shows floating characters.

## Pilot still 01 redo: 34b67a83 (Oalgo 4963a161 + brass Keys v3), 2026-12-13
| Check | Result | Note |
|---|---|---|
| Oalgo likeness | ✅ | Matches sheet 4963a161: the egg dome, inflated cheeks, heavy pouting lip and tan skin, mid-scream. |
| Normal gravity | ✅ | A running stride: his front boot is about to plant on the floor and his body leans forward. He reads as running, not floating. Only the keys fly, which is correct. |
| No NASA | ✅ | The patch has only "JUPITER ONE" and no other text. |
| Master patch | ✅ | An orange disc with a navy center and a rocket, no rings. Blue ring, flag on the left arm, two-button box, gloves ✅. |
| Keys v3 | ✅ | Slim brass skeleton keys with Oalgo faces in the bows, swarming the white padded corridor with red beacons ✅. |
| Watermark band | ✅ | Only his front boot is behind the banner, and his face and the keys are clear. The two blurred foreground keys are at the far left and lower right, outside the band. |

**VERDICT: PASS.** Pilot stills 01 (34b67a83) and 03 (65f23710) are both PASS and ready for clips.

## Pilot stills on gpt_image_2 (the user switched models, bible §5), 2026-12-13
| Shot | Job ID | Result | Findings |
|---|---|---|---|
| **01** | 34507c44 | ❌ **FAIL (gravity)** | Oalgo's likeness to 4963a161 is good (egg dome, puffy cheeks, pout, tan skin, mid-scream) ✅. The suit is right: blue ring, two-button box, the master orange rocket patch with no NASA ✅. The patch text is slightly garbled ("JUPITER OUE"), which is illegible at phone size. **But he is floating:** both legs dangle with his boots well above the floor, which is visible far below, and his body hangs in mid-corridor. That breaks the **bible §3 normal-gravity rule** ("no floating"). Watermark: only his lower leg is in the band, and the blurred keys sit at the edges ✅. |
| **03** | ad481d26 | ❌ **FAIL (watermark band)** | The brass keys are on model, with photoreal screaming Oalgo faces in ornate bows and the padded corridor with a red beacon ✅. **But the lower-right key's face sits in the band:** with the real banner composited, its eyes and screaming mouth are half covered by "Made with cantina". A face behind the watermark is exactly what the band rule prevents. |

**Fixes (cheapest first):**
- **Option A, free:** use the **alternates, which already PASS**: 01 = 34b67a83 (a running stride with normal gravity, the band clear) and 03 = 65f23710 (no faces in the band). They're from gpt_image_2_6. If the user wants gpt_image_2 for the look, use option B for these two only.
- **Option B, 1.25 each, the one allowed retake per shot:**
  - 01: add "**both boots touching the floor, mid-running stride, normal gravity, NOT floating**".
  - 03: add "**no key face in the lower-middle of the frame; lower-middle shows only corridor floor or key shafts**".

Ledger: both are logged at 1.25 each ✅. **Pilot: 28.5 + 2.5 = 31 of 40.** Option B would make it 33.5, which leaves about 6.5 credits, not enough to re-render both clips (about 23.5). **The pilot clips will need the user's OK to go over the 40 cap either way.**

## FINAL pilot stills on gpt_image_2 (chosen by the user), 2026-12-13
| Shot | Job ID | Result | Findings |
|---|---|---|---|
| **01** | 5338b6f4 | ✅ **PASS** | **Gravity:** a running stride with his boots at floor level and his shadow on the deck under him. Not floating ✅. **Model:** Oalgo matches 4963a161 (egg dome, puffy cheeks, pout, tan skin), mid-scream ✅. **Patch:** the master design (orange, navy center, rocket, no rings). The text is slightly garbled at full size and illegible on a phone, and there's **no NASA** ✅. Blue ring, two-button box, gloves ✅. **Keys v3:** a brass swarm in the white padded corridor with red beacons ✅. **Watermark band:** only his boots are behind the banner. The blurred keys are at the left edge, outside the band ✅. |
| **03** | 6d8b98c1 | ✅ **PASS** | **Keys v3** are on model: ornate brass bows with screaming Oalgo faces that match 4963a161 well ✅. **Watermark band:** all five faces are above about 60% of the height, and only a blurred foreground key shaft passes behind the banner ✅. This is the cleanest 03 yet. |

Ledger: both are logged at 1.25 each ✅. **Pilot total: 31 + 2.5 = 33.5 of 40.** Clips for these stills (about 16 for Veo on 01 and 7.5 for Wan on 03) would make it about 57, **over the 40 cap, so it needs the user's OK**.
**Pilot stills locked: 01 = 5338b6f4, 03 = 6d8b98c1.** Alternates: 34b67a83, 65f23710.

## Shot 03 rework: 15558a86 (gpt_image_2, fast chase per the user), 2026-12-13. Replaces 6d8b98c1.
✅ **PASS.**
- **Speed:** a dense swarm of brass skeleton keys streaks down the white padded corridor at the lens. Radial motion blur, keys whipping past on both sides, red beacons. It reads instantly as "they're coming at YOU" ✅.
- **Keys on model:** ornate brass bows with screaming Oalgo faces. The **nearest key's face is sharp and readable** (center), which also answers the blur concern from the script re-check ✅.
- **Watermark band:** every face is above about 65% of the height. Only the center key's shaft passes behind the banner, and the blurred near-key at the far left edge is outside the band ✅.

---

# FULL EP01 STILLS, batch 1 (23 stills, gpt_image_2), 2026-12-13
Method: every still was downloaded at full resolution, the real banner composited with the band drawn (40% width, 75% height), viewed in contact sheets, and the chest patches cropped and checked at 100%.

| Shot | Job ID | Result | Notes |
|---|---|---|---|
| 02 | 6813a52f | ✅ PASS (soft) | Piegengoo (67b414c0) runs, filming over his shoulder, with his front boot planting on the deck. Normal gravity ✅. Keys in the background ✅. *Soft:* his chest patch is a **navy disc with a red rocket** rather than the orange master. It has no rings and is illegible at phone size, so it's acceptable. |
| 05 | 7fe6a6ba | ✅ PASS | Kid Oalgo on the roof with the telescope and the cardboard helmet. Reads as about 9 ✅. Only the house is in the band. |
| 06 | 2bcd0251 | ✅ PASS | Three kids laughing and pointing up, one holding the dented helmet. Mild teasing, not abuse ✅. Faces above the band. |
| 07 | a8ea8e2c | ✅ PASS | The kid wipes a tear and looks up; the helmet (kid doodles) sits in the band, which is a prop, not a face ✅. |
| 08 | 590d82da | ✅ PASS | Oalgo (4963a161) with his helmet, and Bex saluting on the launch gantry. Both have the master orange rocket patch ✅. Legs only in the band. |
| 09 | 8656b721 | ✅ PASS | Oalgo grinning, eyes wet, at liftoff, with an engine glow in the window. Master patch ✅. |
| 10 | 2086cdc8 | ✅ PASS | **The ad, per §4b-B:** the phone is up to the lens on the right ~45% and shows **the exact Cantina app screenshot**. Piegengoo's eye, beak and lips peek in from the left ✅. Patch: orange rocket, "JUPITER ONE" ✅. The phone screen is above the band ✅. |
| 12 | 4e30a62c | ✅ PASS | Bex leaning back in the co-pilot seat, Jupiter small in the window ✅. |
| 13 | c9776b53 | ✅ PASS | The ship in front of giant Jupiter, with no text ✅. |
| 15 | d42772fb | ✅ PASS | From behind at the window: Piegengoo's hand on Oalgo's shoulder ✅. |
| 16 | 7a5df923 | ✅ PASS | Bex taps the red panel by the round outer door ✅. Master patch ✅. |
| 18 | df039f15 | ✅ PASS | Bex at the door crack. A brass key with a tiny Oalgo face peeks in under a glowing Earth hologram ✅. |
| 19 | bd191f88 | ✅ PASS | Bex's slow evil smile, a close-up in blue light ✅. |
| 20 | 7eb3e9b7 | ✅ PASS | Piegengoo filming in the dark corridor with the red REC light on ✅. |
| 21 | c4f12fa5 | ✅ PASS (soft) | Bex pulls the big lever on the outer door ✅. *Soft:* seen from behind, his **left upper arm shows the rocket patch where the US flag belongs**. That's minor at phone size, so no retake. |
| 23 | 8e3f591b | ✅ PASS | Oalgo jolts awake in his bunk (in a T-shirt with the mission patch) with the brass swarm in the doorway ✅. Faces above the band. |
| 24 | 52345d9b | ✅ PASS | Bex waves smugly from the pod window as it blasts away, with Jupiter behind ✅. |
| 25 | 6a726574 | ✅ PASS | The loop: Oalgo runs down the padded red-alarm corridor with the keys behind, framed like 01 ✅. Normal gravity ✅. |
| **26** | fa525d1d | ❌ **FAIL** | Piegengoo running with his phone past the black box ✅. **But his chest patch is a ringed SATURN planet** ("JUPITER ONE" around a ringed orange planet). That breaks the locked master-patch rule (bible §3: no rings or Saturn). **Retake** with the master-patch line and sheet 4963a161 attached for the patch (1.25). |
| 27a | 07ce0df2 | ✅ PASS (soft) | Oalgo cornered, talking into the orange black box recorder with sweat and tears ✅. The patch is the orange master design. Its bottom text is a garbled "KUBA"/"NASA"-like smudge, illegible at phone size, so it's acceptable. |
| 27b | fa906130 | ✅ PASS | An extreme close-up of Oalgo's eyes and mouth at the recorder ✅. Strong likeness. |
| 28 | a76d3f39 | ✅ PASS | Brass keys lunge with screaming Oalgo faces and glowing eyes, per the prompt ✅. Only shafts are in the band. |
| 29 | b2e945d4 | ✅ PASS | **The ending ad, per §4b-C:** full-length Oalgo in the cockpit with Jupiter through the window, holding the **exact "Made with cantina" banner** at his chest in both hands. The banner sits above the band ✅. Normal gravity ✅. |

**Batch 1: 22 PASS, 1 FAIL (26: Saturn patch).** Retakes already running: 11 (Saturn patch), 14 (cardboard helmet), 17 and 22 (faces in the band). QC will gate them when their IDs arrive.
**Ledger:** ✅ logged under "ep01 stills" (QC initially missed this because of the stage name; corrected 2026-12-13).

## Retakes 11, 14, 17, 22 (gpt_image_2), 2026-12-13
| Shot | Job ID | Result | Notes |
|---|---|---|---|
| 11 | a510e458 | ✅ PASS | AD (b): the exact Cantina app screenshot on a phone filling the right side, with Piegengoo's eye, beak and grin at the left ✅. The patch is now the orange rocket design (no Saturn) ✅. **Editor:** the banner covers the phone's **bottom nav bar** (Home/Bots/Chats/Discover) and part of his patch. The main screen content ("Create a video", Featured Bots) stays clear. Acceptable, and the Editor's screen paste-over must keep the same position. |
| 14 | 547487be | ✅ PASS (soft) | Oalgo in profile at the window with Jupiter, holding the **dented cardboard helmet with stars and a rocket** (it matches 05–07) ✅. Master patch ✅. *Soft:* no tears are visible yet (the script wants tears), so let the Veo prompt bring them ("tears roll down his cheeks"). The helmet is a prop in the band, which is fine. |
| 17 | 9bd2173a | ✅ PASS | The hull exterior covered in clinging brass keys with tiny faces, Jupiter's glow, and black space below. The band is empty ✅. |
| 22 | 55234d90 | ✅ PASS | The round outer door is open and a river of screaming brass keys pours in, all in the top 60%, with an empty floor below ✅. |

Still open: **26** (Saturn patch, retake requested).

## Shot 26 retake: 9f0fedb3, 2026-12-13
✅ **PASS.** Piegengoo (67b414c0) filming with his phone beside the orange REC black box recorder. **The patch is now the orange master design** with the rocket and "JUPITER ONE", no rings and no Saturn ✅. Only his torso is in the band. **The EP01 stills set is COMPLETE: all 30 shots PASS (04 is made in the edit).**
