window.W ||= {};
const { seg, eo } = kit;
// The story told in words, over the dark reed mat at the top of the frame.
W.story = (kit, words, clear) => {
  const box = kit.el('div', { class: 'story' });
  const lines = words.map(([a, b, text]) => { const p = kit.el('p', { class: 'story-line', text }); box.append(p); return { a, b, p }; });
  kit.stage.append(box);
  const last = words[words.length - 1][1];
  return (t) => {
    if (clear) box.style.opacity = 1 - seg(t, last - .3, last + .7);
    lines.forEach(({ a, b, p }) => {
    const on = eo(seg(t, a, a + .4)), off = seg(t, b - .3, b);
    p.style.opacity = on * (1 - off);
    p.style.transform = 'translateY(' + (1 - on) * 12 + 'px)';
    });
  };
};
