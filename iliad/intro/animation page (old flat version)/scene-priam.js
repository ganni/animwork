kit.scene('priam', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'priam');
    this.cap = V.caption(kit, 'cap', 'Эцгийн гуйлт');
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    V.capRender(kit, this.cap, t, 0.9, 5.3);
  },
});
