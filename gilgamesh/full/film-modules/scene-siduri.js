const FROM = 0;
const WORDS = [[0.6, 4.4, "Далайн эрэгт Сидури түүнийг буцахыг ятгав."], [4.6, 8.9, "«Хоолло, бүжиглэ, үр хүүхдээ хайрла. Хүний хувь энэ» гэв."]];
kit.scene('siduri', {
  init(kit) {
    this.v = kit.video('v2-siduri.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
