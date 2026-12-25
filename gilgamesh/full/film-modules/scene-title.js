const FROM = 0.5;
const WORDS = [[0.5, 4.3, "Гилгамеш гэртээ ирж, Урукийн агуу хэрмийг харав."], [4.6, 8.2, "Хүн мөнх бус ч бүтээсэн нь, түүх нь үлддэг."]];
kit.scene('title', {
  init(kit) {
    this.v = kit.video('clay-title.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS, true);
  },
  render(t) { this.say(t); },
});
