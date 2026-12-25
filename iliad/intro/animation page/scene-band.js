const FROM = 0;
kit.scene('band', {
  init(kit) {
    this.v = kit.video('vase-band.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
