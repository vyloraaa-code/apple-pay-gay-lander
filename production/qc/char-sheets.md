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

---

# RE-CHECK on 2026-12-13: the user's cast redesign (bible §3 at 1d972fa)
QC downloaded the sheets at full resolution and compared them with the references: Oalgo photo ea7ff3c7, @pigeongoo b912c5d5, banana bot 291db26a, and Keyalgo 44a9a865.

| Character | Job ID | Result | Findings |
|---|---|---|---|
| **Oalgo v2** | 4963a161 | ✅ **PASS** | The face is a strong match to the user's photo ea7ff3c7: an egg-shaped bald dome, inflated puffy cheeks, a heavy pouted lower lip, small eyes and light-tan skin. There's only one face on the sheet (the left panel is cropped at the neck) ✅. The suit is right: a glossy blue ring ✅, the flag on his left arm in the front, back and portrait views ✅, the grey box with red and white buttons ✅, grey ribbed joints ✅, and white gloves and boots ✅. "JUPITER ONE" reads correctly ✅. **This patch (an orange disc with a navy center and a rocket) is now the master patch.** |
| **Keys v2** | 70a1ba6b | ✅ **PASS** | Shiny gold modern keys with a round head and a hole, notched blades, and a **screaming face that matches the new Oalgo** (puffy cheeks, big lips). This is exactly the Keyalgo look of 44a9a865. Note: the background is a red corridor. That's fine as a swarm reference, but stills should still attach it only for the keys. |
| **Sanana Bex** | a3f85761 | ✅ **PASS (look)** / ⚠️ see the originality note | A strong match to the user's banana bot 291db26a: the peeled-banana head with a human face grown in, a sly half-smile, and the peel flaps draped over the shoulders. The suit is right: blue ring, flag on the left arm, box with two buttons, and a patch in the master style (orange with a rocket) ✅. Minor: the patch text on the left panel is garbled. Fix it in the stills by attaching the Oalgo sheet for the patch, so no retake is needed. |
| **Piegengoo v3** | 67b414c0 | ❌ **FAIL** | The athletic build is good ✅. But the **head is still a realistic rock pigeon**: side-set **orange-red** eyes, a real hooked beak, a white cere and **glossy pink** lips. Bible §3 now says forward-facing deadpan **brown human eyes with heavy lids, a stubby nose-like beak with nostrils, and full nude peach-beige lips (match b912c5d5)**. The ledger says v3 was "text only", so the reference was never attached. The patch is also wrong: it shows a **ringed planet**, which breaks the locked master patch ("no rings"). |

## Originality note on "Sanana Bex" (QC must flag this; the user decides)
The competitor's reference reel (`research/competitor-breakdown-piegengoo-part1.md`) has a **villain called "Bex", a banana man**, and bible §1 bans copying their characters. If the banana is an **official Cantina bot** that any creator can use (like @oalgoo, @pigeongoo and @keyalgo), using its look is fine. In that case:
- **Confirm that the bot's real name** on Cantina is "Sanana Bex". If "Bex" only comes from the competitor's video, rename him, for example to "Sanana".
- **Keep his plot role different from theirs:** no jealousy over the captain's seat, no "homie", no turning a key to open a hatch, and no classroom bully backstory. He uses "bro", which is good, and the v3 outline's "a deal with the Keys" motive is fine.

If the banana is **not** a Cantina bot, it's a competitor character, and the episode is at risk of rejection for stolen content. Bring back Dill (already made, 8e75e0a6) instead.

## Budget
- The ledger sum for the sheet stage is **15.87** (the first round 7.87 + the redo 8.00), not 17.87 as reported. If there were 2.0 credits of calls that aren't logged, please add the rows. Otherwise the figure is 15.87.
- Either way, it's over the 15 cap. **The Showrunner accepted that in writing** (the user directed the redesign) ✅.
- The Piegengoo fix below adds about 1.5, for about 17.4 by the ledger.

## VERDICT: Oalgo ✅ PASS · Keys ✅ PASS · Sanana Bex ✅ PASS on the look (pending the name and Cantina-bot confirmation) · Piegengoo ❌ FAIL
**Piegengoo fix (one retake, `seedream_5_5`, about 1.5 credits):**
- **Attach b912c5d5 as an image reference** ("the head matches the attached reference exactly").
- Remove "rock pigeon", "orange-red eyes", "cere" and "pink" from prompt 4, and describe: a big smooth blue-grey pigeon head; forward-facing brown human eyes with heavy, half-lowered lids and a deadpan stare; a short, stubby, nose-like beak with nostrils; full nude peach-beige lips; a teal iridescent neck. Keep the athletic build.
- **Patch:** exactly one, in the master design (an orange disc with a navy center and a rocket, JUPITER ONE, **no rings**). Better still, also attach Oalgo sheet 4963a161 for the suit.
- If this retake also misses, flag it to the Showrunner. Don't loop (bible §6). An alternative is to make his still-time head from the reference directly with `gpt_image_2_6`.

---

# GATE: Kid Oalgo reference 6a2e0439 (2026-12-13)
QC compared it with Oalgo sheet 4963a161 and photo ea7ff3c7. It's logged at 1.75 credits ✅ (the script estimated ~1.5).

| Item | Result | Note |
|---|---|---|
| Likeness to adult Oalgo | ✅ | The same puffy round face, heavy pouted lower lip, small brown eyes and light-tan skin. It clearly reads as "mini Oalgo". |
| Wardrobe and props per the script | ✅ | A faded red hoodie, jeans and sneakers, and a silver-painted cardboard space helmet under his arm. The helmet has kid-drawn planet and rocket doodles, which is fine because it's a toy, not the mission patch. A full-body view and a close-up, on a neutral backdrop. |
| Reads as about 9 years old | ⚠️ soft | The face has adult skin texture and an adult expression, so at a glance he can read as a short adult rather than a child. The "25 YEARS EARLIER" card helps. **No retake needed.** In the still prompts for 05 and 07, add: "a young child of about 9, smooth youthful skin, childlike proportions, softer and wider eyes". |
| Banned content | ✅ | A neutral, fully clothed portrait. |

**VERDICT: PASS**, with the prompt note above for stills 05 and 07.

## Brand media on Higgsfield (for still references)
- Banner: e7472e3a-cc95-4ebb-8c66-807434a36d22. Attach it to still 29.
- App screen: 15c53782-f164-40da-b8ea-d8a65d8380e9. Attach it to stills 10 and 11.
- Master patch: the Oalgo sheet 4963a161 patch (an orange disc with a rocket, no rings), per bible §3.

## Status of the sheet gate
| Character | Status |
|---|---|
| Oalgo 4963a161 | ✅ |
| Keys 70a1ba6b | ✅ |
| Sanana Bex a3f85761 | ✅ (the waiver is recorded in bible §3) |
| Kid Oalgo 6a2e0439 | ✅ |
| **Piegengoo** | ❌ the retake is pending the user. **Shots with Piegengoo (02, 10, 11, 13, 15, 20, 26) must not start until it passes.** Shots without him may start. |

---

# Piegengoo, closed on the user's decision (2026-12-13)
**The user approved sheet 67b414c0 as-is:** an athletic build, a realistic rock-pigeon head, orange-red eyes and pink lips. The @pigeongoo official-bot look (b912c5d5) is **dropped**, and bible §3 is updated. QC's earlier FAIL is withdrawn. **VERDICT: PASS (user decision).**
- **The patch:** this sheet shows a ringed planet. It's corrected in the stills, not by a retake: every still prompt with Piegengoo must carry the master-patch line (the Oalgo 4963a161 patch: an orange disc with a rocket, JUPITER ONE, no rings), plus the Oalgo sheet attached. **At the stills gate, QC fails any Piegengoo still whose patch shows rings.**
- From now on, stills are gated against 67b414c0 for Piegengoo's head and build.

## Sheet gate: COMPLETE ✅
Oalgo 4963a161 · Keys 70a1ba6b · Sanana Bex a3f85761 · Piegengoo 67b414c0 · Kid Oalgo 6a2e0439. All shots may go to stills.

---

# GATE: user redesign v3 (2026-12-13; bible §3 updated)
| Item | Job ID | Result | Findings |
|---|---|---|---|
| **Oalgo sheet v3** | 86fb4697 | ✅ **PASS**, with one fix to the prompts | A stocky, natural build with a full face that is **not swollen**, per the user's direction. The face keeps the signature features of photo ea7ff3c7 (bald dome, broad nose, full closed-lip pout, small warm brown eyes, tan-brown skin), so it reads as the same man, toned down as asked. There's one face (the left panel is headless) ✅. Blue ring ✅, flag on the left arm ✅, two-button box ✅. ⚠️ **The patch says "NASA"** under the art. NASA is a real agency, and its name or insignia in a paid campaign implies an endorsement (rule 9: no other brands). **Fix:** every suited still prompt must say the patch has "only the words JUPITER ONE, no other text, no NASA", and should keep attaching the v2 master-patch sheet 4963a161, which has no NASA text. No retake of the sheet is needed. |
| **Keys v3** | a7758d46 | ✅ **PASS** (soft note) | Slim antique brass skeleton keys with ornate bows and a skin-toned Oalgo face in each bow, swarming down a white padded corridor with red beacons, exactly as described ✅. *Soft:* the faces in the bows are **puffier**, closer to the v2 and photo Oalgo than to the v3 sheet. Fine for a screaming caricature, but stills should attach the v3 Oalgo sheet when the faces are large (as in 03). |
| **Kid Oalgo** (vs v3) | 6a2e0439 | ✅ **still PASS** | Side by side with the v3 face: the same eyes, nose and closed-lip pout, and the same skin family (the kid is a shade lighter). His cheeks and jaw are puffier, which reads as baby fat on a child. **He reads as young v3 Oalgo. No retake needed.** |

# Pilot stills v3, with the banner composited (see `ep01-stills.md`)
Recorded in ep01-stills.md.

**Update (2026-12-13):** the user **rejected Oalgo v3 86fb4697**, so Oalgo stays on 4963a161 (PASS). Keys v3 a7758d46: PASS (its puffier bow faces actually match 4963a161 better). Kid Oalgo: PASS. Bible §3 now also bans real agency names (no NASA).
