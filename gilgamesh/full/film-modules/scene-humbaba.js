const FROM = 0.5;
const WORDS = [[0.3, 5.5, "Наран бурхны салхины тусаар тэд түүнийг ялж, ариун хушийг огтлов."]];
kit.scene('humbaba', {
  init(kit) {
    this.v = kit.video('clay-humbaba.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
