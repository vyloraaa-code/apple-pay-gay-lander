# Approved assets (Higgsfield job IDs). Only approved IDs go here.

## Character sheets (Image Generator)
| Character | Picture | Model | Job ID | Status |
|---|---|---|---|---|
| Oalgo | #1 face | soul_2 | 3161ba07-dc3b-40a0-918b-396d4f8f9196 | REJECTED (off-model) |
| Oalgo | #2 outfit flat-lay | seedream_5_5 | c1c18c31-4d7b-4b97-954e-6c06cbb35fcf | APPROVED |
| Oalgo | #3 sheet v1 | gpt_image_2_6 | 9c5f5322-20e1-45a4-bb8f-f09ae6f8e295 | REJECTED (off-model) |
| Oalgo | face ref: user-supplied official Oalgo photo (upload) | — | ea7ff3c7-78d3-4360-a664-8834fa85f695 | REFERENCE |
| Oalgo | #3 sheet v2 (face ref ea7ff3c7 + outfit #2) | gpt_image_2_6 | 4963a161-86ee-42e6-ac57-2163e5d21bb3 | SUPERSEDED: user said he looked too fat in the pilot. Its patch design is still the master. |
| Oalgo | **#3 sheet v3**: natural stocky build matching the reference video (refs ea7ff3c7 + outfit #2) | gpt_image_2_6 | 86fb4697-1440-492f-a22c-19fdacb382d4 | CURRENT. Image Gen review: pass. Awaiting the user. |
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

## Shot stills (Image Generator)
| Ep | Shot | Job ID | Status |
|---|---|---|---|
| 01 | **01 (pilot v2)** | 646703fc-02e2-4199-8482-8eeff202aa77 | CURRENT. Refs: Oalgo v3 86fb4697 + Keys v3 a7758d46. Pass. The watermark band holds only his leg. |
| 01 | **03 (pilot v2)** | 65f23710-6edc-4a1e-89a1-4204a4dc257f | CURRENT. Refs: Keys v3 a7758d46 + ea7ff3c7. Pass, with a note: the blurred foreground key on the lower left reaches slightly into the watermark band. |
| 01 | 01 (pilot v1, SUPERSEDED) | 54bdb754-1907-4fb2-9c5d-6e62904557a2 | Image Gen review: pass. Refs: Oalgo sheet 4963a161 + Keys 70a1ba6b. Watermark band shows only his legs. |
| 01 | 03 (pilot v1, SUPERSEDED) | 30ec83cd-e82d-4e5b-928f-09df33b972d4 | Image Gen review: pass, with a note: the blurred foreground key on the left reaches slightly into the watermark band. Refs: Keys 70a1ba6b + Oalgo photo ea7ff3c7. |

## Video clips (Video Creator)
| Ep | Shot | Job ID | Length | Status |
|---|---|---|---|---|
| 01 | 01 (pilot) | c92532ae-0379-41a6-a363-66c8cabfc0b1 | 4 s | Made with Veo from still 54bdb754. Video Creator check: Oalgo on model, suit and patch OK, no burned-in text. The keys swarm thins out in the last ~1.5 s. Dialogue not checked by ear; QC to confirm the line and the lip sync. PENDING QC and user review |
| 01 | 03 (pilot) | 594a7e0f-3bfd-4801-b162-c2dbe78994e4 | 5 s | wan2_7 720p 9:16 (output 718x1282, so the Editor scales it). start_image 30ec83cd + audio_references 81dab365 (meme chant, user decision). Video Creator check: keys on model (gold, Oalgo faces), the blurred foreground key exits up and left by ~1 s, the lower-middle band is clear after that, no burned-in text, audio present (mean -24.6 dB). QC PASS 2026-12-13: chant in sync, no other voices, keys on model; the foreground key clears the banner at ~1.5 s; trim 0.15–1.95 s. PENDING user review |

## Voice (Voice & Lip Sync)
| Item | ID | Notes |
|---|---|---|
| Oalgo voice — CONFIRMED official by user | `73867e00-f8d4-42b8-a998-a9d8e06b1298` (element) | "Oalgo clean". Use for all Oalgo lines. |
| Piegengoo voice — cloned from Cantina pigeongoo intro (user-approved) | `cf73807a-0687-44a2-a189-11a7a14a38fb` (element) | Source upload media f4b686f3 (vocals stem, 12.6 s). Clone cost 40 cr. |
| Keys voice — meme sound, NO clone (user decision) | `production/voice/keys_chant_meme.mp3`; Higgsfield audio media `81dab365-45e5-40db-9007-28d6a9b73100` | "KIES KIES KIES, O ALGO O ALGO" SFX (YTSFX), 4.8 s. USER: use this meme sound, NOT a generated chant. Feed it to the video model as audio_references where the model supports it. 0 credits. |

## Brand assets (Image Generator)
| Item | Source file | Higgsfield media ID |
|---|---|---|
| "Made with Cantina" banner | brand/made-with-cantina-banner.png | e7472e3a-cc95-4ebb-8c66-807434a36d22 |
| Cantina app screen | brand/cantina-app-screen.png | 15c53782-f164-40da-b8ea-d8a65d8380e9 |
