const FROM = 0;
const WORDS = [[0.6, 4.7, "«Зургаан өдөр, долоон шөнө бүү унт» гэж тэр сорив."], [4.9, 9.4, "Гилгамеш шууд нойрсож, долоон талх түүнийг гэрчлэв."]];
kit.scene('sleep', {
  init(kit) {
    this.v = kit.video('v2-sleep.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
