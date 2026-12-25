const FROM = 0;
kit.scene('line', {
  init(kit) {
    this.v = kit.video('clay-line.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
