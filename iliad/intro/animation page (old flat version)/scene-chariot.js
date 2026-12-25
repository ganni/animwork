kit.scene('chariot', {
  init(kit) {
    const V = window.VASE;
    this.w = V.world(kit, 'chariot');
    this.cap = V.caption(kit, 'cap', 'Ахиллэсийн өшөө авалт');
  },
  render(t, kit) {
    const V = window.VASE;
    V.frame(kit, this.w, kit.start + t);
    V.capRender(kit, this.cap, t, 0.7, 5.1);
  },
});
