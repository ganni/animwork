kit.scene('duel', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'duel');
    this.cap = V.caption(kit, 'cap', 'Хоёр баатар. Нэг хувь тавилан.');
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    V.capRender(kit, this.cap, t, 0.6, 5.2);
  },
});
