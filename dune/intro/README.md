# Dune intro, 63 seconds: source

- `clips/`: the ten finished scenes, 1080p60, no sound, numbered in film order. Captions are part of the picture. Each clip runs 0.1 s longer than its scene (6 s; the title 9 s).
- `scenes.py`: the ten scenes and their Mongolian captions
- `eng.py`, `k.c`: the sand engine; `render.py` makes clips, `still.py` makes stills
- `motion/`: what the Motion page plays: `scenes.json` (order, lengths, 0.7 s fades), one small file per scene, `base.css`, and `score.js`, the music
- `fonts/`: Forum, SIL Open Font License

The music is written as notes in `score.js` and is played by the Motion page itself, so there is no audio file and `score.js` does not run on its own.

## Render again

Needs Python 3.10 or newer, ffmpeg with libx264 and a C compiler.

    pip install -r requirements.txt
    ./build.sh              # all scenes, to out/
    ./build.sh open worm    # only some
    ./build.sh compile && python3 still.py worm .2,.5,.95 stills.jpg

Built on Linux. `build.sh` has a fallback for Mac compilers, but that has not been tested on a Mac.
