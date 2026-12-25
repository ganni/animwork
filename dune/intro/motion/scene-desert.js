kit.scene('desert', {
  init(kit) {
    kit.stage.append(kit.h('<div class="ground"></div>'));
    this.v = kit.video('sand-desert.mp4', { from: 0, class: 'film-v' });
    kit.stage.append(this.v);
  },
  render(t) {},
});
