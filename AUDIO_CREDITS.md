# Audio Credits & Licensing

All music and sound effects are embedded offline as Base64-encoded MP3 streams inside `index.html` (and `src/embedded_audio.js`), with automatic Web Audio API synthesis fallback if needed. Every source recording is Public Domain or Creative Commons Zero (CC0 1.0), making them fully compatible with GPL-3.0 distribution and offline redistribution.

## Embedded Tracks

1. **Background Music (`bgm`) — *El Noi de la Mare***
   - Classical acoustic guitar performance (Catalan traditional lullaby arranged for classical guitar).
   - Source License: **Public Domain**
   - Processing: Gentle loudness normalization (`-19 LUFS`), soft fade-in/fade-out, warm room character at constant low volume (`0.14`) so it never masks screen readers.

2. **Board & Tabletop Sound Effects (`diceRoll`, `pieceStep`, `bounce`, `ladderClimb`, `snakeSlide`, `gameStart`, `uiConfirm`, `uiError`)**
   - Derived from **Kenney** (*Impact Sounds*, *Interface Sounds*, *Boardgame / Casino Pack* — `diceThrow2`, `impactWood_*`, `cardSlide5`, `cardShove1`, `footstep_carpet_002`, `bookPlace1`, `chipLay2`).
   - Source License: **CC0 1.0 Universal (Public Domain Dedication)** — https://kenney.nl/assets
   - Processing: Filtered, trimmed, and layered via FFmpeg into realistic wooden dice-in-felt-tray taps, ascending wooden ladder rungs, subtle parchment/wood slide cues, and soft tactile confirmations.

3. **Celebration Chimes & Applause (`ladderClimb` accent, `gameStart` chime, `winFanfare`)**
   - Acoustic chime (`Chime_OER`) and salon applause (`Applause-2`) layered softly with wood resonance.
   - Source License: **CC0 1.0 / Public Domain**
