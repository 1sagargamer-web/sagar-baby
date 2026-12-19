// Small helpers to describe scenes compactly.
// duo: two characters talking. left speaks t1, right speaks t2.
const duo = (bg, a, b, t1, t2) => ({
  bg,
  chars: [
    { who: a[0], x: 100, mood: a[1] || 'smile', wave: !!a[2] },
    { who: b[0], x: 245, mood: b[1] || 'smile', flip: true, wave: !!b[2] },
  ],
  bubbles: [
    { text: t1, x: 12, y: 8, w: 152, tail: 'left' },
    { text: t2, x: 176, y: 8, w: 152, tail: 'right' },
  ],
});

// solo: one character, one bubble
const solo = (bg, a, t, extra = {}) => ({
  bg,
  chars: [{ who: a[0], x: 170, mood: a[1] || 'smile', wave: !!a[2] }],
  bubbles: [{ text: t, x: 70, y: 8, w: 200, tail: 'left' }],
  ...extra,
});

// trio: three characters, one bubble
const trio = (bg, a, b, c, t) => ({
  bg,
  chars: [
    { who: a[0], x: 70, mood: a[1] || 'smile' },
    { who: b[0], x: 170, mood: b[1] || 'smile', wave: !!b[2] },
    { who: c[0], x: 270, mood: c[1] || 'smile', flip: true },
  ],
  bubbles: [{ text: t, x: 60, y: 8, w: 220, tail: 'left' }],
});

module.exports = { duo, solo, trio };
