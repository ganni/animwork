const { seg, eio, lerp } = kit;
kit.scene('band', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'band');
    kit.stage.querySelector('.ground').style.background = 'radial-gradient(55% 75% at 50% 50%, color-mix(in srgb, var(--ground) 72%, var(--main)), var(--ground) 85%)';
    this.cam = kit.stage.querySelector('.band-band').style;
    this.cam.transformOrigin = '0 0';
    this.cap = V.caption(kit, 'cap', 'Дуул, охин тэнгэр минь, Ахиллэсийн уур хилэнг…');
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    const e = eio(seg(t, 2.2, 4.4));
    const s = lerp(0.34, V.Z, e), wy = lerp(440, 540, e);
    this.cam.transform = 'translate(' + (960 - s * 960).toFixed(2) + 'px,' + (540 - s * wy).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
    V.capRender(kit, this.cap, t, 3.7, 5.3);
  },
});
