const FROM = 4.45;
const WORDS = [[0.3, 5.0, "Түүнийг усанд орох зуур могой ургамлыг хулгайлж, хальсаа гуужив."]];
kit.scene('snake', {
  init(kit) {
    this.v = kit.video('clay-sea.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
