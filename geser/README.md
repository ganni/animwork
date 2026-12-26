# Гэсэр, the full story (15 min 45 s): source

Every picture, the music and the sound effects are made by this code. There is no footage and there are no samples. The English voice is synthetic (Kokoro, voice `bm_george`).

## Documents

- `docs/sources.pdf` (also `sources.md`): where each scene, name, costume and fact comes from, what is our own, and what has not been checked
- `docs/script.md`: every scene with its time, Mongolian text, English narration and picture
- `SCRIPT.md`: the fifth version of the words, in English and Mongolian, not drawn yet. `SCRIPT_CHECK.md`: the first version checked against the epic, and why the second is as it is. `SCRIPT_CHANGES.md`: what the third changed, and why. `SCRIPT_CHANGES_WOMEN.md`: the same for the fourth (Arlan and Rogmo). `SCRIPT_CHANGES_SOURCE.md`: the same for the fifth (the prologue to chapter IV, compared with the epic)
- `docs/characters.jpg`, `docs/faces.jpg`: the characters
- `board/index.html`: the storyboard with pictures of all 76 scenes as they are in the finished film. Open it in a browser

## Build

Needs Python 3.10 or newer, ffmpeg (with libx264) and a C compiler.

    pip install -r requirements.txt
    ./build.sh

On a Linux server without a screen, first install `libegl1` and `libgl1`.

This makes `geser-film.mp4` (1080p, 60 fps, about 490 MB) and the player page in `page/`. It takes about 2 hours on 4 cores and up to 4 GB of disk space. If it stops, run it again: finished scenes are kept in `seg/`.
It was built on Linux. `build.sh` has a fallback for Mac compilers, but that has not been tested.

## Change something

1. Edit the scene in `film.py`. Each scene is a function named after its number, such as `def c5(g,t)`, where `t` is the time in seconds. Captions, lengths and descriptions are in `words.py`. Camera and soft foreground are in `cam.py`.
2. Look at stills: `./build.sh compile`, then `python3 pre.py a1,b4 stills.jpg`
3. Delete that scene and the next one from `seg/`, because each scene also holds the change from the one before. Then run `./build.sh` again. Two quicker ways:
   - `python3 part.py f3 360 -1` redraws scene f3 from frame 360 to the end (multiples of 120)
   - `python3 head.py f4` redraws only the first 120 frames of f4, after f3 was changed

**Characters:** `faces.py` gives each character a skull, eyes, nose, mouth and brows. `figs.py` has bodies, clothes, hats and horses. `python3 lineup.py` draws the character pictures into `st/`.

**Narration:** the finished recordings are in `nar/`, so the voice software is only needed to change them. The script and the pronunciation of names are in `narr.py`.

    pip install -r requirements-voice.txt
    python3 narr.py a1,b4
    ./build.sh sound

This needs `kokoro-v1.0.onnx` and `voices-v1.0.bin` in `models/`, from the releases of [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx/releases). `asr.py` and `asrmix.py` check the words by speech recognition and need the sherpa-onnx Whisper small.en model in `models/`.

**Music and sounds:** the music is in `snd/music.py`, the sounds of each scene in `snd/fx.py`. After a change to the music, or to the length or order of scenes, delete `snd/music.npy`. `./build.sh sound` makes the sound again, then `python3 pack.py join` puts it into the film.

## Checks

- `python3 qc.py a1,a2 sheet.jpg`: sudden jumps, frozen or dark frames, and a sheet of stills
- `python3 pops.py sheet.jpg a1,a2`: things that appear or vanish in a single frame
- `python3 judder.py a1,a2`: jerky motion
- `python3 ptest.py page`: the player page in a browser (needs `playwright`)

## Files

- `film.py`: the 76 scenes and the chapter leaves
- `words.py`: Mongolian captions, chapter titles, scene lengths
- `figs.py`, `faces.py`, `beasts.py`, `lib.py`: people, faces, animals and demons, landscapes and objects
- `g.py`, `post.c`: the painting engine (gold leaf, light, paper, brocade)
- `bichig.py`: the film's title in old Mongolian handwriting (opening, chapter XII, last picture), and the brush that writes it stroke by stroke
- `movie.py`: order of the scenes, cuts and transitions
- `make.py`, `part.py`, `head.py`: draw the scenes into `seg/`
- `narr.py`, `nar/`: narration script and recordings
- `snd/`: instruments, music, sound effects and the mix
- `script.py`: writes `docs/script.md`
- `times.py`: writes the scene times for sound and narration
- `sound-finished.mp3`: the finished sound; `music-finished.mp3`: the same without the narrator
- `pack.py`: joins everything and cuts the pieces for the player page
- `page/index.html`: the player page, without its video pieces
- `board/`, `board.py`, `cards.py`, `lineup.py`, `castpage.py`, `hero.py`, `mkboard.py`: the storyboard page. Run the scripts in this order.

## Fonts

Forum, Noto Sans Mongolian and Noto Serif Tibetan, all under the SIL Open Font License, and Classical Mongolian Dashitseden, a free font of Bolorsoft (`licenses/`). Dashitseden has its own spelling, described in `bichig.py`: with the usual one it draws wrong letters.
