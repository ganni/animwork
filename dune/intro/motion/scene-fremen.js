kit.scene('fremen', {
  init(kit) {
    kit.stage.append(kit.h('<div class="ground"></div>'));
    this.v = kit.video('sand-fremen.mp4', { from: 0, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
