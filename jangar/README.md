# Жангар, the full story (14 min 6 s): source

Every picture and the music are made by this code. There is no footage and there are no samples. The English voice is synthetic (Kokoro, voice `bm_george`).

## Build

Needs Python 3.10 or newer, ffmpeg (with libx264) and a C compiler.

    pip install -r requirements.txt
    ./build.sh

This makes `jangar-full.mp4` (1080p, 60 fps, about 670 MB) and the player page in `page/`. It took about 45 minutes on 4 cores. `./smaller.sh` then makes the 520 MB copy.
It was built on Linux. `build.sh` has a fallback for Mac compilers, but that has not been tested.

## Change something

1. Edit the scene in `film.py`. Each scene starts with `@shot('a1', first caption, second caption)`. Camera and light are in `cine.py`.
2. Look at stills: `./build.sh compile`, then `python3 sheet.py a1,b4 .3,4,9 stills.jpg 640`
3. Delete that scene and the next one from `seg/` (for `a1`: `a1.mp4` and `w_a1.mp4`), because each scene also holds the change from the one before. Then run `./build.sh` again.

**Characters:** `figs.py` has one line per character for clothes (`hero(...)`) and one for the face (`fc(...)`: head shape, eyes, nose, mouth, brows, age). `python3 faces.py` and `python3 poster.py` draw the character pictures. After a change to a face or a robe, delete the folder `cache/`.

**Narration:** the finished recordings are in `nar/`, so the voice software is only needed to change them. The script and the pronunciation of names are in `narr.py`.

    pip install -r requirements-voice.txt
    python3 narr.py bm_george a1,b4

This needs `kokoro-v1.0.onnx` and `voices-v1.0.bin` in `models/`, from the releases of [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx/releases). After it, run `./build.sh` again. `asr.py` checks the words by speech recognition and needs the sherpa-onnx Whisper small.en model in `models/`.

If you change the order or length of scenes, or `score.py`, delete `score.wav` too.

## Files

- `film.py`: the 64 scenes and 12 chapter cards, with the Mongolian captions
- `figs.py`, `props.py`: people, horses, palaces, landscapes
- `cine.py`: camera, light and foreground of each scene
- `eng.py`, `k.c`: the sewing engine (felt, silk, cord, shadows)
- `make.py`: renders the scenes to `seg/`, with the sewn transitions
- `narr.py`, `fit.py`, `nar/`: narration, where each line starts, recordings
- `score.py`, `mix.py`: the music, and the mix with the voice; `sound-finished.mp3` is the result
- `pack.py`: joins everything and cuts the pieces for the player page
- `page/`: the player page, without its video pieces
- `storyboard.py`, `board.py`, `storyboard/`: the storyboard page and its texts
- `sheet.py`, `stills.py`: stills for checking

**The second version** (`SCRIPT.md`, begun with chapter V, Sanal):

- `joints.py`, `bearer.py`: people with joints, and Sanal under his horse
- `stage.py`: what the scenes share; `e1.py` to `e8.py`: the scenes (`e7b.py` comes between `e7` and `e8`). Stills: `python e1.py sheet out.jpg 1,2,3 640 3`
- `ch5.sh`: draws the chapter at half size, with its sound (`ch5_sound.py`, `e6_sound.py`) and voice lines (`ch5_voice.mjs`)
- `Forum.ttf`: Forum, SIL Open Font License (`Forum-OFL.txt`)
