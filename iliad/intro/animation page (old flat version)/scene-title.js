const { seg, eo, eio, lerp } = kit;
kit.scene('title', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'title', V.amphora('title'));
    kit.stage.querySelector('.ground').style.background = 'radial-gradient(55% 75% at 31% 50%, color-mix(in srgb, var(--ground) 72%, var(--main)), var(--ground) 85%)';
    this.cam = kit.stage.querySelector('.title-band').style;
    this.cam.transformOrigin = '0 0';
    kit.stage.append(kit.h('<div class="words title-words" style="left:1000px;top:290px;width:820px;height:500px;align-items:center;justify-content:center;gap:28px">' +
      '<h1 class="title-name">Илиад</h1><div class="title-rule"></div><p class="title-by">Хомэр</p><p class="cap-small title-tag">Номын тойм</p></div>'));
    this.words = kit.stage.querySelector('.title-words').style;
    const name = kit.stage.querySelector('.title-name');
    const txt = name.textContent;
    name.textContent = '';
    this.letters = txt.split('').map(ch => {
      const s = kit.el('span', { text: ch, style: 'display:inline-block;opacity:0' });
      name.append(s);
      return s.style;
    });
    this.rule = kit.stage.querySelector('.title-rule').style;
    this.by = kit.stage.querySelector('.title-by').style;
    this.tag = kit.stage.querySelector('.title-tag').style;
    this.by.opacity = 0;
    this.tag.opacity = 0;
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    const e = eio(seg(t, 0.1, 2.4));
    const s = lerp(1.7, 0.34, e), wy = lerp(540, 440, e), px = lerp(960, 560, e);
    this.cam.transform = 'translate(' + (px - s * 960).toFixed(2) + 'px,' + (540 - s * wy).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
    this.letters.forEach((st, i) => {
      const p = eo(seg(t, 1.7 + i * 0.09, 2.25 + i * 0.09));
      st.opacity = p.toFixed(3);
      st.transform = 'translateY(' + lerp(30, 0, p).toFixed(2) + 'px)';
    });
    this.rule.transform = 'scaleX(' + eio(seg(t, 2.4, 3.0)).toFixed(4) + ')';
    const q = eo(seg(t, 2.7, 3.3));
    this.by.opacity = q.toFixed(3);
    this.by.transform = 'translateY(' + lerp(24, 0, q).toFixed(2) + 'px)';
    const g = eo(seg(t, 3.1, 3.7));
    this.tag.opacity = g.toFixed(3);
    this.tag.transform = 'translateY(' + lerp(24, 0, g).toFixed(2) + 'px)';
    this.words.transform = 'scale(' + lerp(1, 1.02, seg(t, 3.0, 6)).toFixed(4) + ')';
  },
});
