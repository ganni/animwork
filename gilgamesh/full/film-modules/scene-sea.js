const FROM = 0;
const WORDS = [[0.4, 4.45, "Завьчин Уршанаби түүнийг Үхлийн усаар гаргав."]];
kit.scene('sea', {
  init(kit) {
    this.v = kit.video('clay-seaslow.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
