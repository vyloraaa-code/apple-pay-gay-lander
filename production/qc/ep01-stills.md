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
