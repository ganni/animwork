kit.scene('march', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'march');
    this.cap = V.caption(kit, 'cap', 'Алдар нэр мөнхөд үлдэнэ');
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    V.capRender(kit, this.cap, t, 0.5, 4.2);
  },
});
