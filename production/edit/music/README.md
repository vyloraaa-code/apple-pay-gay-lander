# Music library (ours: generated on Higgsfield, reusable in every episode)

Generated 2026-12-13 with `elevenlabs_music_v2_5`, instrumental, 23.26 credits total (logged in `../../LEDGER.md`).
No copyrighted music.

| File | Length | Use (bible §4) | Peak / mean | Job ID |
|---|---|---|---|---|
| `chase.mp3` | 30 s | Cold open chase + the loop back to it at the end | -1.2 / -18.4 dB | 8a64a83d-d8ef-4003-bb4d-6b6f8edf74a0 |
| `swell.mp3` | 30 s | Emotional beat (Jupiter view, the tear) | -1.2 / -22.3 dB | 352185e5-5806-47ab-808c-4242a52c4d5b |
| `drone.mp3` | 60 s | Suspense (the forbidden-rule tease, 3 AM) | -3.9 / -17.0 dB | 461d1a81-6550-4046-8f99-94529c9419ea |
| `flashback.mp3` | 30 s | "X DAYS EARLIER" setup and the triumph | -1.3 / -19.5 dB | c0b91d14-76a2-4a66-b99a-02b4ba5522bc |
| `sting.mp3` | 10 s | Twist / betrayal hit | -1.2 / -17.2 dB | 36ec8d62-f23a-425b-9c46-cbd8626f1328 |

Usage in `epNN.json` (paths are relative to `production/edit/`):
```jsonc
"music": [
  { "path": "music/chase.mp3",     "start": 0.0,  "end": 6.5,  "volume": 0.18 },
  { "path": "music/flashback.mp3", "start": 6.5,  "end": 24.0, "volume": 0.15 },
  { "path": "music/sting.mp3",     "start": 61.0, "end": 66.0, "volume": 0.5, "duck": false, "fade": 0.1 }
]
```
The beds duck under dialogue automatically. Cues shorter than their slot loop. Use `offset` to start partway into a cue.

## SFX shortlist (Epidemic Sound via Higgsfield; licensed)
**Not downloaded yet.** A download is licensed for one track in one video, so they are fetched with `download_sound_effect` when each episode is assembled, never reused across videos.

| Need | Title | ID |
|---|---|---|
| Alarm (chase) | Scifi, Alarm, Spaceship, Alert Beeps, Loop (4 s) | epidemic_sound:9890a387-ee80-4347-9e46-9e4290b84d12 |
| Alarm, long | Scifi, Alarm, Red Alert, Distorted Digital Beep (39 s) | epidemic_sound:281df7af-9ab9-46aa-a442-53034d4d1fee |
| Key jingle | Objects, Keys, Jingle, In The Air (11 s) | epidemic_sound:62506303-e4e5-4f41-aa7d-9ceddeea0980 |
| Key jingle, hand | Objects, Keys, Jingle, Hand (9 s) | epidemic_sound:7a867d2b-edc3-4a96-a5ca-0d4cfeb9e88e |
| Whoosh (title cards, cuts) | Designed, Whoosh, Transition, Riser, Fast, Short… (4 s) | epidemic_sound:c36576a8-64a0-4596-bca2-24986e848295 |
| Hatch open | Doors, Hitech, Air Sealed, Lab Door, Spaceship, Hatchway 01 (6 s) | epidemic_sound:ff36d632-0bf0-4926-8b42-93bcd65e31ed |
| Launch rumble | Aircraft, Rocket, Space Shuttle, Launch, Take Off, Interior (69 s) | epidemic_sound:857f59f5-d676-438d-9f3c-6fe97b0875f9 |
| Twist boom | Designed, Boom, Impact, Dark, Cinematic, Low Hit (4 s) | epidemic_sound:d106e784-e06e-4673-ae48-a36e145a715d |
| Phone-ad shutter | Communications, Camera, Cell Phone, Take Photos, Quick Shutter Clicks (2 s) | epidemic_sound:6c14f9b0-fc31-4527-aa70-7c65fd5417f1 |

The Keys' only sound is `../../voice/keys_chant_meme.mp3` (per the bible). The generated key scream and whisper from the original plan were dropped, since the Keys have no voice.
