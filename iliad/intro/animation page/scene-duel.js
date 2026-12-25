const FROM = 0.5;
kit.scene('duel', {
  init(kit) {
    this.v = kit.video('vase-duel.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
