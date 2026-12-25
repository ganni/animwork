const FROM = 0.5;
kit.scene('title', {
  init(kit) {
    this.v = kit.video('clay-title.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
