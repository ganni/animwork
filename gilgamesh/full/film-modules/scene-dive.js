const FROM = 0;
const WORDS = [[0.6, 4.5, "Салахдаа Утнапишти нэгэн нууцыг дэлгэв."], [4.7, 8.9, "Гилгамеш хөлдөө чулуу уяж, далайн ёроолоос ургамлыг олов."]];
kit.scene('dive', {
  init(kit) {
    this.v = kit.video('v2-dive.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
