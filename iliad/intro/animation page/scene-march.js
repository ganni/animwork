const FROM = 0.5;
kit.scene('march', {
  init(kit) {
    this.v = kit.video('vase-march.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
