# Veo prompting notes (Video Creator)

Owner: Video Creator session. Follows `../BIBLE.md` §5–§8. Setup check on 2026-12-13 cost 0 credits.

## Locked settings (checked against `models_explore get veo3_1`)
| Param | Value | Notes |
|---|---|---|
| model | `veo3_1` | model has native audio and in-shot lip sync |
| variant | `veo-3-1-fast` | (`veo-3-1-preview` exists; don't use it) |
| quality | `basic` | (`high`/`ultra` exist; don't use them) |
| aspect_ratio | `9:16` | |
| duration | `4` (default for us) / `6` only when the line won't fit | the model also offers 8 and **defaults to 8**, so always pass the duration explicitly |
| medias | `[{value: <approved still job ID>, role: "start_image"}]` | the only role Veo takes is `start_image`, so the still carries every character's identity |
| count | 1 | |

**Quote (free `estimate_video_cost`, 2026-12-13): 16 credits per 4 s clip.** The bible lists 24 for 6 s; I'll re-quote before the first 6 s clip.
Budget per episode: ~28 clips × 16 = ~448, plus a few 6 s clips (+8 each), plus up to one retake per shot. That has to stay inside the ~500 clips + ~100 retakes slice of the 650 cap. I quote the whole batch first and stop if it would go over.

## Prompt recipe (one prompt per shot, in this order)
1. **Anchor line (keeps characters on model).** "Continue exactly from the start frame. Keep every character's face, head, colours and JUPITER ONE suit identical to the first frame; do not redesign, add or remove characters."
2. **Camera.** One simple move only: slow push-in, slight handheld drift, static, or a quick whip only for chase shots. No cuts inside a clip (one line per shot).
3. **Action.** One or two physical beats that fit 4 s: who moves, how, and where they look. Name characters by what they look like as well as by name ("the bald heavyset astronaut Oalgo", "the pigeon-headed astronaut with pink lips", "the pickle-headed astronaut"), because Veo doesn't see the sheets, only the still.
4. **Dialogue.** `<Speaker description> says, in a <voice description>: "<exact line from the script>"`. One speaker per clip whenever possible. The others are told to stay silent ("the others stay silent, mouths closed") so the lip sync lands on the right face.
5. **Ambience and SFX** from the script's Sound column (alarm, hum, key jingling, radio crackle).
6. **Closing line, always:** "No subtitles, no on-screen text, no captions, no music, no watermark." (The editor adds the captions, watermark and music.)

Keep each prompt about 60–110 words. Long prompts make Veo drift from the start frame.

## Voice descriptions (constant every time)
| Character | Voice line used in prompts |
|---|---|
| Oalgo | "a warm, deep, slightly breathy adult man's voice, emotional and earnest, American accent". His voice gets swapped to the Cantina voice in post, so here we only need clean lip sync and a believable delivery. |
| Piegengoo | "a nervous, fast, slightly high-pitched adult man's voice, American slang" (lines begin "cuh"). Lips: "his glossy pink human lips move with the words; the beak stays still". |
| Commander Dill | "a smooth, smug, fake-friendly adult man's voice, drawn out" (lines end "bro"). Lips: "his thin green lips move". |
| Houston | "a calm, ominous man's voice through radio static". Off screen: "no one on screen speaks". |
| The Keys | no words except "turn me…" as "tiny overlapping metallic whispers"; otherwise "jingling and tiny screams". |

## Keeping characters on model
- **The start image is the reference.** Clips are only made from stills QC has approved (ID in `ASSETS.md`). No text-to-video.
- Say nothing that contradicts the still: no new outfits, props, lighting or locations. Props must already be in the frame (for example the Cantina phone in the ad shot).
- Small motion = less drift. Avoid turning heads 180°, walking out of frame or anything that hides the face first.
- Describe the hybrids' anatomy in one short phrase every time (pigeon head + pink human lips; pickle head + green skin; bald heavyset man) so Veo doesn't "humanise" them halfway through.
- Ad shot and ending shot: "holds the phone screen steady toward camera, screen facing the lens, the app screen stays sharp and unchanged".

## Example (made-up line, not from a script)
> Continue exactly from the start frame; keep every character's face, colours and JUPITER ONE suit identical. Slow push-in on the pigeon-headed astronaut Piegengoo as he grips his phone and leans toward camera, eyes darting. Piegengoo says, in a nervous, fast, slightly high-pitched man's voice: "Cuh, why are the keys screaming?" His glossy pink human lips move with the words; his beak stays still. The others stay silent. Red alarm light pulses, distant metallic jingling, ship hum. No subtitles, no on-screen text, no captions, no music, no watermark.

## Movie look and pacing to match the reference (user direction, 2026-12-13)
The user wants every clip to look like a movie, with the same look, structure and pacing as the @piegengooclips reference (`../research/competitor-breakdown-piegengoo-part1.md`). Per bible §1 we copy the **format** only, never their shots or story beats. The Script Writer sets the beat order; the Editor sets the final cut. The Video Creator's job is to make every clip cut together that way.

**Pacing in the clips (the reference averages 1.84 s per shot, longest 5.2 s):**
- **The line starts at once.** Put "immediately" in the prompt: "Right away, within the first half second, he says…". The Editor keeps about 1.5–2.5 s per clip, so a slow start wastes the clip.
- **One line per clip, short and punchy,** with the reaction (a gasp, a tear, a glare) right after it, so the Editor can cut on it.
- **Peak energy from frame one:** the action is already happening, with no slow build-up or settling in.

**Movie look in every prompt (added to the anchor line):**
"Cinematic live-action film shot, anamorphic lens, shallow depth of field, motivated practical lighting, subtle film grain, natural colour grade, real-time motion (no slow motion unless asked)."

**Camera language by beat (matches the reference's style; the actual shots are ours):**
| Beat | Camera and light |
|---|---|
| Hook / chase | Low handheld tracking shot, fast and shaky, red strobe alarm light, haze |
| Flashback ("X YEARS EARLIER") | Static or gentle dolly, warm soft window light, slightly faded nostalgic grade |
| Triumph / announcement | Low-angle hero shot, slow push-in, bright stage light, flash photography |
| Ad shot | Steady medium close-up, the phone held to camera, screen sharp and readable |
| Emotional beat | Slow push-in to a close-up, soft backlight, a single tear catching the light |
| Rule / suspense | Locked-off wide or over the shoulder, dark blue night light, long shadows |
| Twist / betrayal | Slow Dutch-angle push-in, hard side light, the face half in shadow |
| Back to the chase + ending ad | Same handheld chase look as the hook; ending: steady close-up, sign held up to the lens |

**Same look across shots:** I keep the colour words and light direction the same for every shot in a scene, so the cuts feel like one film and not 28 separate clips.

## Lessons from the pilot (2026-12-13)
- **No "shaky/handheld"** unless the script asks for it. Veo follows it literally, which made shot 03 v1 look random. Prefer "steady fast tracking" or "locked-off".
- **Soften "screams/panicked" to "shouts urgently"** for dialogue lines. Shot 01 with "screams" stalled twice (~30 min) on Higgsfield; the cause is unconfirmed, and the stalled job was still charged.
- **Stuck job over 10 min → report before resubmitting.** A stalled job can finish later, be charged, and come out off-model.
- **Frame 0 isn't guaranteed to match the still** (c3e7f13e drifted to a different suit), so check every clip's first frames against the still.
- **Veo outputs look pale/white in the white corridor;** the Editor adds the red alarm grade.
- **Typical render ≈ 1 min** for a 4 s veo-3-1-fast clip.

## QC per clip (before logging it as approved)
Right person's lips move · the line is said word for word and finishes inside the clip · faces and suit match the still · no text or subtitles burned in · no music. If it fails, I do **one** retake (with a tightened prompt, same still). If the retake also fails, I flag it to QC and the Showrunner and don't loop.

## Logging
Every paid call → a row appended to `../LEDGER.md` straight away (date, Video Creator, clips, shot, veo3_1, credits, job ID). Approved clips → the clip section of `../ASSETS.md` only.
