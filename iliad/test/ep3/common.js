// What the sketches of Episode 3 share: the brush, and a scene that is one picture. build.mjs puts it before basin.js and oak.js.
const V = window.VASE, line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="fill:none;stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>', n1 = (x) => x.toFixed(2);
const RIM = 'stroke:var(--accent);stroke-width:2.6;paint-order:stroke;stroke-linejoin:round', INK = 'stroke:var(--ground);stroke-width:2;paint-order:stroke;stroke-linejoin:round';
// shots: [scale, u, y in the middle], one for each second; all on the clay of Troy
const sketch = (id, shots, figs) => kit.scene(id, {
  init(kit) {
    const w = this.w = V.bookWorld(kit, id, { cap: '', figs });
    w.label.textContent = w.line.textContent = ''; w.ornU = [-90000, -90000];
    this.places = CAST.grounds(w.band, id, [[-2600, 2600, 'troy']]);
    w.band.querySelector('.' + id + '-frieze').parentNode.removeAttribute('clip-path');      // what is too tall for the picture goes over its border
  },
  render(t) {
    const w = this.w, [s, u, y] = shots[Math.min(shots.length - 1, Math.floor(t + 1e-6))]; w.rot = u;
    w.figs.forEach((f) => { const z = f.s ?? 1; V.place(w.el[f.k], f.u - u, f.y ?? 704, f.flip ? -z : z, z, 1); });
    w.orn.forEach((el) => V.place(el, 0, 704, 1, 1, 0));
    V.turn(w, u); this.places(u);
    const st = w.band.style; st.transformOrigin = '0 0'; st.transform = 'translate(' + (960 - s * 960).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s + ')';
  },
});
