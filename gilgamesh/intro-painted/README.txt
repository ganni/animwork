GILGAMESH INTRO - SOURCE

film/
  sculpt.c, sc.py   carving tools (limbs, plates, grooves) that build a height map of the clay
  figs.py           Gilgamesh and Enkidu: bodies, clothing, poses
  newhead.py        their heads: profiles, eyes, ears, hair, beards (python3 newhead.py draws a preview)
  things.py         gazelles, cedars, palms, walls, ziggurat, boat, snake, plant, sun disc
  scenes.py         the eight pictures and how each one moves
  pal.py            the pigments
  paintlib.py       the painting: which colour goes where, wear, flakes, and the cuneiform (lines of the epic) cut through it
  flakes.py         the paint that comes loose and flies off
  build.py          clay strip, reed mat, blue stone and all textures -> work/
  shots.py          THE EDIT: every shot, its length, speed and camera.  python3 shots.py prints the list
  film.py           light, captions, and what happens when
  macro.py          the close-ups: the same carving done again two to three times finer
  close.py          what happens in each close-up. Test stills:  python3 close.py king 9.8,10.4
  r.c               the 3D renderer: clay, the reed, sun shadows, polished stone, gold, lens and motion blur
  render.py         renders one shot:  python3 render.py king
  join4.sh          joins the shots and adds the sound
music/
  music.py, str.c   the soundtrack: two lyres from the notation of Hurrian hymn h.6, drum, reed pipes, clay sounds
motion page/        the code on the Motion page (it plays the rendered film as clips)

Build:
  gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC sculpt.c -o sculpt.so -lm      (the same for r.c and str.c)
  npm install @fontsource/forum @fontsource/noto-sans-cuneiform      (into fonts/)
Order: build.py, render.py for every shot in shots.py, music.py, join4.sh.
The cuneiform font is in film/work/cun.ttf (Noto Sans Cuneiform, open licence).
Needs Python with numpy, scipy, opencv, pillow, fonttools, brotli.
The scripts point at /home/claude/g, so change that path first.
To change a caption, edit words() in film.py and render the shots it appears in again.
