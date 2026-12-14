"""Generate characters/krishna_full.svg and characters/radha_full.svg (original chibi art, inspired by the
old-style Radha-Krishna cartoon Sagar likes) with the SAME expression parts so both can act:

  eyes:  open closed happy half sad wide        (ids  <p>-eyes-<name>)
  brows: neutral up sad angry                    (ids  <p>-brows-<name>)
  mouth: smile flat aa o grin frown              (ids  <p>-mouth-<name>)   aa/o/closed(smile) are the lip-sync shapes
  arms:  down pray wave                          (ids  <p>-arms-<name>)
  extras: <p>-tears  <p>-sweat   groups <p>-body <p>-head

Run: python3 scripts/gen_chars.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def face(p: str, skin: str, lip: str, blush: str, cheek_op: float) -> str:
    ink = "#14141c"
    eyes = f'''
    <g id="{p}-eyes-open">
      <ellipse cx="140" cy="282" rx="30" ry="38" fill="{ink}"/><ellipse cx="260" cy="282" rx="30" ry="38" fill="{ink}"/>
      <circle cx="150" cy="269" r="11" fill="#fff"/><circle cx="270" cy="269" r="11" fill="#fff"/>
      <circle cx="130" cy="297" r="5" fill="#fff"/><circle cx="250" cy="297" r="5" fill="#fff"/>
      <path d="M104 246 Q140 224 174 246 M226 246 Q260 224 296 246" stroke="{ink}" stroke-width="7" fill="none" stroke-linecap="round"/>
    </g>
    <g id="{p}-eyes-closed" opacity="0">
      <path d="M108 288 Q140 314 172 288 M228 288 Q260 314 292 288" stroke="{ink}" stroke-width="9" fill="none" stroke-linecap="round"/>
    </g>
    <g id="{p}-eyes-happy" opacity="0">
      <path d="M106 296 Q140 250 174 296 M226 296 Q260 250 294 296" stroke="{ink}" stroke-width="10" fill="none" stroke-linecap="round"/>
    </g>
    <g id="{p}-eyes-half" opacity="0">
      <path d="M110 282 Q140 268 170 282 L170 292 Q140 318 110 292 Z M230 282 Q260 268 290 282 L290 292 Q260 318 230 292 Z" fill="{ink}"/>
      <path d="M104 268 L176 268 M224 268 L296 268" stroke="{skin}" stroke-width="14"/>
      <path d="M104 268 L176 268 M224 268 L296 268" stroke="{ink}" stroke-width="5"/>
    </g>
    <g id="{p}-eyes-sad" opacity="0">
      <ellipse cx="140" cy="286" rx="30" ry="35" fill="{ink}"/><ellipse cx="260" cy="286" rx="30" ry="35" fill="{ink}"/>
      <ellipse cx="148" cy="274" rx="13" ry="12" fill="#fff"/><ellipse cx="268" cy="274" rx="13" ry="12" fill="#fff"/>
      <circle cx="132" cy="300" r="6" fill="#fff"/><circle cx="252" cy="300" r="6" fill="#fff"/>
      <path d="M108 262 Q140 246 172 266 M228 266 Q260 246 292 262" stroke="{ink}" stroke-width="6" fill="none" stroke-linecap="round"/>
    </g>
    <g id="{p}-eyes-wide" opacity="0">
      <ellipse cx="140" cy="280" rx="35" ry="45" fill="#fff" stroke="{ink}" stroke-width="5"/><ellipse cx="260" cy="280" rx="35" ry="45" fill="#fff" stroke="{ink}" stroke-width="5"/>
      <circle cx="142" cy="284" r="19" fill="{ink}"/><circle cx="258" cy="284" r="19" fill="{ink}"/>
      <circle cx="148" cy="277" r="7" fill="#fff"/><circle cx="264" cy="277" r="7" fill="#fff"/>
    </g>'''
    brows = f'''
    <g id="{p}-brows-neutral"><path d="M106 236 Q140 218 172 234 M228 234 Q260 218 294 236" stroke="{ink}" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.0"/></g>
    <g id="{p}-brows-up" opacity="0"><path d="M106 226 Q140 204 172 222 M228 222 Q260 204 294 226" stroke="{ink}" stroke-width="7" fill="none" stroke-linecap="round"/></g>
    <g id="{p}-brows-sad" opacity="0"><path d="M106 246 Q140 236 174 220 M226 220 Q260 236 294 246" stroke="{ink}" stroke-width="7" fill="none" stroke-linecap="round"/></g>
    <g id="{p}-brows-angry" opacity="0"><path d="M104 228 Q140 232 174 252 M226 252 Q260 232 296 228" stroke="{ink}" stroke-width="9" fill="none" stroke-linecap="round"/></g>'''
    mouth = f'''
    <g id="{p}-mouth-smile"><path d="M176 354 Q200 376 224 354" stroke="{lip}" stroke-width="7" fill="none" stroke-linecap="round"/></g>
    <g id="{p}-mouth-flat" opacity="0"><path d="M180 362 L220 362" stroke="{lip}" stroke-width="7" stroke-linecap="round"/></g>
    <g id="{p}-mouth-aa" opacity="0"><path d="M168 350 Q200 346 232 350 Q226 396 200 398 Q174 396 168 350 Z" fill="#7a1f2e"/><ellipse cx="200" cy="386" rx="17" ry="9" fill="#e8587a"/></g>
    <g id="{p}-mouth-o" opacity="0"><ellipse cx="200" cy="364" rx="15" ry="17" fill="#7a1f2e"/><ellipse cx="200" cy="371" rx="8" ry="6" fill="#e8587a"/></g>
    <g id="{p}-mouth-grin" opacity="0"><path d="M164 348 Q200 360 236 348 Q230 392 200 394 Q170 392 164 348 Z" fill="#7a1f2e"/><path d="M172 352 Q200 360 228 352 L226 362 Q200 368 174 362 Z" fill="#fff"/><ellipse cx="200" cy="384" rx="15" ry="7" fill="#e8587a"/></g>
    <g id="{p}-mouth-frown" opacity="0"><path d="M176 372 Q200 350 224 372" stroke="{lip}" stroke-width="7" fill="none" stroke-linecap="round"/></g>'''
    extras = f'''
    <g id="{p}-tears" opacity="0"><path d="M126 322 Q116 346 126 356 Q136 346 126 322 Z" fill="#8fd0ff"/><path d="M274 322 Q264 346 274 356 Q284 346 274 322 Z" fill="#8fd0ff"/></g>
    <g id="{p}-sweat" opacity="0"><path d="M330 190 Q318 214 330 224 Q342 214 330 190 Z" fill="#8fd0ff" stroke="#4aa0e0" stroke-width="3"/></g>'''
    blush_g = (f'<ellipse cx="108" cy="326" rx="42" ry="29" fill="{blush}" opacity="{cheek_op}"/>'
               f'<ellipse cx="292" cy="326" rx="42" ry="29" fill="{blush}" opacity="{cheek_op}"/>')
    return blush_g + eyes + brows + mouth + extras


def defs(p: str) -> str:
    return f'''<defs>
    <radialGradient id="{p}-face-g" cx="0.5" cy="0.38" r="0.7"><stop offset="0" stop-color="#fff" stop-opacity="0.22"/><stop offset="0.6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#1a1030" stop-opacity="0.26"/></radialGradient>
    <linearGradient id="{p}-body-g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0.18"/><stop offset="0.45" stop-color="#fff" stop-opacity="0.08"/><stop offset="1" stop-color="#000" stop-opacity="0.22"/></linearGradient>
    <filter id="{p}-soft"><feGaussianBlur stdDeviation="3"/></filter>
  </defs>'''


def shine(p: str) -> str:
    return (f'<ellipse cx="200" cy="275" rx="150" ry="140" fill="url(#{p}-face-g)"/>'
            f'<path d="M110 160 Q200 128 290 160" stroke="#fff" stroke-opacity="0.35" stroke-width="12" fill="none" stroke-linecap="round" filter="url(#{p}-soft)"/>')


def krishna() -> str:
    p, skin = "kf", "#5a8fdc"
    arms = f'''
    <g id="{p}-arms-down">
      <path d="M132 440 Q96 480 100 520" stroke="{skin}" stroke-width="30" stroke-linecap="round" fill="none"/>
      <path d="M268 440 Q304 480 300 520" stroke="{skin}" stroke-width="30" stroke-linecap="round" fill="none"/>
      <circle cx="100" cy="526" r="17" fill="{skin}"/><circle cx="300" cy="526" r="17" fill="{skin}"/>
      <rect x="86" y="505" width="28" height="9" rx="4" fill="#ffd94d"/><rect x="286" y="505" width="28" height="9" rx="4" fill="#ffd94d"/>
    </g>
    <g id="{p}-arms-pray" opacity="0">
      <path d="M132 440 Q120 500 178 486" stroke="{skin}" stroke-width="30" stroke-linecap="round" fill="none"/>
      <path d="M268 440 Q280 500 222 486" stroke="{skin}" stroke-width="30" stroke-linecap="round" fill="none"/>
      <ellipse cx="200" cy="480" rx="30" ry="22" fill="{skin}" stroke="#3f6fb5" stroke-width="3"/>
      <path d="M200 462 L200 498" stroke="#3f6fb5" stroke-width="3"/>
    </g>
    <g id="{p}-arms-wave" opacity="0">
      <path d="M132 440 Q96 480 100 520" stroke="{skin}" stroke-width="30" stroke-linecap="round" fill="none"/>
      <circle cx="100" cy="526" r="17" fill="{skin}"/>
      <g id="{p}-wavearm"><path d="M268 440 Q320 420 326 350" stroke="{skin}" stroke-width="30" stroke-linecap="round" fill="none"/>
      <circle cx="326" cy="338" r="19" fill="{skin}"/><rect x="306" y="372" width="28" height="9" rx="4" fill="#ffd94d" transform="rotate(-8 320 376)"/></g>
    </g>'''
    return f'''<svg id="kf" viewBox="0 0 400 760" xmlns="http://www.w3.org/2000/svg">
  <!-- Krishna ji, full-body chibi (original art for this channel, generated by scripts/gen_chars.py) -->
  {defs(p)}
  <ellipse cx="200" cy="738" rx="105" ry="14" fill="#000" opacity="0.22"/>
  <g id="{p}-body">
    <ellipse cx="160" cy="722" rx="30" ry="15" fill="#4f7fd0"/><ellipse cx="240" cy="722" rx="30" ry="15" fill="#4f7fd0"/>
    <path d="M120 520 Q110 640 128 712 L195 712 L200 600 L205 712 L272 712 Q290 640 280 520 Z" fill="#ffc83d" stroke="#d99a1c" stroke-width="4"/>
    <path d="M170 540 Q165 620 168 700 M230 540 Q235 620 232 700 M200 560 L200 705" stroke="#e7a928" stroke-width="4" fill="none"/>
    <path d="M132 430 Q128 500 128 525 L272 525 Q272 500 268 430 Z" fill="{skin}"/>
    <path d="M150 432 Q200 505 250 432" stroke="#f2b632" stroke-width="9" fill="none"/>
    <circle cx="200" cy="488" r="9" fill="#ffd94d" stroke="#c98a1c" stroke-width="3"/>
    <rect x="118" y="506" width="164" height="26" rx="10" fill="#ff8a3a" stroke="#d6601c" stroke-width="3"/>
    {arms}
  </g>
  <g id="{p}-head">
    <circle cx="52" cy="285" r="26" fill="{skin}"/><circle cx="348" cy="285" r="26" fill="{skin}"/>
    <circle cx="50" cy="322" r="11" fill="#ffd94d" stroke="#c98a1c" stroke-width="3"/><circle cx="350" cy="322" r="11" fill="#ffd94d" stroke="#c98a1c" stroke-width="3"/>
    <circle cx="200" cy="95" r="52" fill="#16161c"/>
    <path d="M150 112 Q200 70 250 112" stroke="#ffd94d" stroke-width="10" fill="none"/>
    <path d="M214 60 C240 10 280 0 300 14 C292 50 258 78 214 66 Z" fill="#1d9a64" stroke="#0f6a42" stroke-width="3"/>
    <ellipse cx="270" cy="38" rx="14" ry="19" fill="#2a63c9" transform="rotate(30 270 38)"/><ellipse cx="270" cy="38" rx="6" ry="9" fill="#ffd94d" transform="rotate(30 270 38)"/>
    <ellipse cx="200" cy="275" rx="150" ry="140" fill="{skin}"/>
    <path d="M52 250 Q60 120 200 118 Q340 120 348 250 Q320 170 200 168 Q80 170 52 250 Z" fill="#16161c"/>
    <path d="M52 250 Q40 330 70 380 Q64 320 80 270 Z M348 250 Q360 330 330 380 Q336 320 320 270 Z" fill="#16161c"/>
    <path d="M200 150 L200 192" stroke="#fff" stroke-width="7" stroke-linecap="round"/><circle cx="200" cy="200" r="5" fill="#ffd0d0"/>
    {shine(p)}
    {face(p, skin, "#8a2a3a", "#e8587a", 0.65)}
  </g>
</svg>
'''


def radha() -> str:
    p, skin = "rf", "#f3c8a0"
    arms = f'''
    <g id="{p}-arms-down">
      <path d="M140 450 Q104 490 124 530" stroke="{skin}" stroke-width="26" stroke-linecap="round" fill="none"/>
      <path d="M260 450 Q296 490 276 530" stroke="{skin}" stroke-width="26" stroke-linecap="round" fill="none"/>
      <circle cx="126" cy="536" r="15" fill="{skin}"/><circle cx="274" cy="536" r="15" fill="{skin}"/>
      <rect x="108" y="514" width="30" height="9" rx="4" fill="#ffd94d"/><rect x="262" y="514" width="30" height="9" rx="4" fill="#ffd94d"/>
    </g>
    <g id="{p}-arms-pray" opacity="0">
      <path d="M140 450 Q126 505 180 492" stroke="{skin}" stroke-width="26" stroke-linecap="round" fill="none"/>
      <path d="M260 450 Q274 505 220 492" stroke="{skin}" stroke-width="26" stroke-linecap="round" fill="none"/>
      <ellipse cx="200" cy="486" rx="28" ry="20" fill="{skin}" stroke="#c99a70" stroke-width="3"/>
      <rect x="150" y="480" width="22" height="8" rx="4" fill="#ffd94d"/><rect x="228" y="480" width="22" height="8" rx="4" fill="#ffd94d"/>
    </g>
    <g id="{p}-arms-wave" opacity="0">
      <path d="M140 450 Q104 490 124 530" stroke="{skin}" stroke-width="26" stroke-linecap="round" fill="none"/>
      <circle cx="126" cy="536" r="15" fill="{skin}"/>
      <g id="{p}-wavearm"><path d="M260 450 Q316 430 322 358" stroke="{skin}" stroke-width="26" stroke-linecap="round" fill="none"/>
      <circle cx="322" cy="344" r="17" fill="{skin}"/><rect x="304" y="380" width="26" height="8" rx="4" fill="#ffd94d" transform="rotate(-8 318 384)"/></g>
    </g>'''
    return f'''<svg id="rf" viewBox="0 0 400 760" xmlns="http://www.w3.org/2000/svg">
  <!-- Radha ji, full-body chibi (original art for this channel, generated by scripts/gen_chars.py) -->
  {defs(p)}
  <ellipse cx="200" cy="738" rx="115" ry="14" fill="#000" opacity="0.22"/>
  <g id="{p}-body">
    <path d="M92 330 Q50 450 76 600 Q84 650 100 640 Q110 560 112 450 Z" fill="#14141c"/>
    <path d="M70 520 L104 520 M66 560 L100 560 M70 600 L100 600" stroke="#c98a1c" stroke-width="5"/>
    <ellipse cx="165" cy="724" rx="26" ry="12" fill="{skin}"/><ellipse cx="235" cy="724" rx="26" ry="12" fill="{skin}"/>
    <path d="M140 505 Q70 620 62 715 L338 715 Q330 620 260 505 Z" fill="#2a68c4" stroke="#1b4a96" stroke-width="4"/>
    <path d="M70 670 L330 670 M66 698 L334 698" stroke="#ffd94d" stroke-width="8"/>
    <path d="M78 640 L110 622 L142 640 L174 622 L206 640 L238 622 L270 640 L302 622 L330 640" stroke="#ffd94d" stroke-width="4" fill="none"/>
    <circle cx="150" cy="580" r="3" fill="#ffd94d"/><circle cx="250" cy="590" r="3" fill="#ffd94d"/><circle cx="200" cy="620" r="3" fill="#ffd94d"/>
    <path d="M140 440 L260 440 L266 478 L134 478 Z" fill="#1fa7a0" stroke="#127a74" stroke-width="3"/>
    <rect x="144" y="478" width="112" height="30" fill="{skin}"/>
    <path d="M150 442 Q200 520 250 442" stroke="#ffd94d" stroke-width="8" fill="none"/>
    <path d="M160 442 Q200 500 240 442" stroke="#ffe9a0" stroke-width="5" fill="none"/>
    {arms}
  </g>
  <g id="{p}-head">
    <circle cx="56" cy="290" r="24" fill="#ffdcbc"/><circle cx="344" cy="290" r="24" fill="#ffdcbc"/>
    <path d="M50 312 L64 312 L57 352 Z M336 312 L350 312 L343 352 Z" fill="#ffd94d" stroke="#c98a1c" stroke-width="3"/>
    <ellipse cx="200" cy="262" rx="152" ry="150" fill="#14141c"/>
    <ellipse cx="200" cy="288" rx="136" ry="126" fill="#ffdcbc"/>
    <path d="M64 270 Q70 140 200 138 Q330 140 336 270 Q300 190 200 186 Q100 190 64 270 Z" fill="#14141c"/>
    <path d="M200 140 L200 188" stroke="#ffd94d" stroke-width="5"/>
    <path d="M136 150 Q200 118 264 150" stroke="#ffd94d" stroke-width="9" fill="none"/>
    <path d="M200 206 C186 214 190 232 200 240 C210 232 214 214 200 206 Z" fill="#ffd94d" stroke="#c98a1c" stroke-width="3"/>
    <circle cx="200" cy="248" r="5" fill="#d8344c"/>
    {shine(p)}
    {face(p, "#ffdcbc", "#c0334a", "#ff7c8a", 0.55)}
  </g>
</svg>
'''


if __name__ == "__main__":
    (HERE / "characters" / "krishna_full.svg").write_text(krishna())
    (HERE / "characters" / "radha_full.svg").write_text(radha())
    print("written")
