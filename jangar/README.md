# Жангар, the full story (14 min 6 s): source, storyboard and sources

**Three versions are here.** The finished MP4 has the first pictures. On 2026-12-26 all its 64 scenes and the title came in redrawn (`ch01.py` to `ch12.py`), with 34 better captions and one line recorded again; **no film has been rendered from these yet**, the storyboard shows stills. Our second version has its own story and words (`SCRIPT.md`) and takes its pictures from here: see the end of this page.

Every picture and the music are made by this code. There is no footage and there are no samples. The English voice is synthetic (Kokoro, voice `bm_george`).

## To read

- `SCRIPT.md`, `OUR_VERSION.md`, `SCRIPT_CHECK.md`: our second version, its decisions, and the check against the epic
- `docs/Jangar script.md`: every caption and every line of the first film
- `docs/Jangar sources.pdf` and `.docx`: where each chapter, name and costume of the first film comes from
- `storyboard/index.html`: its storyboard as a page; open it in a browser, no internet needed. `docs/Jangar storyboard.pdf`: the same for print (24 MB, not in git)

## Build

Needs Python 3.10 or newer, ffmpeg (with libx264) and a C compiler.

    pip install -r requirements.txt
    ./build.sh

This makes `jangar-full.mp4` (1080p, 60 fps) and the player page in `page/`. Expect an hour or more on 4 cores; the first version took about 45 minutes. `cache/` grows to about 5 GB while it works. `./smaller.sh` then makes a smaller copy for download.
It was built on Linux. On this Mac `./build.sh compile` and single scenes work with `~/codes/vase3d-test/venv/bin/python`; the whole film has not been tried.

## Change something

1. Captions, and how long a scene lasts, are in `film.py`: each scene starts with `@shot('a1', first caption, second caption)`. The new pictures and camera moves are in `ch01.py` to `ch12.py`, one file per chapter: each scene starts with `@redo('a1', cam=..., light=...)`.
2. Look at stills: `./build.sh compile`, then `python3 st.py a1,b4 "(1.5,4.6,8)" stills.jpg`
3. Redraw the storyboard: `./storyboard.sh a1,b4` for these scenes, `./storyboard.sh` for everything.
4. Delete that scene and the next one from `seg/` (for `a1`: `a1.mp4` and `w_a1.mp4`), because each scene also holds the change from the one before. Then run `./build.sh` again.

**Characters:** `figs.py` has one line per character for clothes (`hero(...)`) and one for the face (`fc(...)`: head shape, eyes, nose, mouth, brows, age). Moods: 0 calm, 5 grave, 1 angry, -1 sad, 3 afraid, 2 laughing, 4 content. `python3 faces.py` and `python3 poster.py people.jpg` draw the character pictures. After a change to a face or a robe, delete the folder `cache/`.

**Legs:** `python3 feet.py` lists riders and walkers whose legs move while they stay in one place. Dancers, thrown soldiers and flying horses in the list are fine.

**Narration:** the finished recordings are in `nar/`, so the voice software is only needed to change them. The script and the pronunciation of names are in `narr.py`.

    pip install -r requirements-voice.txt
    python3 narr.py bm_george a1,b4

This needs `kokoro-v1.0.onnx` and `voices-v1.0.bin` in `models/`, from the releases of [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx/releases). After it, run `./build.sh` again. `asr.py` checks the words by speech recognition and needs the sherpa-onnx Whisper small.en model in `models/`.

If you change the order or length of scenes, or `score.py`, delete `score.wav` too.

## Files

- `film.py`: the 64 scenes and 12 chapter cards, with the Mongolian captions
- `ch01.py` to `ch12.py`: the new pictures, by chapter; `redo.py`: helpers for them
- `rig.py`: how people and horses stand, walk, ride and fight; `beasts.py`: lion, camel, demon
- `figs.py`, `props.py`: faces, clothes, palaces, landscapes, caption lettering
- `cine.py`: camera, light and foreground
- `eng.py`, `k.c`: the sewing engine (felt, silk, cord, shadows)
- `make.py`: renders the scenes to `seg/`, with the sewn transitions
- `narr.py`, `fit.py`, `nar/`: narration, where each line starts, recordings
- `score.py`, `mix.py`: the music, and the mix with the voice; `sound-finished.mp3` is the result
- `pack.py`: joins everything and cuts the pieces for the player page
- `page/`: the player page, without its video pieces
- `storyboard.sh`, `board.py`, `storyboard.py`, `faces.py`, `moods.py`, `poster.py`, `storyboard/`: the storyboard page and its texts
- `st.py`: stills of the new pictures; `sheet.py`, `stills.py`: stills of the first ones

**The second version** (`SCRIPT.md`, begun with chapter V, Sanal):

- `joints.py`, `bearer.py`: people with joints, and Sanal under his horse
- from the redrawn first film it uses the hall (`redo.py`), the capes (`rig.py`) and the demon (`beasts.py`): a change there shows here too
- `stage.py`: what the scenes share; `e1.py` to `e8.py`: the scenes (`e5b.py` comes after `e5`, `e7b.py` after `e7`). Stills: `python e1.py sheet out.jpg 1,2,3 640 3`
- `ch5.sh`: draws the chapter at half size, with its sound (`ch5_sound.py`, `e6_sound.py`) and voice lines (`ch5_voice.mjs`; the names in Mongolian sounds: `names.json`, `names_even.py`, with `../geser/names/`)
- `Forum.ttf`: Forum, SIL Open Font License (`Forum-OFL.txt`)
