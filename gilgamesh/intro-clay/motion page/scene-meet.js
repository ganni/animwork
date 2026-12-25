const FROM = 0.5;
kit.scene('meet', {
  init(kit) {
    this.v = kit.video('clay-meet.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
