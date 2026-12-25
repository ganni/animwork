const FROM = 0.5;
const WORDS = [[0.35, 4.2, "Энкиду гөрөөстэй хамт өвс идэж, ус уудаг байлаа."], [4.4, 8.4, "Шамхат түүнд талх өгч, хүний амьдралд хөтлөв."]];
kit.scene('shamhat', {
  init(kit) {
    this.v = kit.video('v2-shamhat.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
