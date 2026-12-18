# Cantina handoff — make EP01 in Cantina (for a local Claude session with Chrome)

This file is for a Claude Code session running on the user's own computer, where
Claude in Chrome can use the user's signed-in cantina.com.

## Source
Workflow from the AffiliateNetwork tutorial "TUTORIAL FOR JUPITER INCIDENT CAMPAIGN | AFFILIATE NETWORK | AFNW | CANTINA AI"
(youtu.be/Ax5XMNoct8U), read via video analysis:

1. A structured prompt (not a plain script — plain scripts give low-quality, buggy videos).
2. Cantina: **+ (Create) → Video → change "Auto" to "Viral Video"** (the "cinematic drama" option),
   **length 45s**, **style "iPhone Camera"**. Don't change voice or aspect ratio.
3. Paste the prompt, then **replace every character name with its bot tag** by typing `@` and
   picking the bot from the popup, so it becomes a bot chip (plain text names do not load the bot).
   Tutorial bots: `@Oalgo`, `@Sananabex`, `@peigengoo`, `@Pigeon shawty`
   (the user also gave `@oalgoo` and `@sanana.bex` — use whatever the @ popup offers).
4. Press the blue up-arrow to generate. Takes a few minutes. Download the result.
5. Edit (CapCut-style): cut weak/long clips, add music that matches the story,
   **"Made with Cantina" watermark on every frame (required or the post is rejected)**,
   a **middle CTA** and a **final CTA** ("If you want to make videos like that, download Cantina app"),
   export in high quality.

Brand assets for the edit: `production/brand/made-with-cantina-banner.png`,
`production/brand/cantina-app-screen.png`. Editor scripts: `production/edit/`.

## Prompt (tutorial format; lines marked in chat as verbatim came from the tutorial's on-screen text)

```
Create a cinematic, funny, and emotional 3D animated short film titled "THE JUPITER INCIDENT" featuring three main characters: Oalgo, Sananabex, and peigengoo. Maintain the exact appearance and identity of all three characters throughout the entire video.

SCENE 1: THE CLASSROOM (25 YEARS AGO)
Show Oalgo, Sananabex, and peigengoo as SMALL CHILDREN sitting in a school classroom. IMPORTANT: All three characters must appear SMALL, child-sized, and noticeably shorter than their adult versions. A teacher, Pigeon shawty, stands in front of the class. Little Oalgo proudly holds up his drawing of a rocket flying to Jupiter: "I'm gonna be the captain of a rocket to Jupiter!" Little Sananabex laughs: "You can't even fit in a rocket, homie!" and rips the drawing in half. Little peigengoo stands up for him: "Cuh leave him alone!" Pigeon shawty kneels beside Oalgo: "Never stop dreaming, big guy."

SCENE 2: 25 YEARS LATER
Adult Oalgo, Sananabex and peigengoo stand in white astronaut suits at a space center. A voice announces: "The captain of Jupiter One is… Oalgo!" peigengoo cheers. Sananabex clenches his fist, jealous: "I trained 20 years for that seat!"

SCENE 3: LIFTOFF
Inside the cockpit, peigengoo holds his phone up, filming: "Smile, I'm filming this on Cantina!" The rocket launches into space.

SCENE 4: JUPITER
Oalgo looks at Jupiter from the ship's window with tears in his eyes and says: "Teacher, I made it, homie." peigengoo puts a hand on his shoulder.

SCENE 5: THE BETRAYAL
At night, Sananabex sneaks to a big locked hatch holding a brass key with a tiny screaming face: "If I can't be captain, nobody will, homie." He turns the key. The hatch bursts open and a swarm of screaming brass keys pours into the ship. Oalgo and peigengoo run as the keys chase them: "Help! The keys are chasing me!"

Use cinematic camera angles, smooth transitions, detailed environments, and consistent lighting.
Do not add narration, subtitles, random dialogue, or extra characters speaking.
Make the final scene emotional and memorable, balancing comedy, friendship, and the satisfaction of achieving a childhood dream.
```

Note: the tutorial never scrolls its full script on screen (it's in the YouTube description/comments).
Only the intro, the start of Scene 1, the "teacher i made it homie" line and the three closing rules
are verbatim; the rest rebuilds the same story. Pigeon shawty as the teacher is a guess.
If the user pastes the real script, use it instead.
