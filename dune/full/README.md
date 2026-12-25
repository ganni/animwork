# Dune and Dune Messiah, 15 min 12 s: source

Every picture and the music are made by this code. There is no footage and there are no samples.

## Build

Needs Python 3.10 or newer, ffmpeg (with libx264) and a C compiler.

    pip install -r requirements.txt
    ./build.sh

This makes `dune-full.mp4` (1080p60) and the player page in `page/`. It took about an hour on 4 cores.
It was built on Linux. `build.sh` has a fallback for Mac compilers, but that has not been tested.

## Change something

1. Edit the shot in `film.py`. Each shot is a class; `ca` and `cb` are its two captions, and the list `FILM` at the end sets the order.
2. Look at stills: `./build.sh compile`, then `python3 sheet.py a3,h1 .1,.5,.95 stills.jpg`
3. Delete that shot and the next one from `seg/` (the wipe between two shots is stored in the next one), then run `./build.sh` again.

If you change the order or length of shots, or `music.py`, delete `score.wav` too.

## Files

- `film.py`: all 84 shots and their Mongolian captions
- `scenes.py`: the scenes of the 63-second intro, some reused in the film
- `eng.py`, `k.c`: the sand engine (relief, pigment, light, wind, camera)
- `make.py`: renders shots to `seg/`; `sheet.py`, `sample.py`: contact sheets
- `music.py`, `master.py`: the score and its final balance; `score-finished.mp3` is the result
- `pack.py`: joins shots and music, cuts the pieces for the player page
- `page/`: the player page, without its video pieces. The online page uses smaller copies of them (x264, preset fast, crf 26 to 28.5) because of a size limit.
- `render.py`, `still.py`: the same two jobs for the intro
- `fonts/Forum.ttf`: Forum, SIL Open Font License (`fonts/OFL.txt`)
