// Flat-cartoon characters and scenes for the English Bolo Pack (drawn in SVG, no external images).
// Every character is drawn around feet-center (0,0) and is about 200 units tall.

const SKIN = { chintu: '#f2c9a0', priya: '#e8b88a', rohan: '#e9bf94', sharma: '#d9a679', sunita: '#e8b88a', ramesh: '#d9a679' };

const MOUTH = {
  smile: '<path d="M-10,-146 Q0,-136 10,-146" stroke="#5a2e1b" stroke-width="3" fill="none" stroke-linecap="round"/>',
  open: '<ellipse cx="0" cy="-143" rx="8" ry="6" fill="#7a2e2e"/><ellipse cx="0" cy="-141" rx="4" ry="2.5" fill="#e87878"/>',
  worried: '<path d="M-9,-142 Q0,-150 9,-142" stroke="#5a2e1b" stroke-width="3" fill="none" stroke-linecap="round"/>',
  proud: '<path d="M-12,-148 Q0,-132 12,-148 Z" fill="#7a2e2e"/><path d="M-8,-146 Q0,-140 8,-146 Z" fill="#fff"/>',
};

function eyes(mood) {
  const brow = mood === 'worried'
    ? '<path d="M-17,-168 L-6,-173 M17,-168 L6,-173" stroke="#3a2418" stroke-width="3" stroke-linecap="round"/>'
    : '<path d="M-17,-171 L-6,-172 M17,-171 L6,-172" stroke="#3a2418" stroke-width="3" stroke-linecap="round"/>';
  return `<circle cx="-11" cy="-160" r="3.6" fill="#2b1a12"/><circle cx="11" cy="-160" r="3.6" fill="#2b1a12"/>${brow}`;
}

// ---- per-character looks ----
const LOOKS = {
  chintu: {
    legs: '#2d3e75', shoes: '#222', torso: '#f28a30', collar: '#ffffff',
    hair: '<path d="M-31,-166 Q-33,-200 0,-200 Q33,-200 31,-166 Q18,-182 0,-180 Q-18,-182 -31,-166Z" fill="#2a1a12"/>',
    extra: '<rect x="-30" y="-118" width="60" height="10" fill="#2d3e75" opacity=".0"/>' +
      '<path d="M-8,-125 L0,-112 L8,-125Z" fill="#fff"/>',
    scale: 0.82,
  },
  priya: {
    legs: '#6b3d7a', shoes: '#4a2a55', torso: '#e0457b', collar: '#f6c0d6',
    hairBack: '<path d="M-34,-165 Q-40,-120 -22,-110 L22,-110 Q40,-120 34,-165Z" fill="#2a1a12"/>',
    hair: '<path d="M-32,-166 Q-34,-202 0,-202 Q34,-202 32,-166 Q12,-186 -2,-182 Q-20,-186 -32,-166Z" fill="#2a1a12"/>' +
      '<circle cx="0" cy="-176" r="2.8" fill="#c1272d"/>',
    extra: '<path d="M-30,-120 Q-6,-100 30,-70 L30,-122Z" fill="#f9d56e" opacity=".9"/>',
    scale: 1,
  },
  rohan: {
    legs: '#2c3445', shoes: '#1a1a1a', torso: '#3b82c4', collar: '#ffffff',
    hair: '<path d="M-31,-166 Q-34,-204 2,-203 Q34,-202 31,-166 Q14,-186 -4,-184 Q-22,-184 -31,-166Z" fill="#1f140e"/>',
    extra: '<path d="M-8,-125 L0,-108 L8,-125Z" fill="#fff"/><path d="M0,-118 L-4,-92 L0,-86 L4,-92Z" fill="#c1272d"/>',
    scale: 1,
  },
  sharma: {
    legs: '#262626', shoes: '#111', torso: '#4b4f5c', collar: '#ffffff',
    hair: '<path d="M-30,-168 Q-32,-200 0,-200 Q32,-200 30,-168 Q18,-184 0,-182 Q-18,-184 -30,-168Z" fill="#b8b8b8"/>',
    extra: '<path d="M-8,-125 L0,-108 L8,-125Z" fill="#fff"/><path d="M0,-118 L-4,-92 L0,-86 L4,-92Z" fill="#1f6f43"/>' +
      '<g fill="none" stroke="#2b2b2b" stroke-width="2.4"><circle cx="-11" cy="-160" r="9"/><circle cx="11" cy="-160" r="9"/><path d="M-2,-160 L2,-160"/></g>',
    scale: 1.02,
  },
  sunita: {
    legs: '#a02424', shoes: '#4a2a1a', torso: '#c0392b', collar: '#f3c557',
    hairBack: '<path d="M-33,-165 Q-38,-118 -20,-108 L20,-108 Q38,-118 33,-165Z" fill="#2a1a12"/>',
    hair: '<path d="M-31,-166 Q-33,-201 0,-201 Q33,-201 31,-166 Q10,-186 -2,-182 Q-20,-186 -31,-166Z" fill="#2a1a12"/>' +
      '<circle cx="0" cy="-176" r="2.8" fill="#c1272d"/>',
    extra: '<path d="M-34,-124 Q-4,-104 34,-62 L34,-126Z" fill="#f3c557" opacity=".95"/>' +
      '<path d="M-30,-60 L30,-60 L34,0 L-34,0Z" fill="#c0392b"/>',
    scale: 1,
    saree: true,
  },
  ramesh: {
    legs: '#35435e', shoes: '#1a1a1a', torso: '#2f9e6d', collar: '#ffffff',
    hair: '<path d="M-30,-167 Q-33,-200 0,-200 Q33,-200 30,-167 Q16,-183 0,-181 Q-16,-183 -30,-167Z" fill="#241811"/>',
    extra: '<path d="M-8,-125 L0,-112 L8,-125Z" fill="#fff"/><path d="M-10,-166 Q0,-160 10,-166" stroke="#241811" stroke-width="0" fill="none"/>' +
      '<path d="M-14,-152 Q0,-146 14,-152 Q0,-148 -14,-152Z" fill="#241811" opacity=".85"/>',
    scale: 1.02,
  },
};

function character(who, { x = 0, y = 0, mood = 'smile', flip = false, scale = 1, wave = false } = {}) {
  const L = LOOKS[who];
  const s = (L.scale || 1) * scale;
  const skin = SKIN[who];
  const arm = (side) => {
    const sx = side * 30;
    const raise = wave && side === 1;
    return raise
      ? `<path d="M${sx},-118 Q${sx + 28},-130 ${sx + 26},-168" stroke="${L.torso}" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="${sx + 26}" cy="-172" r="7.5" fill="${skin}"/>`
      : `<path d="M${sx},-118 Q${sx + side * 12},-92 ${sx + side * 6},-70" stroke="${L.torso}" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="${sx + side * 6}" cy="-66" r="7.5" fill="${skin}"/>`;
  };
  const legs = L.saree
    ? `<ellipse cx="-12" cy="0" rx="12" ry="5" fill="${L.shoes}"/><ellipse cx="12" cy="0" rx="12" ry="5" fill="${L.shoes}"/>`
    : `<rect x="-22" y="-62" width="18" height="60" rx="5" fill="${L.legs}"/><rect x="4" y="-62" width="18" height="60" rx="5" fill="${L.legs}"/>` +
      `<ellipse cx="-14" cy="0" rx="13" ry="5" fill="${L.shoes}"/><ellipse cx="14" cy="0" rx="13" ry="5" fill="${L.shoes}"/>`;
  return `<g transform="translate(${x},${y}) scale(${flip ? -s : s},${s})">
    ${L.saree ? '' : ''}${legs}
    ${arm(-1)}${arm(1)}
    <rect x="-30" y="-130" width="60" height="72" rx="16" fill="${L.torso}"/>
    ${L.extra || ''}
    <rect x="-7" y="-140" width="14" height="14" fill="${skin}"/>
    ${L.hairBack || ''}
    <circle cx="0" cy="-160" r="30" fill="${skin}"/>
    ${L.hair}
    ${eyes(mood)}${MOUTH[mood] || MOUTH.smile}
    ${who === 'sharma' ? LOOKS.sharma.extra.match(/<g fill[\s\S]*<\/g>/)[0] : ''}
  </g>`;
}

function bubble(text, { x, y, w = 150, tail = 'left', color = '#ffffff', stroke = '#d9d9e8', size = 13 } = {}) {
  // naive word wrap at ~ (w / (size*0.55)) chars per line
  const maxChars = Math.max(8, Math.floor(w / (size * 0.56)));
  const words = text.split(' ');
  const lines = [];
  let cur = '';
  for (const wd of words) {
    if ((cur + ' ' + wd).trim().length > maxChars) { lines.push(cur.trim()); cur = wd; } else cur += ' ' + wd;
  }
  if (cur.trim()) lines.push(cur.trim());
  const h = lines.length * (size + 4) + 16;
  const tx = tail === 'left' ? 22 : w - 22;
  const tspans = lines.map((l, i) => `<text x="${w / 2}" y="${20 + i * (size + 4)}" text-anchor="middle" font-family="Baloo 2, Poppins, sans-serif" font-weight="700" font-size="${size}" fill="#24304f">${l.replace(/&/g, '&amp;')}</text>`).join('');
  return `<g transform="translate(${x},${y})">
    <path d="M${tx - 8},${h - 1} L${tx},${h + 14} L${tx + 10},${h - 1}Z" fill="${color}" stroke="${stroke}" stroke-width="2"/>
    <rect width="${w}" height="${h}" rx="14" fill="${color}" stroke="${stroke}" stroke-width="2"/>
    <rect x="${tx - 7}" y="${h - 3}" width="16" height="5" fill="${color}"/>
    ${tspans}
  </g>`;
}

// ---- backgrounds (viewBox 0 0 340 250) ----
const BG = {
  classroom: `<rect width="340" height="250" fill="#fdf1dc"/>
    <rect x="0" y="190" width="340" height="60" fill="#e7c796"/>
    <rect x="30" y="28" width="170" height="92" rx="6" fill="#2f5d50" stroke="#8b5a2b" stroke-width="6"/>
    <text x="115" y="84" text-anchor="middle" font-family="Baloo 2" font-weight="700" font-size="26" fill="#f4f4f4" opacity=".9">A  B  C</text>
    <rect x="240" y="34" width="64" height="70" rx="4" fill="#bfe3f5" stroke="#8b5a2b" stroke-width="5"/>
    <path d="M272,34 V104 M240,69 H304" stroke="#8b5a2b" stroke-width="3"/>
    <circle cx="300" cy="22" r="0" fill="#fff"/>`,
  office: `<rect width="340" height="250" fill="#e8eefb"/>
    <rect x="0" y="195" width="340" height="55" fill="#b9c4dc"/>
    <rect x="30" y="34" width="70" height="52" rx="4" fill="#fff" stroke="#6d7fa8" stroke-width="4"/>
    <path d="M42,76 L56,58 L68,70 L80,52 L90,76Z" fill="#8fb4e8"/>
    <rect x="240" y="40" width="56" height="80" rx="4" fill="#cfe3f7" stroke="#6d7fa8" stroke-width="5"/>
    <rect x="228" y="150" width="14" height="46" fill="#7a5a3a"/><ellipse cx="235" cy="146" rx="22" ry="26" fill="#4aa564"/>`,
  home: `<rect width="340" height="250" fill="#fbeedd"/>
    <rect x="0" y="195" width="340" height="55" fill="#d9b58a"/>
    <rect x="30" y="30" width="62" height="48" rx="4" fill="#fff" stroke="#8b5a2b" stroke-width="4"/>
    <circle cx="48" cy="54" r="9" fill="#e8b88a"/><circle cx="74" cy="54" r="9" fill="#d9a679"/>
    <rect x="236" y="36" width="64" height="70" rx="4" fill="#bfe3f5" stroke="#8b5a2b" stroke-width="5"/>
    <path d="M268,36 V106 M236,71 H300" stroke="#8b5a2b" stroke-width="3"/>`,
};

const TABLE = '<rect x="80" y="165" width="180" height="14" rx="5" fill="#8b5a2b"/><rect x="92" y="179" width="10" height="34" fill="#6f4520"/><rect x="238" y="179" width="10" height="34" fill="#6f4520"/>';

// scene: { bg, chars:[{who,x,y,mood,flip,scale,wave}], bubbles:[{text,x,y,w,tail}], table:boolean }
function scene({ bg = 'classroom', chars = [], bubbles = [], table = false }) {
  const groundY = 232;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 250" width="100%" preserveAspectRatio="xMidYMid slice">
    ${BG[bg]}
    ${table ? TABLE : ''}
    ${chars.map((c) => character(c.who, { ...c, scale: (c.scale ?? 1) * 0.66, y: c.y ?? groundY })).join('')}
    ${bubbles.map((b) => bubble(b.text, b)).join('')}
  </svg>`;
}

module.exports = { character, bubble, scene, LOOKS };
