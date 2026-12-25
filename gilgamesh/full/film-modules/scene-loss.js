const FROM = 2;
const WORDS = [[0.7, 6.2, "Гилгамеш зургаан өдөр, долоон шөнө андаа гашуудан уйлав."], [6.6, 12.6, "«Би ч бас ингэж үхэх үү?» гэж тэр айн асуув."]];
kit.scene('loss', {
  init(kit) {
    this.v = kit.video('clay-loss.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
