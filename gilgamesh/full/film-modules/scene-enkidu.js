const FROM = 0.5;
const WORDS = [[0.3, 5.1, "Ард түмэн залбирахад бурхад түүнтэй тэнцэх зэрлэг хүнийг бүтээв."]];
kit.scene('enkidu', {
  init(kit) {
    this.v = kit.video('clay-enkidu.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
