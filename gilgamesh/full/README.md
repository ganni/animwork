# Gilgamesh — The full story: source

21 scenes, 2:44, 1920x1080 at 60 fps. Eleven episodes are drawn by this code; the other scenes reuse clips from "Gilgamesh — Intro".

## Files
- `engine.js`, `figures.js`: drawing tools and the clay figures
- `scenes.js`, `scenes2.js`: the eleven episodes and the rolling strip
- `gl.js`: relief lighting (WebGL2); `page.html` loads everything
- `shot.mjs`, `check.sh`, `sheet.sh`: single test frames; `work.mjs`: all frames; `enc.sh`: frames to MP4
- `mkdb.py`, `mkdb2.py`: scene list, Mongolian story text and score, built into the Motion film's documents
- `film-modules/`: those modules as they are in the finished film (scenes, score, styles)
- `new_ids.json`, `new_ids2.json`: ids of the clips uploaded to the film; `old_score.json`: the intro's score, which the new one extends
- `Forum.ttf`: the Forum font (SIL Open Font License)

## Render
Needs Node 18+, ffmpeg and Python 3.

    npm install
    npx playwright install chromium
    node work.mjs 0 1        # frames into fr/ ; for 4 parallel workers run "node work.mjs 0 4" to "3 4"
    bash enc.sh              # clips into clips2/
    python3 mkdb2.py         # film documents into db2/

To use an installed Chrome, set CHROME to its path. Rendering uses software WebGL and takes hours on a small machine.

## Not included
The rendered clips, the intro's own clips, and the Motion player. The film plays at https://claude.ai/artifact/75zYGSGQGCPu1Fb3xtqn8v
