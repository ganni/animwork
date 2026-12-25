const FROM = 0.5;
kit.scene('chariot', {
  init(kit) {
    this.v = kit.video('vase-chariot.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
