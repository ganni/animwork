const FROM = 0.5;
const WORDS = [[0.3, 5.5, "Урукийн хаан Гилгамешийн гуравны хоёр нь бурхан байв. Тэр ард түмнээ дарлана."]];
kit.scene('uruk', {
  init(kit) {
    this.v = kit.video('clay-uruk.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
