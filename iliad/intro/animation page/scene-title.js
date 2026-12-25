const FROM = 0.5;
const { seg, eo, eio, lerp } = kit;
kit.scene('title', {
  init(kit) {
    this.v = kit.video('vase-title.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    kit.stage.append(kit.h('<div class="words title-words"><h1 class="title-name">Илиад</h1><div class="title-rule"></div><p class="title-by">Хомэр</p><p class="title-tag">Номын тойм</p></div>'));
    const q = (s) => kit.stage.querySelector(s);
    const name = q('.title-name'), txt = name.textContent;
    name.textContent = '';
    this.letters = [...txt].map((ch) => { const s = kit.el('span', { text: ch, style: 'display:inline-block;opacity:0' }); name.append(s); return s.style; });
    this.words = q('.title-words').style;
    this.rule = q('.title-rule').style;
    this.by = q('.title-by').style;
    this.tag = q('.title-tag').style;
  },
  render(t) {
    const rise = (st, p, d) => { st.opacity = p.toFixed(3); st.transform = 'translateY(' + lerp(d, 0, p).toFixed(2) + 'px)'; };
    this.letters.forEach((st, i) => rise(st, eo(seg(t, 1.9 + i * 0.11, 2.8 + i * 0.11)), 26));
    this.rule.transform = 'scaleX(' + eio(seg(t, 2.6, 3.4)).toFixed(4) + ')';
    rise(this.by, eo(seg(t, 2.9, 3.6)), 20);
    rise(this.tag, eo(seg(t, 3.3, 4)), 20);
    this.words.transform = 'scale(' + (1 + 0.022 * seg(t, 2, 7)).toFixed(5) + ')';
  },
});
