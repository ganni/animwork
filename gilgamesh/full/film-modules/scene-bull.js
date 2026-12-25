const FROM = 0;
const WORDS = [[0.6, 4.5, "Бухын амьсгалаар газар цуурч, олон зуун хүн ангалд унав."], [4.7, 8.9, "Энкиду сүүлнээс нь барьж, Гилгамеш бухыг дарав."]];
kit.scene('bull', {
  init(kit) {
    this.v = kit.video('v2-bull.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
