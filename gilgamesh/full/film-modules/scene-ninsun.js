const FROM = 0.5;
const WORDS = [[0.35, 4.0, "Гилгамеш нэрээ мөнхлөхөөр Хуш модны ойг зорив."], [4.2, 8.4, "Эх Нинсун нь наран бурханд залбирч, Энкидуг хүү болгон өргөв."]];
kit.scene('ninsun', {
  init(kit) {
    this.v = kit.video('v2-ninsun.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
