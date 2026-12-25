const FROM = 0.5;
kit.scene('uruk', {
  init(kit) {
    this.v = kit.video('clay-uruk.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
