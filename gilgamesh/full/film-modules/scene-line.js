const FROM = 0;
const WORDS = [[0.3, 5.3, "Дөрвөн мянган жилийн өмнө энэ түүхийг шавар дээр бичжээ."]];
kit.scene('line', {
  init(kit) {
    this.v = kit.video('clay-line.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
