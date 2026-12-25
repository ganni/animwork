const FROM = 0;
const WORDS = [[0.6, 4.7, "«Хумбаба, бух хоёрыг алсны төлөө нэг нь үхэх ёстой.»"], [4.9, 8.9, "Энкиду арван хоёр хоног өвдөөд нас барав."]];
kit.scene('decree', {
  init(kit) {
    this.v = kit.video('v2-decree.mp4', { from: FROM, class: 'film-v' });
    kit.stage.append(this.v);
    this.say = W.story(kit, WORDS);
  },
  render(t) { this.say(t); },
});
