kit.scene('walls', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'walls');
    this.cap = V.caption(kit, 'cap', 'Арван жилийн бүслэлт');
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    V.capRender(kit, this.cap, t, 0.7, 4.7);
  },
});
