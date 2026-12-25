const FROM = 0.5;
kit.scene('ships', {
  init(kit) {
    this.v = kit.video('vase-ships.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
