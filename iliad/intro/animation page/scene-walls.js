const FROM = 0.5;
kit.scene('walls', {
  init(kit) {
    this.v = kit.video('vase-walls.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
