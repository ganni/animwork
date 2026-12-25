const FROM = 0.5;
kit.scene('sea', {
  init(kit) {
    this.v = kit.video('clay-sea.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
