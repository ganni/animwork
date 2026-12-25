const FROM = 0.5;
const WORDS = [[0.35, 4.2, "Утнапишти бурхны сэрэмжлүүлгээр хөлөг барьж, амьтдыг аварчээ."], [4.4, 8.4, "Үер намжихад бурхад түүнд мөнх амь хайрлав."]];
kit.scene('flood', {
  init(kit) {
    this.v = kit.video('v2-flood.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
