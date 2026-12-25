const FROM = 0;
const WORDS = [[0.6, 4.5, "Машу уулын хаалгыг хилэнцэт хүмүүс сахина."], [4.7, 8.9, "Тэр арван хоёр бээр газрыг тас харанхуйд туулав."]];
kit.scene('gate', {
  init(kit) {
    this.v = kit.video('v2-gate.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
