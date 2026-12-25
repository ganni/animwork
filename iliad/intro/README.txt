ILIAD INTRO - SOURCE

3d film/
  figs.js        the figure toolkit: jointed warriors, robed figures, horses, shields, helmets
  scenes3.js     each character and prop: Muse, Achilles, Hector, Athena, Apollo, Priam, chariot, ships
  art3.js        layout of the painted band at every moment, captions, and the fixed ornament
  shared3.js     timing of the vase's turns, plus older ornament shapes
  capture3.py    draws the painting with headless Chromium:  static  |  all 0
  title.py       draws the title words
  profile.py     the vase's outline
  r.c            the 3D renderer (clay, glaze, light, shadow, reflections)
  render.py      camera and light; test stills:  python3 render.py out.jpg 4.5 24.8
  full.py        renders all 2820 frames into seg/ (it skips parts that already exist)
  synth.py       makes the soundtrack

  Build the renderer:
    gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC r.c -o r.so -lm
  Order: profile.py, capture3.py static, capture3.py all 0, title.py, full.py, then join seg/*.mp4 with the soundtrack in ffmpeg.
  Needs Python with numpy, scipy, opencv, playwright, and the fonts Forum and Alegreya Sans (npm @fontsource).
  Paths inside the scripts point at the folder it was made in, so change them first.

animation page/                      the code now on the Motion page (it plays the rendered film as clips)
animation page (old flat version)/   the earlier drawn version, as a backup
