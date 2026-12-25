const FROM = 0.5;
const WORDS = [[0.35, 4.0, "Тэр андынхаа хөшөөг алт, номинаар бүтээлгэв."], [4.2, 8.4, "Дараа нь арслангийн арьс нөмөрч, мөнх амийг эрэхээр гарав."]];
kit.scene('statue', {
  init(kit) {
    this.v = kit.video('v2-statue.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
