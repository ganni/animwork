const FROM = 0.5;
kit.scene('humbaba', {
  init(kit) {
    this.v = kit.video('clay-humbaba.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
