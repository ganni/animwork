const FROM = 0.5;
kit.scene('road', {
  init(kit) {
    this.v = kit.video('clay-road.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
