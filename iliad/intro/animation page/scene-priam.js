const FROM = 0.5;
kit.scene('priam', {
  init(kit) {
    this.v = kit.video('vase-priam.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
