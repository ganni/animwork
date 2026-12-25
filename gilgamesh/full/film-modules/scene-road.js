const FROM = 0.5;
const WORDS = [[0.4, 4.9, "Тэд сар хагасын замыг гуравхан хоногт туулав."]];
kit.scene('road', {
  init(kit) {
    this.v = kit.video('clay-road.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
