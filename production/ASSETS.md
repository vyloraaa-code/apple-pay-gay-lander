# Approved assets (Higgsfield job IDs). Only approved IDs go here.

## Character sheets (Image Generator)
| Character | Picture | Model | Job ID | Status |
|---|---|---|---|---|
| Oalgo | #1 face | soul_2 | 3161ba07-dc3b-40a0-918b-396d4f8f9196 | REJECTED (off-model) |
| Oalgo | #2 outfit flat-lay | seedream_5_5 | c1c18c31-4d7b-4b97-954e-6c06cbb35fcf | APPROVED |
| Oalgo | #3 sheet v1 | gpt_image_2_6 | 9c5f5322-20e1-45a4-bb8f-f09ae6f8e295 | REJECTED (off-model) |
| Oalgo | face ref: user-supplied official Oalgo photo (upload) | — | ea7ff3c7-78d3-4360-a664-8834fa85f695 | REFERENCE |
| Oalgo | #3 sheet v2 (face ref ea7ff3c7 + outfit #2) | gpt_image_2_6 | 4963a161-86ee-42e6-ac57-2163e5d21bb3 | APPROVED, CURRENT (user 2026-12-13: "the previous one was fine"). Its patch is the master design. |
| Oalgo | **#3 sheet v3**: natural stocky build matching the reference video (refs ea7ff3c7 + outfit #2) | gpt_image_2_6 | 86fb4697-1440-492f-a22c-19fdacb382d4 | REJECTED by the user: keep v2 4963a161. Do not use. |
| Piegengoo | #4 sheet v1 (plump) | seedream_5_5 | e3ec1006-052f-4af5-8ed9-2590d827b436 | SUPERSEDED (user asked for athletic build) |
| Piegengoo | #4 sheet v2 (ref v1) | seedream_5_5 | a1c3a1d2-e28f-464c-bacc-32929ce94201 | REJECTED (build barely changed) |
| Piegengoo | **#4 sheet v3, athletic** | seedream_5_5 | 67b414c0-f830-4554-8602-49baeb7b6ee9 | APPROVED by user 2026-12-13 (the rear view shows a sliver of the eye). Patch is Saturn, off-master: fix it per shot |
| Commander Dill | #5 pickle sheet | seedream_5_5 | 8e75e0a6-84b5-4c40-9a3b-fd33e860a74d | SUPERSEDED: user replaced the pickle with the banana character |
| Banana character | ref: user-supplied banana bot image (upload) | — | 291db26a-63a7-428a-a213-865ceea359cd | REFERENCE |
| Banana character | **#5 sheet** (ref 291db26a) | seedream_5_5 | a3f85761-8d5e-42a1-8e84-a4e4833cde9a | APPROVED by user 2026-12-13 |
| Kid Oalgo | #7 flashback ref (refs 4963a161 + ea7ff3c7) | gpt_image_2_6 | 6a2e0439-de3c-471f-90ee-3386fdc69d20 | APPROVED by user 2026-12-13 |
| The Keys | #6 v1 antique keys | seedream_5_5 | 4683348d-33fa-44e8-bfb1-1e9fd175d268 | REJECTED (off-model) |
| The Keys | #6 v2, gold Oalgo-face keys | gpt_image_2_6 | 70a1ba6b-c990-4421-b148-010ef55d99c4 | SUPERSEDED: user said they were out of proportion |
| The Keys | **#6 v3**: slim antique brass skeleton keys with a tiny skin-toned Oalgo face in the round bow, white padded zero-G corridor, red alarms; matches the reference video (ref ea7ff3c7) | gpt_image_2_6 | a7758d46-28ee-4d38-b0c6-a375669a65b9 | CURRENT. Image Gen review: pass. Awaiting the user. |

> Patch rule for stills (user decision 2026-12-13): the sheets are NOT regenerated for the patch. Every shot-still prompt with a suit adds: "the round chest patch is the master JUPITER ONE patch: an orange disc with a small rocket, cream border, the words JUPITER ONE, no rings and no Saturn." This matters most for Piegengoo, whose sheet shows a Saturn.

> Still model (user decision 2026-12-13): `gpt_image_2` (GPT Image 2), 9:16, 1k, medium, about 1.25 cr, references with role `image`.

## Shot stills (Image Generator)
| Ep | Shot | Job ID | Status |
|---|---|---|---|
| 01 | 02 | 6813a52f-bf63-4ec2-8e36-e04bc3ad4424 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 05 | 7fe6a6ba-51c2-4bc4-b8b9-17482aa5f526 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 06 | 2bcd0251-d8b6-4067-9cad-3f08fb60a8fb | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 07 | a8ea8e2c-132a-4277-9692-a18d6f695611 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 08 | 590d82da-0b20-401b-93cd-5deaa8631b6d | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 09 | 8656b721-3df3-45c8-945c-f4e0511de102 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 10 | 2086cdc8-dde3-4565-aad1-04a38dc0ffad | CURRENT, gpt_image_2. Image Gen review: pass; app screen exact. Sent to QC and the Video Creator. |
| 01 | 11 | a510e458-3a63-4612-91b9-6174730fa3f2 | CURRENT, gpt_image_2. Image Gen review: pass; retake (was 73b2ba32, Saturn patch). The bottom edge of the phone touches the band.. Sent to QC and the Video Creator. |
| 01 | 12 | 4e30a62c-4baa-40c0-af9d-fa7f7325dd1f | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 13 | c9776b53-6c7a-43c3-b963-afa1d72b29ef | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 14 | 547487be-7048-482b-a580-b71ff68c6318 | CURRENT, gpt_image_2. Image Gen review: pass; retake (was a78a3ff0, real helmet); cardboard helmet now. Sent to QC and the Video Creator. |
| 01 | 15 | d42772fb-8bbb-41a0-8d6c-ab54ac3f603f | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 16 | 7a5df923-c65c-4936-8e01-e14a8444232f | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 17 | 9bd2173a-2b65-4c83-bb84-2bfb9c85902b | CURRENT, gpt_image_2. Image Gen review: pass; retake (was d18fcaa7, faces in band). Sent to QC and the Video Creator. |
| 01 | 18 | df039f15-b1ae-4c5e-af89-0ac1881d1ced | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 19 | bd191f88-ad81-4f81-bb9a-82e4d496d3a1 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 20 | 7eb3e9b7-575e-4bec-8adb-fb795010b89a | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 21 | c4f12fa5-c771-4419-9b8b-cd8600512b29 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 22 | 55234d90-1efd-44da-be56-4c97897b51a1 | CURRENT, gpt_image_2. Image Gen review: pass; retake (was 9c44902d, faces in band). Sent to QC and the Video Creator. |
| 01 | 23 | 8e3f591b-c9ec-4059-b55b-d439a4becf4d | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 24 | 52345d9b-9ed2-43c8-9010-baf5443b0602 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 25 | 6a726574-bce0-4dc3-91a4-2a63e2c8855b | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 26 | 9f0fedb3-c200-4d05-b6c0-7e65ba1a612c | CURRENT, gpt_image_2. Retake after QC fail (was fa525d1d, Saturn patch); rocket patch now. Pass. |
| 01 | 26 (REJECTED) | fa525d1d-eef4-47b0-b6a4-bbc8402f710e | QC fail: Saturn patch. Do not use. |
| 01 | 27a | 07ce0df2-bfd4-41b3-b5ae-8101addcdf5d | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 27b | fa906130-2b4f-4442-aa3d-770a58262984 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 28 | a76d3f39-6fe2-4133-a903-23e6bcd3f428 | CURRENT, gpt_image_2. Image Gen review: pass. Sent to QC and the Video Creator. |
| 01 | 29 | b2e945d4-7ca7-4e75-9e45-d2fbe1a3f91e | CURRENT, gpt_image_2. Image Gen review: pass; banner exact, above the band. Sent to QC and the Video Creator. |
| 01 | **03 (pilot FINAL v2, gpt_image_2, fast chase)** | 15558a86-779b-4c65-a36b-71f3cde65d11 | CURRENT. Keys v3 + ea7ff3c7. The swarm streaks at the lens with radial motion blur from floor level. All faces are above the band, which holds only the lead key's shaft and the floor. Pass. |
| 01 | **01 (pilot FINAL, gpt_image_2)** | 5338b6f4-2c35-48d1-8049-b2277f748e54 | CURRENT. Running with normal gravity; Oalgo 4963a161 + Keys v3 a7758d46. The watermark band holds only his boot and the floor. Pass. |
| 01 | 03 (pilot, gpt_image_2, posed: SUPERSEDED) | 6d8b98c1-4643-47ed-a23f-a5c26fbcf137 | User said it looked random and slow. All 5 key faces sit in the top 45% of the frame; the band holds only a blurred shaft and the floor. Pass. |
| 01 | 01 (pilot, gpt_image_2, floating: REJECTED) | 34507c44-d721-4283-bf2b-52c9c1bf25b1 | Rejected (gravity rule). (user switched stills to GPT Image 2). Refs: Oalgo 4963a161 + Keys v3 a7758d46. Pass: face and build match the sheet. |
| 01 | 03 (pilot, gpt_image_2, face in band: REJECTED) | ad481d26-eefc-4138-a8ab-3ac1136901ce | Rejected by QC.. Refs: Keys v3 a7758d46 + ea7ff3c7. Pass. Note: the lower-right key's face edges into the watermark band. |
| 01 | 01 (pilot v3, gpt_image_2_6, ALTERNATE) | 34b67a83-70c0-4490-bad8-1562b2f084c2 | Alternate. Refs: Oalgo sheet v2 4963a161 + Keys v3 a7758d46. Pass: matches the sheet. The watermark band holds only his knee and boot. |
| 01 | 01 (pilot v2, REJECTED) | 646703fc-02e2-4199-8482-8eeff202aa77 | Built from the rejected Oalgo v3 sheet. Do not use. |
| 01 | 03 (pilot v2, gpt_image_2_6, ALTERNATE) | 65f23710-6edc-4a1e-89a1-4204a4dc257f | Alternate. Refs: Keys v3 a7758d46 + ea7ff3c7. Pass, with a note: the blurred foreground key on the lower left reaches slightly into the watermark band. |
| 01 | 01 (pilot v1, SUPERSEDED) | 54bdb754-1907-4fb2-9c5d-6e62904557a2 | Image Gen review: pass. Refs: Oalgo sheet 4963a161 + Keys 70a1ba6b. Watermark band shows only his legs. |
| 01 | 03 (pilot v1, SUPERSEDED) | 30ec83cd-e82d-4e5b-928f-09df33b972d4 | Image Gen review: pass, with a note: the blurred foreground key on the left reaches slightly into the watermark band. Refs: Keys 70a1ba6b + Oalgo photo ea7ff3c7. |

## Video clips (Video Creator)
| Ep | Shot | Job ID | Length | Status |
|---|---|---|---|---|
| 01 | 24 (retake) | 2afcb2b0-c506-4123-b955-81955a279c7c | 4 s | veo3_1, start_image 52345d9b, prompt: line first, thrusters only after ~2 s. Video Creator check: Bex waves in the pod window, the pod drifts away over Jupiter (thrusters glow from frame 0, as in the still). Audio is loudest at 0–1.5 s and fades after (no late roar). QC PASS: "Enjoy Jupiter, bro." clean at 0.00–1.40, trim 0–2.0. USE THIS for shot 24. PENDING user review |
| 01 | 26 | 7c951112-0893-4439-a4a3-d86cea346d44 | 4 s | veo3_1 720x1280, start_image 9f0fedb3. Video Creator frame check: Piegengoo runs down the corridor shouting, phone in hand, rocket patch on model; the recorder isn't clearly in frame. QC PASS, trim ≤2.0. PENDING user review |
| 01 | 11 | 4714920f-dc55-4ff0-803d-f782616d0bec | 4 s | veo3_1 720x1280, start_image a510e458. Video Creator frame check: AD b: Piegengoo grins with the Cantina app phone steady beside his face. NOTE: the phone vanishes at ~3.5 s; trim ≤3.3 s. QC PASS, trim ≤2.0. PENDING user review |
| 01 | 14 | c97c4725-2300-494a-81ed-59d5e02f9ede | 4 s | veo3_1 720x1280, start_image 547487be. Video Creator frame check: Oalgo hugs the old helmet in front of the Jupiter window, crying (tears subtle at this size). NOTE: the helmet slips at ~3.5 s; trim ≤3.3 s. QC PASS, trim ≤3.4. PENDING user review |
| 01 | 17 | 313b98db-1b97-488d-8def-c75172dc3e74 | 4 s | veo3_1 720x1280, start_image 9bd2173a. Video Creator frame check: Slow push along the hull covered in keys, Jupiter below. On model, no dialogue. QC PASS, trim ≤2.0. PENDING user review |
| 01 | 22 | 86f96d48-109e-40e6-a6b9-f54ba3200338 | 4 s | veo3_1 720x1280, start_image 55234d90. Video Creator frame check: The door bursts open and the keys flood in at 0–1.8 s. NOTE: after ~2 s the keys fall to the floor and lie still (no swarm); trim ≤1.8 s. QC PASS, trim ≤1.8. PENDING user review |
| 01 | 02 | 8738a8db-969c-4543-9e51-e65abd0ecfd3 | 4 s | veo3_1 720x1280, start_image 6813a52f. Video Creator frame check: Piegengoo runs at the camera through the corridor, phone in hand; on model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 05 | 82d00ffb-c2ee-4ea9-85ee-cba0224d438b | 4 s | veo3_1 720x1280, start_image 7fe6a6ba. Video Creator frame check: Kid Oalgo on the roof at the telescope, looks up; silent. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 06 | 520cda83-1d11-495a-bdc7-76e958b4c46d | 4 s | veo3_1 720x1280, start_image 2bcd0251. Video Creator frame check: Three kids point and laugh, helmet raised; around 3.5 s the helmet comes down. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 07 | 4e11a2c4-24f2-4b64-be0a-59ad4611e69b | 4 s | veo3_1 720x1280, start_image a8ea8e2c. Video Creator frame check: Kid Oalgo wipes a tear, looks up at the sky. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 08 | c39b7ae0-1df3-46ee-b1c9-e487cbdbd900 | 4 s | veo3_1 720x1280, start_image 590d82da. Video Creator frame check: Oalgo walks forward on the gantry, Bex saluting behind. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 09 | ed7a895e-fbc4-445d-b144-82d39e9e9649 | 4 s | veo3_1 720x1280, start_image 8656b721. Video Creator frame check: Oalgo laughing through tears in the shaking cockpit. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 10 | 66849c59-9904-42b1-a758-944965aae7e4 | 4 s | veo3_1 720x1280, start_image 2086cdc8. Video Creator frame check: AD: Piegengoo holds the phone with the Cantina app screen steady to the lens; the screen stays readable throughout. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 12 | f4a635e6-e430-43fd-826a-3cd043a7f562 | 4 s | veo3_1 720x1280, start_image 4e30a62c. Video Creator frame check: Bex leaning back, hands behind head, Jupiter in the window. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 13 | b8bc82c3-d911-4429-a626-79ff03bbb629 | 4 s | veo3_1 720x1280, start_image c9776b53. Video Creator frame check: Ship glides over Jupiter, exterior; V.O. only. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 15 | b0e94146-bc90-4aa1-9819-8c5365365552 | 4 s | veo3_1 720x1280, start_image d42772fb. Video Creator frame check: Piegengoo and Oalgo from behind at the Jupiter window, hand on shoulder. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 16 | 71fac035-190d-43e9-884a-aabc5a246b15 | 4 s | veo3_1 720x1280, start_image 7a5df923. Video Creator frame check: Bex taps the red panel, then turns to camera. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 18 | ecb6d3a4-df91-45f2-ac48-cb7b4c68090d | 4 s | veo3_1 720x1280, start_image df039f15. Video Creator frame check: Bex at the crack, glowing key and Earth hologram at left. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 19 | 2c50e043-df0b-4f44-8e0b-59b67503530f | 4 s | veo3_1 720x1280, start_image bd191f88. Video Creator frame check: Bex close-up, slow sly smile. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 20 | 21caa4bf-ea62-48bd-8d5a-68e8c6f0b987 | 4 s | veo3_1 720x1280, start_image 7eb3e9b7. Video Creator frame check: Piegengoo films with the phone, Bex silhouette in the background. NOTE: the phone vanishes at ~3.5 s; trim before 3.3 s. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 21 | 5b212261-472e-42e8-b244-f3d3e4f4ec3e | 4 s | veo3_1 720x1280, start_image c4f12fa5. Video Creator frame check: Bex hauls the lever at the door. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 23 | 13c02567-0d84-4f99-977f-375de2d4843f | 4 s | veo3_1 720x1280, start_image 8e3f591b. Video Creator frame check: Oalgo jolts up in his bunk (base layer, not the suit, per the still) as keys pour in. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 24 | 60e3be51-7fdf-4943-bd0e-3718ed2a1feb | 4 s | veo3_1 720x1280, start_image 52345d9b. Video Creator frame check: Escape pod with Bex waving in the window, thrusters firing over Jupiter. QC PASS on the picture; AUDIO FIX: the line is garbled under the thrusters, so Voice makes a clean line and the Editor swaps it in. SUPERSEDED by the 2afcb2b0 retake |
| 01 | 25 | ce6a6f08-0810-4b1b-b04c-8a8c69cecdb2 | 4 s | veo3_1 720x1280, start_image 6a726574. Video Creator frame check: Oalgo runs down the corridor, keys behind. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 27a | 85e4396b-d6de-4276-b8ce-81faccc1eb53 | 4 s | veo3_1 720x1280, start_image 07ce0df2. Video Creator frame check: Oalgo pressed to the red recorder wall, breathing hard. On model. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 27b | f0923073-b771-48da-ac13-8333026a63eb | 4 s | veo3_1 720x1280, start_image fa906130. Video Creator frame check: Extreme close-up of Oalgo; hand to chin, reads more pensive than whispering into the recorder. QC to check the line. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 28 | 225e1e8d-b706-4351-ae05-b04d153eca28 | 4 s | veo3_1 720x1280, start_image a76d3f39. Video Creator frame check: Key face lunges at the lens, then a glitch at ~1.0–2.0 s. WARNING: after ~2.3 s it turns into one giant egg-shaped Oalgo head with glowing eyes (off-model); trim at the end of the glitch, ~2.0 s. QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 29 | 9e8441b3-565e-451e-998f-b7b8fbebd3ff | 4 s | veo3_1 720x1280, start_image b2e945d4. Video Creator frame check: ENDING AD: Oalgo holds the Made with Cantina banner and smiles, Jupiter behind. WARNING: at ~3.5 s the banner vanishes and a NASA logo appears on his chest; trim before ~3.3 s (no real brands). QC PASS, trims in qc/ep01-clips.md. PENDING user review |
| 01 | 01 (pilot) | c92532ae-0379-41a6-a363-66c8cabfc0b1 | 4 s | SUPERSEDED 2026-12-13: off-model after the user's Oalgo v3 / Keys v3 redesign; new stills 646703fc (01) and 65f23710 (03). Re-render on hold |
| 01 | 03 (pilot) | 594a7e0f-3bfd-4801-b162-c2dbe78994e4 | 5 s | SUPERSEDED 2026-12-13: off-model after the user's Oalgo v3 / Keys v3 redesign; new stills 646703fc (01) and 65f23710 (03). Re-render on hold |
| 01 | 01 (pilot v3, Veo) | 845e9b67-3249-481e-9437-da0a29271ac7 | 4 s | veo3_1 720x1280, start_image 5338b6f4 (resubmit). Video Creator check: Oalgo on model (bald, round face, JUPITER ONE orange patch, grey chest box, white suit), running at the camera through the red-beacon corridor with brass keys flying around him, mouth open shouting. No burned-in text. Corridor reads pale white (the Editor's red grade, as with 03). QC PASS: "help the keys are chasing me" at 0.00–1.94 s, shout starts at 0.00, lip sync OK. Trim IN 0.00, OUT 2.70 (or 2.0 to end on "me!"). PENDING user review |
| 01 | 01 (pilot v3, Veo, stuck original) | c3e7f13e-08d7-4abc-984e-22b0f4019c67 | 4 s | Completed ~30 min late. OFF-MODEL: different suit (blue stripes, mission patches, no JUPITER ONE patch), dark corridor. DO NOT USE |
| 01 | 03 (pilot v3, Veo) | d5ba14d9-60c0-4bfe-9969-ab49ac6e1d0e | 4 s | veo3_1 720x1280, start_image 6d8b98c1, no words (the Editor lays in the meme chant). Video Creator check: brass Oalgo-face keys on model and screaming at 0–1.3 s; the blurred foreground key shaft crosses the lower-middle band at 0–1.5 s (as in the still QC passed); the keys swing away mid-clip and come back at ~3.5 s. QC PASS: no speech (one whoosh/scream at 1.5–2.3 s, outside the trim), faces above the band at 0–1.3 s. Trim 0.0–1.3 s, max ~1.4 s (later the centre key swings and shows a faceless back). SUPERSEDED by 1c072b87 (user: random and slow) |
| 01 | 03 (pilot v3 rework, Veo) | 1c072b87-8f69-49df-847f-f0b93891bcbb | 4 s | veo3_1 720x1280, start_image 15558a86. Video Creator check: camera locked off with no shake ✅; keys streaming at the lens nonstop for the full 4 s ✅. BUT the sharp screaming near-key is only in about the first 0.3 s; after that the keys are small, their faces hard to read, and the corridor turns flat white with the red alarm reduced to small beacons. QC PASS: readable face at 0–0.33 s, a lens-hit scream at 0.4–0.55 s, small faces at 0.8–1.4 s; no speech. Trim 0.0–1.5 s. The Editor fixes the flat white look with a red strobe, vignette and contrast. PENDING user review |

## Voice (Voice & Lip Sync)
| Item | ID | Notes |
|---|---|---|
| Oalgo voice — CONFIRMED official by user | `73867e00-f8d4-42b8-a998-a9d8e06b1298` (element) | "Oalgo clean". Use for all Oalgo lines. |
| Piegengoo voice — cloned from Cantina pigeongoo intro (user-approved) | `cf73807a-0687-44a2-a189-11a7a14a38fb` (element) | Source upload media f4b686f3 (vocals stem, 12.6 s). Clone cost 40 cr. |
| Keys voice — meme sound, NO clone (user decision) | `production/voice/keys_chant_meme.mp3`; Higgsfield audio media `81dab365-45e5-40db-9007-28d6a9b73100` | "KIES KIES KIES, O ALGO O ALGO" SFX (YTSFX), 4.8 s. USER: use this meme sound, NOT a generated chant. Feed it to the video model as audio_references where the model supports it. 0 credits. |
| EP01 s01 Oalgo line (voice-changed) | job `67af44d9-6078-41f8-a81b-c02fa0540022` → `production/voice/ep01_s01_oalgo_vc.wav` | "Help! The keys are chasing me!" from Editor stem ep01_s01_c92532ae_0-3s_norm.wav; 3.0 s, timing kept. 1 cr. SUPERSEDED by the 845e9b67 version below. |
| EP01 s01 Oalgo line, clip 845e9b67 (CURRENT) | job `ba5af3df-0cdf-4f5b-9bfa-c52e6f05b3d3` → `production/voice/ep01_s01_845e9b67_oalgo_vc.wav` | "Help! The keys are chasing me!", exactly 3.0 s, drop in at offset 0. 1 cr. |
| EP01 s05 V.O. (adult Oalgo) | job `ce742d94` → `production/voice/ep01_s05_oalgo_vo.wav` | "I was nine. I picked a planet." 2.20 s, trimmed, -16 LUFS. 0.15 cr. |
| EP01 s07 V.O. (adult Oalgo) | job `4418bea3` → `production/voice/ep01_s07_oalgo_vo.wav` | "They laughed. I kept looking up." 2.20 s, trimmed, -16 LUFS. 0.15 cr. |
| EP01 s13 V.O. (Piegengoo) | job `7379228d` → `production/voice/ep01_s13_piegengoo_vo.wav` | "Cuh that's Jupiter. That's REALLY Jupiter." Replaces the Veo line (which dropped "Cuh"). -16 LUFS. 0.15 cr. |
| EP01 s09 Oalgo line, clip ed7a895e | job `34d4796a` → `production/voice/ep01_s09_ed7a895e_oalgo_vc.wav` | "Told y'all I'd make it." 3.85 s, same timing as Editor stem (0.00-3.85s). 1 cr. |
| EP01 s14 Oalgo line, clip c97c4725 | job `89ebfb4b` → `production/voice/ep01_s14_c97c4725_oalgo_vc.wav` | "Mama. Your telescope kid made it." 3.45 s, same timing as Editor stem (0.00-3.45s). 1 cr. |
| EP01 s23 Oalgo line, clip 13c02567 | job `721d65fe` → `production/voice/ep01_s23_13c02567_oalgo_vc.wav` | "Bex what did you DO?!" 3.35 s, same timing as Editor stem (0.00-3.35s). 1 cr. |
| EP01 s25 Oalgo line, clip ce6a6f08 | job `7fea45dc` → `production/voice/ep01_s25_ce6a6f08_oalgo_vc.wav` | "Piegengoo RUN!" 1.59 s, same timing as Editor stem (0.00-1.59s). 1 cr. |
| EP01 s27a Oalgo line, clip 85e4396b | job `e1045cef` → `production/voice/ep01_s27a_85e4396b_oalgo_vc.wav` | "If anyone finds this black box" 2.41 s, same timing as Editor stem (0.00-2.41s). 1 cr. |
| EP01 s27b Oalgo line, clip f0923073 | job `10973478` → `production/voice/ep01_s27b_f0923073_oalgo_vc.wav` | "It was Bex." 1.7 s, same timing as Editor stem (0.20-1.90s). 1 cr. |
| EP01 s29 Oalgo line, clip 9e8441b3 | job `e25d79cc` → `production/voice/ep01_s29_9e8441b3_oalgo_vc.wav` | "Part 2? Download Cantina!" 3.25 s, same timing as Editor stem (0.00-3.25s). 1 cr. |
| EP01 s02 Piegengoo line, clip 8738a8db | job `a1819bdd` → `production/voice/ep01_s02_8738a8db_piegengoo_vc.wav` | "Cuh who opened the door?!" 1.95 s, same timing as Editor stem (0.00-1.95s). 1 cr. |
| EP01 s10 Piegengoo line, clip 66849c59 | job `83098e59` → `production/voice/ep01_s10_66849c59_piegengoo_vc.wav` | "Cuh smile! I'm filming this on Cantina." 3.69 s, same timing as Editor stem (0.08-3.77s). 1 cr. |
| EP01 s11 Piegengoo line, clip 4714920f | job `eb1a8506` → `production/voice/ep01_s11_4714920f_piegengoo_vc.wav` | "Download Cantina!" 2.0 s, same timing as Editor stem (0.00-2.00s). 1 cr. |
| EP01 s15 Piegengoo line, clip b0e94146 | job `730454db` → `production/voice/ep01_s15_b0e94146_piegengoo_vc.wav` | "Cuh I'm proud of you fr." 1.85 s, same timing as Editor stem (0.26-2.11s). 1 cr. |
| EP01 s20 Piegengoo line, clip 21caa4bf | job `a902fb2e` → `production/voice/ep01_s20_21caa4bf_piegengoo_vc.wav` | "Cuh Bex? What you doing?!" 2.67 s, same timing as Editor stem (0.00-2.67s). 1 cr. |
| EP01 s26 Piegengoo line, clip 7c951112 | job `8505254a` → `production/voice/ep01_s26_7c951112_piegengoo_vc.wav` | "Cuh keep the black box recording!" 2.05 s, offset 0. 1 cr. |
| Bex voice | pending | USER: no ready-made preset; the user will supply a voice sample. |

## Brand assets (Image Generator)
| Item | Source file | Higgsfield media ID |
|---|---|---|
| "Made with Cantina" banner | brand/made-with-cantina-banner.png | e7472e3a-cc95-4ebb-8c66-807434a36d22 |
| Cantina app screen | brand/cantina-app-screen.png | 15c53782-f164-40da-b8ea-d8a65d8380e9 |
