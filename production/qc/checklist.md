# QC checklist: Oalgo × Jupiter Incident

QC is the strict second pair of eyes at every stage gate. QC never generates anything paid and edits only `qc/`.
Each check is saved as `qc/epNN-<gate>.md`. It lists every item below as ✅ / ❌ / N/A with a note, then ends with **VERDICT: PASS** or **VERDICT: FAIL** and the exact fixes (shot number, what is wrong, and what to change).
One ❌ on a **[HARD]** item is an automatic FAIL. A ❌ on a **[SOFT]** item is a FAIL unless the Showrunner waives it in writing.

Sources of truth: `BIBLE.md` (section 2 is the campaign rules, section 3 the cast, section 4 the style, sections 5 and 6 the models and caps), `research/competitor-breakdown-piegengoo-part1.md`, `scripts/TEMPLATE.md`, `ASSETS.md` and `LEDGER.md`.

---

## 0. Every gate: the budget check
- [ ] **[HARD]** Every paid call for this stage is in `LEDGER.md` (date, session, what, model, credits, job id), and every job ID in `ASSETS.md` has a matching ledger row.
- [ ] **[HARD]** The stage total is under its cap: character sheets ≤ 15, pilot ≤ 40 (then stop for the user's review), episode ≤ 650 in total (stills ~30, clips ~500, retakes ~100, voice ~20). Research is at most 3 video analyses per round.
- [ ] **[HARD]** Only the locked models and settings from bible section 5 were used: `soul_2`, `seedream_5_5`, `gpt_image_2_6` (stills 9:16 1k medium), `veo3_1` (`veo-3-1-fast`, `basic`, 9:16, 4 s, or 6 s only when the line won't fit).
- [ ] **[HARD]** At most one retake per shot. A shot that fails its retake is flagged, never looped.
- [ ] **[SOFT]** The batch was quoted with `estimate_*` before it ran.
- [ ] **[SOFT]** The running balance is roughly the starting balance (5,153) minus the ledger total. Any unexplained gap is reported.

---

## Gate 1: Script (`scripts/epNN.md`)
**Campaign rules**
- [ ] **[HARD]** Oalgo is the main character: he drives the story, has the most lines, and is in the hook and the ending.
- [ ] **[HARD]** The plot is Oalgo + the Keys + the Jupiter Incident. The Keys are on screen and matter to the plot. Jupiter, Jupiter One or the mission is named.
- [ ] **[HARD]** **Mid-video ad:** the ad shot number is ≤ 50% of the total shot count, and its estimated time is ≤ 50% of the runtime (aim for about 35%). A character holds a phone or tablet showing the Cantina app, or a "Made with Cantina" sign, for a reason inside the story (like Piegengoo filming). The line names Cantina.
- [ ] **[HARD]** **Ending ad:** the last shot has a character holding the Cantina watermark or sign and telling viewers to download Cantina ("Part 2? Download Cantina.").
- [ ] **[HARD]** English only. Nothing sexual, nothing aimed at kids, nothing illegal, no self-harm jokes, no bullying played as approval, no other brands, songs or copyrighted characters. Bullying in a flashback is fine only if the story is clearly against it.
- [ ] **[HARD]** Original: no story beats, lines, shots or characters copied from @piegengooclips (no Bex or banana villain, no owl teacher, no eagle podium, no "25 YEARS AGO" classroom, no repeated hatch-nine setup, no reused lines). We copy the format, never the content.
- [ ] **[HARD]** The caption block's first hashtag is `#madewithcantina`.

**Cast and catchphrases**
- [ ] **[HARD]** Only the fixed cast (Oalgo, Piegengoo, Commander Dill, the Keys, Houston), plus one-off extras only if the Showrunner approved them.
- [ ] **[SOFT]** Piegengoo starts his lines with "cuh". Dill ends his lines with "bro". The Keys jingle, whisper "turn me…" and scream. Houston is only a radio voice, calm and ominous, never on screen.
- [ ] **[SOFT]** Oalgo stays in character: soft-hearted, hungry, cries easily, brave when it counts.

**Hook and clarity (against the competitor breakdown)**
- [ ] **[HARD]** Shot 1 is the most chaotic moment (the Keys chase), and it is understandable in under 2 seconds with no context.
- [ ] **[SOFT]** It follows the bible section 4 structure in order: hook, title card, setup, ad by about 35%, emotional beat, forbidden-rule tease, twist, loop back to the opening, then "Part 2?" with the ending ad.
- [ ] **[SOFT]** The villain or twist has a clear, set-up motive (a plant early, a payoff later). There is at least one beat of humor and one of emotion.
- [ ] **[SOFT]** The ending catches up with the opening shot and leaves a "Part 2?" question.
- [ ] **[SOFT]** A stranger could retell the plot in one sentence after reading the shot list.

**Format**
- [ ] **[HARD]** 25–35 shots, 60–95 seconds target, one spoken line per shot, about 10 words or fewer (fits 4 s). Any 6 s clip is justified.
- [ ] **[SOFT]** Every shot has a still prompt and a Veo prompt. Still prompts name every character (so their sheets are attached), the location, 9:16 framing, the pose, the expression and the light.
- [ ] **[SOFT]** Every Veo prompt has the motion, the exact line in quotes with the speaker's voice described, the ambience and SFX, and ends with "no subtitles, no text, no music".
- [ ] **[SOFT]** The ad and ending shots spell out what the phone screen or sign shows.
- [ ] **[SOFT]** Episode cost estimate: shots × (1 still + 16 or 24 for the clip), plus about 100 for retakes and about 20 for voice, is ≤ 650.

---

## Gate 2: Character sheets
Download each image from the job ID listed in `ASSETS.md` and look at it at full size.
- [ ] **[HARD]** **Oalgo:** heavyset, short, round build; completely bald shiny head; the same face as the `soul_2` face image (brows, eyes, nose, lips, skin tone); one face on the sheet (right panel).
- [ ] **[HARD]** **The JUPITER ONE suit, on every character:** white padded quilted spacesuit; glossy blue metal neck ring; small US flag patch on the **left upper arm**; round orange-and-cream patch on the chest with "JUPITER ONE" readable and spelled correctly; grey chest box with one red and one white button; grey ribbed joints at the elbows and knees; white gauntlet gloves; white boots with grey treaded soles.
- [ ] **[HARD]** **Piegengoo:** a real blue-grey rock-pigeon head with iridescent neck feathers, orange-red side eyes, a grey beak, and glossy pink human lips under the beak; short and plump.
- [ ] **[HARD]** **Commander Dill:** a tall, lanky dill-pickle head with a face grown from the warty skin, a pencil mustache and a smug half-smile.
- [ ] **[HARD]** **The Keys:** antique brass skeleton keys with a tiny screaming face in the round bow.
- [ ] **[SOFT]** Photoreal and cinematic. No extra fingers, melted text or extra faces. The patch reads at a small size.
- [ ] **[HARD]** The cost is ≤ 15 credits in total, and it's logged.

> **Open note for the Showrunner:** `prompts/character-sheets.md` step 3 (Oalgo's sheet) asks for a **deep navy** neck ring, a **rust-and-cream** patch and a **brick-red** button. Bible section 3 and the other three sheets say a **glossy blue** ring, an **orange-and-cream** patch and a **red** button. QC will check against the bible. If Oalgo's sheet comes out navy or rust, it's a consistency FAIL unless the Showrunner accepts it as a close match.

---

## Gate 3: Shot stills (one per shot)
For each still, check it next to the script line and the previous still.
- [ ] **[HARD]** Every character named in the shot is there, and nobody else is. Each face matches its sheet (Oalgo's face and bald head, the pigeon head with pink lips, the pickle head with its mustache).
- [ ] **[HARD]** Suit details match gate 2 (ring color, flag on the left arm, JUPITER ONE patch, chest box). The patch text is not garbled when it's readable in the shot.
- [ ] **[HARD]** 9:16 vertical, photoreal, no text, captions or watermarks baked in (except the ad and ending sign or screen).
- [ ] **[HARD]** **The ad still** clearly shows a phone or tablet with the Cantina app, or a "Made with Cantina" sign, held by a character. **The ending still** shows a character holding the Cantina sign.
- [ ] **[SOFT]** Continuity with the previous still: the same location, lighting, props, alarm state and side of the frame for each character.
- [ ] **[SOFT]** The action and framing match the script's camera notes, and the subject is in the center safe zone (not under the bottom watermark area or the top UI).
- [ ] **[SOFT]** No anatomy errors: hands, fingers, extra limbs, merged characters.
- [ ] **[HARD]** The still count and cost match the ledger (about 1 credit each).

---

## Gate 4: Clips (one Veo clip per still)
Download each clip and pull frames: `ffmpeg -i clip.mp4 -vf fps=2 f_%02d.png`. Listen to the audio.
- [ ] **[HARD]** The right character speaks the exact script line, with lips synced. There's no extra dialogue and no other language.
- [ ] **[HARD]** Faces and suits stay consistent across the whole clip: no morphing, no face swap, no patch drift.
- [ ] **[HARD]** No subtitles, burned-in text or music from Veo (we add music in the edit).
- [ ] **[HARD]** Oalgo's lines are flagged for the voice swap. After the swap, they're in his **official Cantina voice**, and the lip sync still holds.
- [ ] **[SOFT]** The catchphrases are heard ("cuh", "bro", "turn me…"). The Keys jingle and scream.
- [ ] **[SOFT]** The motion matches the action. No freezing, warping or sudden cuts inside the clip. The usable line is at least 1.2 s long.
- [ ] **[HARD]** Clip length is 4 s (6 s only where the script allowed it). The retake count is ≤ 1 per shot, and everything is logged.

---

## Gate 5: Final cut (`out/epNN.mp4`): the pre-post checklist
Check with `ffprobe` (size, length, fps) and frames: `ffmpeg -i epNN.mp4 -vf fps=1 f_%03d.png`, plus the frames at 0, 5 s, 50% and the last second.

**Campaign rules (all [HARD])**
- [ ] **Watermark:** the Cantina watermark is visible **by 5.0 s** and stays **until the last frame**. It sits center-bottom, never covered by captions, with **no black corners** or boxes around it. Check the frames at 0–5 s, every 10 s after that, and the final frame.
- [ ] **Mid-video ad:** the Cantina phone or tablet, or the "Made with Cantina" sign, appears **within the first 50%** of the runtime (write down the timestamp and the runtime). It's held by a character and fits the story.
- [ ] **Ending ad shot:** the last scene has a character holding the Cantina sign or watermark and saying to download Cantina.
- [ ] **Oalgo is the main character**, and every Oalgo line is in **his Cantina voice** (compare it by ear with the voice sample in `ASSETS.md`).
- [ ] **Keys, Jupiter and Oalgo** are all in the plot (the Keys on screen, Jupiter or Jupiter One named or shown).
- [ ] **English only:** dialogue, captions, title cards and on-screen text.
- [ ] **Nothing banned:** nothing sexual or aimed at kids, nothing illegal, no self-harm jokes, no bullying, no copyrighted music, characters or logos (the music and SFX are licensed or generated), no copied competitor footage or story.
- [ ] **Caption ready:** written in `qc/epNN-final.md`, with **`#madewithcantina` as the first hashtag**, English only, and a "Part 2?" or comment prompt.

**Format and quality**
- [ ] **[HARD]** 1080x1920, 9:16, H.264 mp4 with AAC audio, 60–95 s long. No frames cropped or letterboxed.
- [ ] **[SOFT]** Shot 1 hooks within the first 2 s. There's a title card, the average shot is about 1.8 s, and the story loops back to the opening before "Part 2?".
- [ ] **[SOFT]** Captions show one word at a time in bold white uppercase with a soft shadow, centered in the middle of the frame. They're in sync with the speech, spelled right, and kept clear of the watermark.
- [ ] **[SOFT]** The audio mix: dialogue always clear over the music and SFX, orchestral swells on the emotional beats, a drone for suspense, alarms and jingles in the chase. No clipping, and no silence gaps over 0.5 s.
- [ ] **[SOFT]** No broken frames, flashes of the wrong character, or obvious AI glitches left in.
- [ ] **[HARD]** The whole episode ledger total is ≤ 650 credits. The video file is not committed to git.

**After posting (reminders for the Showrunner)**
- Submit the post link right away. Never delete a post. No fake engagement.
- At 100K+ views, make sure there are Cantina-related comments: on Instagram and YouTube, pin one and reply to it; on TikTok, like and reply.
- Watch for at least 35% of viewers coming from the US, UK and Canada.

---

## Report template (`qc/epNN-<gate>.md`)
```
# QC: EPNN, <gate>   (date, files and job IDs checked)
| # | Item | Result | Note / exact fix |
|---|---|---|---|
...
Budget: <stage spent> / <cap>  (ledger rows checked: n)
VERDICT: PASS | FAIL
Fixes (if FAIL): 1. Shot 07: <problem> → <exact change> ...
```
