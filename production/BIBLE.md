# OALGO × JUPITER INCIDENT: Series Bible and Production Plan

This is the **single source of truth for every session**. Read all of it before doing anything.
If something isn't covered here, stop and ask the Showrunner (the main session). Don't improvise, and don't spend credits on experiments.

## 1. Goal
Make short AI drama videos for the AffiliateNetwork **Cantina (Jupiter Incident Dramas)** campaign.
- Pay: $1 per 1K views. A post needs at least 1.5K views to earn, and pay caps at $500 per post. Only views in the first 7 days count. Up to 3 posts a day.
- We copy the **format** of @piegengooclips, the reference video: its model, look, pacing and story structure.
  See `research/competitor-breakdown-piegengoo-part1.md`.
- We **never** copy their story, shots, footage or characters. The campaign bans stolen content, and copying would get our posts rejected. Our stories are our own.

## 2. Campaign rules (a video gets rejected if it breaks any of these)
1. **Oalgo** is the main character of every video and uses his **official voice from the Cantina app**.
2. The plot is about **Oalgo + the Keys + the Jupiter Incident**. Unrelated AI stories get rejected.
3. Characters speak naturally. The story needs humor, action, drama, suspense or a twist.
4. **Mid-video ad:** within the first 50% of the video, a character holds a phone or tablet showing the Cantina app, or a "Made with Cantina" sign. It must fit naturally into the story.
5. **Cantina watermark:** visible by second 5 and until the end, with no black corners. Position: center-bottom, like the reference.
6. **Ending:** in the last scene, a character holds the Cantina watermark or sign and tells viewers to download the app.
7. **#madewithcantina** is the first hashtag.
8. At 100K+ views, the video needs Cantina-related comments. On Instagram and YouTube, pin one and reply to it. On TikTok, like and reply.
9. No sexual content, nothing aimed at kids, nothing illegal, no self-harm jokes, no bullying. English only. Nothing else copyrighted.
10. Platform rules: no fake engagement, at least 35% of viewers from the US, UK and Canada, submit the post link right after posting, and never delete a post.

## 3. Cast (fixed: never redesign without the Showrunner's OK)
| Character | Who | Voice and catchphrase |
|---|---|---|
| **Oalgo** | Hero. Must match the **official Cantina Oalgo**: the user's photo ref ea7ff3c7, **sheet 4963a161** (user-confirmed; v3 86fb4697 was REJECTED by the user). Bald astronaut captain, big expressive face, soft-hearted, always hungry, cries easily, brave when it counts. | **His Cantina voice is required.** |
| **Piegengoo** | **User-approved sheet 67b414c0 is the look** (the user chose it over the official @pigeongoo bot look). Athletic build; realistic rock-pigeon head: blue-grey feathers, round orange-red eyes set on the sides, short grey beak, full glossy pink human lips, iridescent green-purple neck. Voice = clone cf73807a (from Cantina @pigeongoo). Loyal, nervous best friend; nosy, films everything on his phone. | Starts lines with "cuh". |
| **Sanana Bex** | Replaces Commander Dill. The user reviewed the copy risk and chose to keep the name and story. Smug co-pilot with a peeled-banana head, in the JUPITER ONE suit. Fake-friendly, secretly scheming. Look: ref 291db26a, sheet a3f85761. | Ends lines with "bro". |
| **The Keys** | **v3 a7758d46** (user: match the reference video): slim antique **BRASS skeleton keys**, each with a tiny skin-toned Oalgo face in the small round bow. The gold Keyalgo look is dropped. They swarm and scream silently. | **NO voice, no spoken lines, no whispers** (user decision). Their only sound is the "Keys keys keys O Algo" chant SFX, laid in by the Editor. USER DECISION: use the meme chant (production/voice/keys_chant_meme.mp3, Higgsfield audio media 81dab365). The user was told about the copyright/claim risk and accepted it. |

> **Houston was removed by the user.** No radio voice. Rules, warnings and teases come from the cast or on-screen text.

**Main set:** a white padded spaceship corridor with red alarm lights (user: match the reference video). GRAVITY RULE: normal gravity everywhere; characters run and stand, no floating. No real agency names (no "NASA") on suits or sets.

Everyone wears the **JUPITER ONE** suit: white padded spacesuit, glossy blue neck ring, US flag patch on the left arm, ONE round JUPITER ONE patch on the chest (master design = the patch on Oalgo sheet 4963a161: orange disc with a rocket, "JUPITER ONE" text; NO ringed/Saturn planet). The sheets are not regenerated: every still prompt with a suit must describe this master patch, which overrides the Saturn on the Piegengoo sheet), grey chest box with red and white buttons.
The exact sheet prompts are in `prompts/character-sheets.md`. Approved reference images and their IDs go in `ASSETS.md`.

## 4. Look and editing style (copied from the reference)
- **Look:** hyperreal 3D film. Photoreal human beside photoreal animal or fruit characters, cinematic lighting, 9:16 vertical.
- **Shots:** one spoken line per shot. The final cut averages about 1.8 seconds per shot, and about 25–35 shots makes a 60–95 second episode.
- **Structure:**
  1. Open on the most chaotic moment (the Keys chase).
  2. A title card such as "X DAYS EARLIER".
  3. Setup.
  4. Ad, by about 35% of the video.
  5. Emotional beat.
  6. A forbidden-rule tease.
  7. Twist.
  8. Loop back to the opening chase.
  9. "Part 2?" with the ending ad.
- **Captions:** one word at a time, bold white uppercase with a soft shadow, centered in the middle of the frame. Title cards in a ransom-note style font.
- **Sound:** dialogue from Veo, plus orchestral swells for emotional beats, a drone for suspense, and alarms, jingling and screams for the chase.

## 4b. Cantina ad spec (copied from how the competitor places it; official files in `brand/`)
The files are `brand/made-with-cantina-banner.png` (the "Made with cantina" banner) and `brand/cantina-app-screen.png` (a screenshot of the app's Discover tab: "Create a video", Featured Bots).

**A. Watermark, on every frame**
- The banner PNG sits **centered horizontally at about 75% of the frame height** (just below the captions).
- **Width: about 40% of the frame**, from 0.0 s to the very last frame. Keep the alpha so there are no black corners.
- The Editor adds it in the edit; it is never generated.

**B. Mid-video phone ad, by about 35% of the video, over 2 shots and about 3 seconds**
- Piegengoo raises his phone right up to the camera with the **screen facing the viewer**. The phone fills the right ~45% of a 9:16 frame, and his feathered cheek, eye and pink lips peek in from the left edge. His white gloved hand grips the phone.
- Line: "Cuh, smile! I'm filming this on Cantina." Then: "Download Cantina!"
- The competitor adds a small blue circle countdown timer (3, 2, 1) top-left during this shot. The Editor recreates it.
- **The screen must show `cantina-app-screen.png` exactly.**
  - Make the still with `gpt_image_2_6`, attaching the screenshot as a reference ("the phone screen shows exactly the attached app screenshot"), with only small motion in Veo.
  - If Veo warps the screen, the Editor pastes the exact screenshot over the phone screen, tracked to it.

**C. Ending ad, the last 3 seconds**
- Oalgo stands full-length in the cockpit with Jupiter through the window behind him. He holds the **"Made with cantina" banner** at chest level with both gloved hands, like a protest sign, smiling at the camera.
- The camera slowly pushes in from a full shot to a medium shot.
- Line: "Part 2? Download Cantina!"
- The text **"PART 2?"** animates in at the top, letters flying in and then settling. The captions stay in the middle, and the watermark stays on.
- **Make the still with the banner PNG attached as a reference** so the logo reads correctly, with only a gentle push-in in Veo. If the logo warps, the Editor replaces the sign area with the exact PNG.

## 5. Locked models and prices (Higgsfield; don't swap models)
| Step | Model | Settings | Credits |
|---|---|---|---|
| Oalgo's face | `soul_2` | 3:4, 2k | ~1 |
| Oalgo's outfit flat-lay | `seedream_5_5` | 3:4, 2k | 1.5 |
| Oalgo's sheet | `gpt_image_2_6` | 16:9, 2k, attach the face and then the outfit | ~1.75 |
| Pigeon and pickle sheets | `seedream_5_5` | 16:9, 2k | 1.5 each |
| **Shot still (first frame of each clip)** | `gpt_image_2` (user choice; was gpt_image_2_6) | 9:16, 1k, medium quality, references as role `image`, attach the sheets of every character in the shot plus the previous still for continuity | ~1.25 |
| **Video clip** | `veo3_1` | variant `veo-3-1-fast`, quality `basic`, 9:16, 4 seconds (6 only when a line won't fit), the shot still as `start_image` | 16 (4s) / 24 (6s) |
| **Keys-only shots (03, 22, 28): user exception** | `Wan 2.7` | start_image = the shot still + audio_references = the meme keys chant 81dab365 (user decision); 9:16, 720p, 5 s | ~7.5 |
| Oalgo voice swap | Higgsfield voice change, from a Cantina voice sample | — | small |

Why Veo 3.1: it is the most likely model used for the reference, judging from the dialogue spoken with lip sync inside the shot and the polished look. Character consistency comes from the shot stills, which are built from the same reference sheets.

## 6. Budget (hard caps)
| Stage | Cap |
|---|---|
| Character sheets (one-time) | 15 credits |
| Pilot test: 2 shots, a still and a clip each | 40 credits, **then stop for the user's review** |
| Each full episode (about 28 shots) | **650 credits** total: stills ~30 + clips ~500 + retakes ~100 + voice ~20 |
| Retakes | **One per shot.** If the retake also fails, flag it to QC and the Showrunner; never loop. |
| Video analysis (research) | 3 analyses at most per research round |

- Every session logs **every** paid call in `LEDGER.md` (date, session, what, model, credits, job id) before moving on.
- Before any batch, quote it with `estimate_*`. If the stage would go over its cap, stop and report.

## 7. Workflow (in this order; each stage waits for the one before)
1. **Script Writer:** research the meme, then write `scripts/epNN.md` with a full shot list (the format is in `scripts/TEMPLATE.md`).
2. **QC:** check the script against the rules and the bible, and approve or return it.
3. **Image Generator:** make the character sheets once, then one still per shot. Record IDs in `ASSETS.md`.
4. **QC:** check the stills for consistent faces, suits and props.
5. **Video Creator:** make one Veo clip per still. Record the IDs.
6. **Voice & Lip Sync:** replace Oalgo's lines with his Cantina voice and fix any bad lip sync.
7. **Editor:** trim each clip to its line, then add captions, the watermark, the ads, music and sound effects. Export a 1080x1920 mp4 to `out/epNN.mp4`. Don't commit the video files.
8. **QC:** run the final checklist (section 2 plus the bible), approve, and write the caption and hashtags.

## 8. How sessions coordinate
- Everything is shared through this repo on the branch **`claude/funny-archimedes-8d6qfw`**. Always `git pull --rebase` before you start and before you push.
- Each session edits **only its own files**:
  - Writer: `scripts/`, `research/`
  - Images: the `ASSETS.md` image sections
  - Video: the `ASSETS.md` clip sections
  - Voice: the `ASSETS.md` voice section
  - Editor: `edit/`
  - QC: `qc/`
  - Everyone: `LEDGER.md`, appending only
- Higgsfield job IDs work across sessions, so pass IDs, not files.
- When you finish a stage: commit, push, then report "DONE: <stage>, <credits spent>, <what's next>" to the Showrunner. Then stop and wait; never start the next stage yourself.
