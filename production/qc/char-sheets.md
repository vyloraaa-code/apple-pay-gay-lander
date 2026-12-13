# QC: CHARACTER SHEETS gate (first pass)
Checked on 2026-12-13. QC downloaded the full-resolution images through their job IDs, which are in `ASSETS.md` (`jobs_wait`, a free read, then the d8j0ntlcm91z4 CDN). It compared them with bible §3, `prompts/character-sheets.md` and the Showrunner's two **official references**:
- Oalgo: `…/5821f172-a2c4-4093-b38f-9b7922026bf8.jpg`
- Keys: `…/44a9a865-2b86-49c2-84f9-dde7fdf00204.jpg`

The Oalgo redo and the new Keys haven't been pushed yet. Their rows below are for the **current** IDs, plus what the redo needs to pass. QC will re-check them when the new IDs land.

## What the official references show
- **Oalgo (5821f172):** an extremely round, inflated-looking face and head with a smooth, slightly egg-shaped bald dome. He has **light-medium tan/brown skin**, which is much lighter than the "medium-dark brown" in the prompt. He has small, close-set dark eyes, very puffy cheeks, big full protruding lips with the lower lip pushed out in a pout, a broad flat nose, a heavy double chin, small ears, and a white crew-neck tee in the photo.
- **Keys (44a9a865):** a **modern flat house key in shiny gold**, not an antique skeleton key. It has a round head with a hole at the top, a short notched blade, and **Oalgo's own face** filling the round head, with open-mouth surprise rather than a scream. The background is starfield space.

Bible §3 has since been updated (6a7bf76) to the official Oalgo and the Keyalgo keys ✅. **`prompts/character-sheets.md` prompts 1, 3 and 6 still describe the old designs**: a medium-dark-brown Oalgo, and brass skeleton keys with screaming faces. Update them before the redo, so nothing drifts back. The EP01 script has the same problem (see `qc/ep01-script.md` fix C).

**Piegengoo vs the official @pigeongoo reference (b912c5d5), checked on 2026-12-13: ❌ mismatch.** The reference is **not** a realistic rock pigeon:
- It has a big, smooth, almost skin-like blue-grey head, with only fine feather texture.
- The **eyes face forward, human-style**: brown irises, heavy, half-lowered lids and a deadpan stare. They are not orange-red eyes on the sides of the head.
- The beak is **short, stubby and nose-like**, with visible nostrils, sitting just above the mouth.
- The lips are **full, nude peach-beige**, not glossy pink.
- The neck and chest are **teal-blue with an iridescent sheen**.

Our sheet #4 has side-set orange-red eyes, a real pigeon beak and pink lips, so it doesn't match. Fold this into the planned Piegengoo redo (one patch). Attach b912c5d5 as the face reference and update prompt 4 to match the description above.

## Results
| Character | Job ID | Result | Findings |
|---|---|---|---|
| Oalgo face #1 | 3161ba07… | ❌ FAIL | A different man from the official reference: the skin is much darker, the face is narrower with folded brows, and the lips are ordinary rather than big and pouted. It doesn't match the reference. |
| Oalgo outfit #2 | c1c18c31… | ✅ usable | The flat-lay is fine as an outfit reference. |
| Oalgo sheet #3 | 9c5f5322… | ❌ FAIL (face) / ⚠️ suit | **Face:** same problem as #1, so it fails against the reference. **Suit:** the "JUPITER ONE" text reads correctly ✅, the flag is on his left arm ✅, the grey box has red and white buttons ✅, and the neck ring is deep navy (close enough to blue, ✅ after the redo). There are **two faces** on the sheet (left and right panels), when the prompt asked for one ⚠️. There are extra blue wrist cuffs and two chest valves, which is fine if every character keeps them. The **patch design differs** from the other two characters (see the cross-cast row). |
| Piegengoo #4 | e3ec1006… | ❌ FAIL | **It doesn't match the @pigeongoo reference** (see above: forward human eyes, nose-like beak, nude lips). Otherwise it was well made: a real rock-pigeon head, orange-red eyes, glossy pink lips, iridescent neck feathers, and a short, plump build ✅. The flag is on the left arm ✅, the ring is glossy blue ✅, and the box has red and white buttons ✅. **Defect: two JUPITER ONE patches** on the front (left panel), and the top one is garbled ("JUPITER OF"). He must have exactly **one** patch. |
| Commander Dill #5 | 8e75e0a6… | ✅ PASS (with a note) | A tall pickle head with a face grown from the warty skin, heavy brows, a pencil mustache and a smug half-smile ✅. Lanky build ✅. Flag on the left arm ✅, glossy blue ring ✅. **Note:** the JUPITER ONE patch is printed **on the grey chest box** instead of on the suit fabric. That's acceptable if the shot stills keep it that way. |
| The Keys #6 | 4683348d… | ❌ FAIL against the reference | It perfectly matches the *bible* (antique brass skeleton keys with tiny screaming faces), but **not the official reference** (a gold modern house key with Oalgo's face). Use the reference. |
| **Cross-cast suit check** | all | ❌ FAIL | **The JUPITER ONE patch isn't the same design across the cast.** Oalgo has an orange disc with a rocket and a navy segment. Piegengoo and Dill have a navy disc with an **orange ringed planet that reads as Saturn**. Bible §3 needs one identical patch on everyone, and a ringed planet is the wrong planet. |

Budget: 7.87 credits spent on the sheets so far, against a cap of 15 (all 6 calls are logged ✅). That leaves about 7.1 credits for the redos.

## VERDICT: FAIL (Dill passes and is approved; the others need the fixes below)

## Fixes (cheapest first, within the 7.1 credits left)
1. **Oalgo (redo already planned):**
   - Make a new face #1 using the official reference **5821f172 as an image reference** (or skip `soul_2` and use the reference directly as face #1). The face must match: light-medium tan skin, small dark eyes, puffy round cheeks, big pouted lips, an egg-shaped bald dome and a double chin.
   - Regenerate sheet #3 with that face plus outfit #2.
   - **One face only**, in the right panel.
   - Keep the deep-blue ring, the left-arm flag and the two-button box.
2. **One shared patch design, the "master patch":** choose **Oalgo's new #3 patch** as the master once it passes.
   - Rewrite the patch line in every prompt to say "**an orange banded Jupiter disc (no rings)** with JUPITER ONE around the border", the same on everyone.
   - In every shot still, attach the Oalgo sheet as well, so the patch carries over.
   - The current Piegengoo and Dill patches show a ringed planet. Either regenerate them, or accept them for now and correct the patch in the stills. QC recommends redoing **Piegengoo** (it's needed for fix 3 anyway). For Dill, QC accepts correcting the patch in the stills, which saves 1.5 credits.
3. **Piegengoo:** regenerate #4 (`seedream_5_5`, 1.5 credits) with these changes:
   - attach **b912c5d5** as the face reference, and describe the head the way the reference looks (above);
   - "**exactly one** round JUPITER ONE patch on the left chest";
   - the master patch, as locked in bible §3.
4. **The Keys:** a new reference that matches **44a9a865**: a shiny gold flat modern house key, a round head with a hole, a short notched blade, and **Oalgo's face** in the head. For the swarm, several of them with screaming, hungry expressions in a dark red-lit background. About 1.5 credits.
   - The script's **Lil Key** then becomes a smaller gold key with a cute, wide-eyed Oalgo face. It needs its own reference too (see `qc/ep01-script.md` fix E).
5. When the new IDs are pushed, QC re-checks only Oalgo, the Keys, Piegengoo and the cross-cast patch. Expected total: 7.87 + about 1.75 (Oalgo sheet) + 0.12 (face) + 1.5 (Piegengoo) + 1.5 (Keys) ≈ 12.7, which is ≤ 15 ✅. The Lil Key reference (about 1.5) would take it to about 14.2, which is still ≤ 15.
