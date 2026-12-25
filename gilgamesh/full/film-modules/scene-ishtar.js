const FROM = 0.5;
const WORDS = [[0.35, 3.9, "Иштар бурхан баатрыг нөхрөө болооч гэж гуйв."], [4.1, 8.4, "Татгалзсанд нь уурлаж, тэр Тэнгэрийн бухыг газарт буулгав."]];
kit.scene('ishtar', {
  init(kit) {
    this.v = kit.video('v2-ishtar.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
