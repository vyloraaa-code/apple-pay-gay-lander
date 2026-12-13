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

## SFX
Use **`../sfx/`** (our own, synthesized by `../make_sfx.py`, 0 credits): `alarm`, `whoosh`, `boom`, `hatch`, `rumble`, `shutter`, `beep`/`beep_go` (countdown), `keys_jingle`, `riser`.

The Epidemic Sound shortlist (alarm, key jingle, whoosh, hatch, launch, boom, shutter) is **on hold, nothing downloaded**. Their published terms don't clearly cover a paid brand-campaign post that is monetized per view; see `../AUDIO-PLAN.md`.

## The Keys' chant
`../../voice/keys_chant_meme.mp3` (Higgsfield audio 81dab365). **User decision, risk accepted** (BIBLE §3): the user was told it is a ripped meme sound with copyright/claim risk and chose it anyway. It is laid in by the Editor or baked into the Wan clips for Keys shots 03/22/28.
