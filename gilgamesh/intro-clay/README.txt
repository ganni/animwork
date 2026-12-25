GILGAMESH INTRO - SOURCE

film/
  sculpt.c, sc.py   carving tools (limbs, plates, grooves) that build a height map of the clay
  figs.py           Gilgamesh and Enkidu: bodies, clothing, poses
  newhead.py        their heads: profiles, eyes, ears, hair, beards (python3 newhead.py draws a preview)
  things.py         gazelles, cedars, palms, walls, ziggurat, boat, snake, plant, sun disc
  scenes.py         the eight pictures and how each one moves
  build.py          clay strip, reed mat, blue stone and all textures -> work/
  film.py           timing, camera, light, captions. Test stills:  python3 film.py 8.6,53 1
  r.c               the 3D renderer: clay, sun shadows, polished stone, gold, lens and motion blur
  full.py           renders the film in parts:  python3 full.py 0 60.7
music/
  music.py, str.c   the soundtrack: two lyres from the notation of Hurrian hymn h.6, drum, reed pipes, clay sounds
motion page/        the code on the Motion page (it plays the rendered film as clips)

Build:
  gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC sculpt.c -o sculpt.so -lm      (the same for r.c and str.c)
  npm install @fontsource/forum @fontsource/noto-sans-cuneiform      (into fonts/)
Order: build.py, full.py, music.py, then join seg3/*.mp4 with score.wav in ffmpeg.
Needs Python with numpy, scipy, opencv, pillow, fonttools, brotli.
The scripts point at /home/claude/g, so change that path first.
To change a caption, edit words() in film.py and render again.
