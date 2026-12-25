kit.scene('ships', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'ships');
    this.cap = V.caption(kit, 'cap', 'Мянган хөлөг Трой руу хөвөв');
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    V.capRender(kit, this.cap, t, 0.8, 4.7);
  },
});
