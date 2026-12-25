const FROM = 0.5;
const WORDS = [[0.4, 5.1, "Урукийн хаалган дээр барилдсан ч хэн нь ч дийлсэнгүй."]];
kit.scene('meet', {
  init(kit) {
    this.v = kit.video('clay-meet.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
