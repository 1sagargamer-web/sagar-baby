"""Original chibi girl for the Papa Ki Auto channel (same v2 chibi style as boy.py, new character).
girl_svg(eyes, mouth, brows, arms, sweat, blush). Face parts come from boy.py so the style stays identical.
"""
from boy import eyes_svg as _old_eyes, mouth_svg, brows_svg, INK, SKIN, SKIN2, EXPRESSIONS

DRESS, DRESS2 = "#e84f86", "#b8305f"
LEG, SHOE = "#5b3f9e", "#f4f1ea"
GOLD, GOLD2 = "#f6c445", "#c98f12"
RIBBON = "#ff3b5c"
HAIR_PATH = "M104 330 C96 462 190 526 300 526 C410 526 504 462 496 330"


def _eye(cx, cy, rx=50, ry=62, sad=False):
    s = '<g class="eye">'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx+3}" ry="{ry+3}" fill="#1a0f0c"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#iris2)"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+3}" rx="{rx*0.5}" ry="{ry*0.56}" fill="#0c0605"/>'
    s += f'<path d="M{cx-rx} {cy-ry*0.1} Q{cx} {cy-ry*1.3} {cx+rx} {cy-ry*0.1} Q{cx} {cy-ry*0.5} {cx-rx} {cy-ry*0.1}Z" fill="#000" opacity="0.4"/>'
    s += f'<ellipse cx="{cx+rx*0.05}" cy="{cy+ry*0.62}" rx="{rx*0.62}" ry="{ry*0.22}" fill="#ffb26b" opacity="0.55"/>'
    s += f'<ellipse cx="{cx-rx*0.3}" cy="{cy-ry*0.36}" rx="{rx*0.38}" ry="{ry*0.33}" fill="#fff" transform="rotate(-18 {cx-rx*0.3} {cy-ry*0.36})"/>'
    s += f'<ellipse cx="{cx+rx*0.38}" cy="{cy+ry*0.3}" rx="{rx*0.17}" ry="{ry*0.15}" fill="#fff"/>'
    s += f'<circle cx="{cx+rx*0.52}" cy="{cy-ry*0.1}" r="{rx*0.07}" fill="#fff" opacity="0.9"/>'
    s += f'<circle cx="{cx-rx*0.05}" cy="{cy+ry*0.55}" r="{rx*0.06}" fill="#ffe9c8"/>'
    s += f'<path d="M{cx-rx-5} {cy-ry*0.3} Q{cx-rx*0.9} {cy-ry-3} {cx} {cy-ry-5} Q{cx+rx*0.9} {cy-ry-3} {cx+rx+5} {cy-ry*0.3}" fill="none" stroke="#1a0f0c" stroke-width="10" stroke-linecap="round"/>'
    s += f'<path d="M{cx-rx*0.8} {cy-ry-16} Q{cx} {cy-ry-30} {cx+rx*0.8} {cy-ry-16}" fill="none" stroke="#a8683f" stroke-width="3" stroke-linecap="round" opacity="0.7"/>'
    if sad:
        s += f'<path d="M{cx-rx*0.8} {cy+ry*0.66} Q{cx} {cy+ry*1.02} {cx+rx*0.8} {cy+ry*0.66}" fill="none" stroke="#d6f1ff" stroke-width="7" opacity="0.9"/>'
    return s + "</g>"


def eyes_svg(kind):
    L, R, y = 218, 382, 340
    if kind == "open":
        return _eye(L, y) + _eye(R, y)
    if kind == "sad":
        return _eye(L, y + 4, 52, 64, True) + _eye(R, y + 4, 52, 64, True)
    if kind == "cry":
        t = "".join(f'<path d="M{cx-26} {y+44} C{cx-34} {y+94} {cx-30} {y+124} {cx-18} {y+154} C{cx-6} {y+124} {cx} {y+94} {cx+4} {y+50} Z" fill="#9edcff" opacity="0.85"/><path d="M{cx-22} {y+60} C{cx-24} {y+90} {cx-22} {y+110} {cx-18} {y+126}" fill="none" stroke="#fff" stroke-width="4" opacity="0.7"/>' for cx in (L, R))
        return _eye(L, y + 4, 52, 64, True) + _eye(R, y + 4, 52, 64, True) + t
    if kind == "star":
        out = _eye(L, y, 54, 66) + _eye(R, y, 54, 66)
        for cx in (L, R):
            out += f'<path d="M{cx+16} {y+22} l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5 Z" fill="#fff"/>'
        return out
    if kind == "wink":
        return _eye(L, y) + _old_eyes("wink")[len(_eye(L, y)):] if False else _eye(L, y) + _wink(R, y)
    return _old_eyes(kind)


def _wink(cx, y):
    return f'<path d="M{cx-44} {y+8} Q{cx} {y-46} {cx+44} {y+8}" fill="none" stroke="#1a0f0c" stroke-width="10" stroke-linecap="round"/>'


def _limb(d, w=60, color=DRESS):
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+10}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def _hand(x, y, r=27):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>'


def _bangle(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="22" ry="8" fill="{GOLD}" stroke="{GOLD2}" stroke-width="3"/>'


def arms_svg(kind):
    LS, RS = (176, 585), (424, 585)
    if kind == "down":
        return (_limb(f"M{LS[0]} {LS[1]} Q130 640 138 690") + _hand(138, 700) + _bangle(138, 676) +
                _limb(f"M{RS[0]} {RS[1]} Q470 640 462 690") + _hand(462, 700) + _bangle(462, 676))
    if kind == "cheer":
        return (_limb(f"M{LS[0]} {LS[1]} Q104 520 96 430") + _hand(94, 410) + _limb(f"M{RS[0]} {RS[1]} Q496 520 504 430") + _hand(506, 410))
    if kind == "pointL":
        return (_limb(f"M{LS[0]} {LS[1]} Q110 580 40 560") + _hand(28, 558) +
                _limb(f"M{RS[0]} {RS[1]} Q470 640 462 690") + _hand(462, 700) + _bangle(462, 676))
    if kind == "pointR":
        return (_limb(f"M{LS[0]} {LS[1]} Q130 640 138 690") + _hand(138, 700) + _bangle(138, 676) +
                _limb(f"M{RS[0]} {RS[1]} Q490 580 560 560") + _hand(572, 558))
    if kind == "heart":
        return (_limb(f"M{LS[0]} {LS[1]} Q200 650 262 640") + _hand(274, 636) + _limb(f"M{RS[0]} {RS[1]} Q400 650 338 640") + _hand(326, 636))
    if kind == "wave":
        return (_limb(f"M{LS[0]} {LS[1]} Q130 640 138 690") + _hand(138, 700) + _bangle(138, 676) +
                _limb(f"M{RS[0]} {RS[1]} Q500 540 520 470") + _hand(522, 450))
    raise ValueError(kind)


def _bow(x, y, flip=1):
    return (f'<g transform="translate({x} {y}) scale({flip} 1)">'
            f'<path d="M0 0 L-52 -34 Q-62 0 -52 34 Z" fill="{RIBBON}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M0 0 L52 -34 Q62 0 52 34 Z" fill="{RIBBON}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="0" r="14" fill="#c81f3f" stroke="{INK}" stroke-width="4"/></g>')


def girl_svg(eyes="open", mouth="smile", brows="normal", arms="down", tears=False, sweat=False, blush=1.0):
    extra = ""
    if sweat:
        extra = '<path d="M470 250 C486 282 492 304 480 318 C466 328 450 316 454 296 C456 280 462 266 470 250Z" fill="#aee4ff" stroke="#5aa8d6" stroke-width="4"/>'
    lashes = ""
    for sx, cx in ((-1, 218), (1, 382)):
        ox = cx + sx * 52
        lashes += (f'<path d="M{ox} 322 q{sx*14} -3 {sx*20} -17 M{ox-sx*2} 338 q{sx*16} 0 {sx*22} -8" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -40 660 880">
<defs>
<linearGradient id="iris" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a170f"/><stop offset="0.55" stop-color="#6b3a1f"/><stop offset="1" stop-color="#d28a45"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKIN}"/><stop offset="1" stop-color="{SKIN2}"/></linearGradient>
<linearGradient id="hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2022"/><stop offset="1" stop-color="#0e0a0b"/></linearGradient>
<linearGradient id="dress" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff7aa8"/><stop offset="1" stop-color="{DRESS2}"/></linearGradient>
<radialGradient id="iris2" cx="0.5" cy="0.35" r="0.75"><stop offset="0" stop-color="#3a1d12"/><stop offset="0.55" stop-color="#7a4224"/><stop offset="1" stop-color="#e0924a"/></radialGradient>
<radialGradient id="cheek"><stop offset="0" stop-color="#ff7c9c" stop-opacity="0.95"/><stop offset="1" stop-color="#ff7c9c" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="300" cy="808" rx="190" ry="20" fill="#000" opacity="0.18"/>
<!-- pigtails behind everything -->
<g id="pigtails">
 <path d="M130 190 C20 220 0 360 50 500" fill="none" stroke="{INK}" stroke-width="84" stroke-linecap="round"/>
 <path d="M130 190 C20 220 0 360 50 500" fill="none" stroke="url(#hair)" stroke-width="74" stroke-linecap="round"/>
 <path d="M470 190 C580 220 600 360 550 500" fill="none" stroke="{INK}" stroke-width="84" stroke-linecap="round"/>
 <path d="M470 190 C580 220 600 360 550 500" fill="none" stroke="url(#hair)" stroke-width="74" stroke-linecap="round"/>
 <path d="M60 300 C44 360 50 420 66 470 M80 240 C62 300 64 380 76 450" fill="none" stroke="#000" stroke-width="3" opacity="0.35"/>
 <path d="M540 300 C556 360 550 420 534 470 M520 240 C538 300 536 380 524 450" fill="none" stroke="#000" stroke-width="3" opacity="0.35"/>
 <path d="M50 500 C20 520 30 560 62 548 C80 540 74 520 58 524" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>
 <path d="M50 500 C20 520 30 560 62 548 C80 540 74 520 58 524" fill="none" stroke="url(#hair)" stroke-width="30" stroke-linecap="round"/>
 <path d="M550 500 C580 520 570 560 538 548 C520 540 526 520 542 524" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>
 <path d="M550 500 C580 520 570 560 538 548 C520 540 526 520 542 524" fill="none" stroke="url(#hair)" stroke-width="30" stroke-linecap="round"/>
 <rect x="22" y="312" width="64" height="14" rx="7" fill="#f6c445" stroke="#c98f12" stroke-width="3" transform="rotate(-8 54 319)"/>
 <rect x="514" y="312" width="64" height="14" rx="7" fill="#f6c445" stroke="#c98f12" stroke-width="3" transform="rotate(8 546 319)"/>
 <path d="M40 260 C22 330 28 410 52 470" fill="none" stroke="#9fb4ff" stroke-width="9" stroke-linecap="round" opacity="0.3"/>
 <path d="M560 260 C578 330 572 410 548 470" fill="none" stroke="#9fb4ff" stroke-width="9" stroke-linecap="round" opacity="0.3"/>
</g>
<g id="legs">
 <path d="M240 725 L240 772" stroke="{INK}" stroke-width="56" stroke-linecap="round"/><path d="M240 725 L240 772" stroke="{LEG}" stroke-width="46" stroke-linecap="round"/>
 <path d="M360 725 L360 772" stroke="{INK}" stroke-width="56" stroke-linecap="round"/><path d="M360 725 L360 772" stroke="{LEG}" stroke-width="46" stroke-linecap="round"/>
 <ellipse cx="232" cy="794" rx="50" ry="22" fill="{SHOE}" stroke="{INK}" stroke-width="5"/><ellipse cx="368" cy="794" rx="50" ry="22" fill="{SHOE}" stroke="{INK}" stroke-width="5"/>
 <path d="M196 790 Q232 770 270 790" fill="none" stroke="{RIBBON}" stroke-width="8" stroke-linecap="round"/><path d="M330 790 Q368 770 404 790" fill="none" stroke="{RIBBON}" stroke-width="8" stroke-linecap="round"/>
</g>
<g id="body">
 <path d="M172 590 Q178 524 300 514 Q422 524 428 590 L470 748 Q300 792 130 748 Z" fill="url(#dress)" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
 <path d="M236 516 Q300 574 364 516" fill="none" stroke="{GOLD2}" stroke-width="20" stroke-linecap="round"/><path d="M236 516 Q300 574 364 516" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/>
 <path d="M300 566 L300 740" stroke="{GOLD}" stroke-width="6" stroke-dasharray="2 12" stroke-linecap="round"/>
 <path d="M140 738 Q300 774 460 738" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/>
 <g fill="#ffd2e3" opacity="0.85"><circle cx="230" cy="650" r="9"/><circle cx="370" cy="650" r="9"/><circle cx="300" cy="690" r="9"/><circle cx="196" cy="712" r="8"/><circle cx="404" cy="712" r="8"/></g>
 <path d="M366 540 Q426 566 428 600 L470 748 Q430 760 400 756 Q410 640 366 540Z" fill="#6b1a3c" opacity="0.25"/>
</g>
<g id="dupatta">
 <path d="M196 530 C230 600 330 640 430 640 L452 700 C340 706 236 660 176 580 Z" fill="#ffe08a" stroke="{INK}" stroke-width="5" stroke-linejoin="round" opacity="0.96"/>
 <path d="M200 548 C240 606 330 646 436 648" fill="none" stroke="#f1a93a" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round"/>
 <path d="M430 640 L452 700 L420 760 L396 716 Z" fill="#ffe08a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
 <g fill="#e84f86" opacity="0.8"><circle cx="270" cy="590" r="6"/><circle cx="330" cy="620" r="6"/><circle cx="392" cy="640" r="6"/></g>
</g>
<g id="arms">{arms_svg(arms)}</g>
<g id="head" transform="translate(300 330) scale(1.1) translate(-300 -330)">
 <path d="M110 300 C96 130 190 70 300 70 C410 70 504 130 490 300 C486 392 400 520 300 520 C200 520 114 392 110 300Z" fill="url(#hair)"/>
 <ellipse cx="102" cy="352" rx="28" ry="36" fill="{SKIN}" stroke="{INK}" stroke-width="5"/><ellipse cx="498" cy="352" rx="28" ry="36" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>
 <path d="M96 392 l0 34" stroke="{GOLD2}" stroke-width="3"/><circle cx="96" cy="402" r="9" fill="{GOLD}" stroke="{GOLD2}" stroke-width="3"/><path d="M84 416 q12 30 24 0 Z" fill="{GOLD}" stroke="{GOLD2}" stroke-width="3"/>
 <path d="M504 392 l0 34" stroke="{GOLD2}" stroke-width="3"/><circle cx="504" cy="402" r="9" fill="{GOLD}" stroke="{GOLD2}" stroke-width="3"/><path d="M492 416 q12 30 24 0 Z" fill="{GOLD}" stroke="{GOLD2}" stroke-width="3"/>
 <path d="M104 330 C96 462 190 526 300 526 C410 526 504 462 496 330 C490 190 410 150 300 150 C190 150 110 190 104 330Z" fill="url(#skin)" stroke="{INK}" stroke-width="5"/>
 <!-- side-swept bangs -->
 <path d="M96 336 C80 150 186 58 300 58 C414 58 520 150 504 336 C496 276 484 240 456 208 C410 250 330 262 262 242 C214 232 170 232 140 214 C120 250 104 290 96 336Z" fill="url(#hair)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
 <path d="M300 60 C270 130 250 200 262 242 M300 60 C340 120 400 190 456 208" fill="none" stroke="{INK}" stroke-width="3" opacity="0.5"/>
 <path d="M150 120 C185 84 240 70 292 72" fill="none" stroke="#9fb4ff" stroke-width="12" stroke-linecap="round" opacity="0.3"/>
 <path d="M410 98 C440 118 456 146 462 176" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="0.22"/>
 <path d="M150 232 C200 262 250 266 300 262 C350 266 400 262 450 236 L450 262 C400 282 350 286 300 284 C250 286 200 282 150 262Z" fill="#c9885f" opacity="0.24"/>
 <path d="M172 458 C230 500 370 500 428 458" fill="none" stroke="#e29a74" stroke-width="10" stroke-linecap="round" opacity="0.35"/>
 <circle cx="300" cy="262" r="9" fill="#d62839" stroke="#8c1423" stroke-width="2"/>
 <ellipse cx="160" cy="392" rx="52" ry="34" fill="url(#cheek)" opacity="{blush}"/><ellipse cx="440" cy="392" rx="52" ry="34" fill="url(#cheek)" opacity="{blush}"/>
 <ellipse cx="146" cy="380" rx="14" ry="6" fill="#fff" opacity="0.5"/><ellipse cx="454" cy="380" rx="14" ry="6" fill="#fff" opacity="0.5"/>
 <path d="M120 200 C108 260 108 300 112 350" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.28"/>
 <g id="brows">{brows_svg(brows)}</g>
 <g id="eyes">{eyes_svg(eyes)}{lashes}</g>
 <path d="M295 374 Q300 382 307 374" fill="none" stroke="#c98b66" stroke-width="5" stroke-linecap="round"/><ellipse cx="302" cy="368" rx="5" ry="3" fill="#fff" opacity="0.55"/>
 <g id="mouth">{mouth_svg(mouth)}</g>
 {extra}
 {_bow(104, 150)}{_bow(496, 150, -1)}
</g>
</svg>'''


if __name__ == "__main__":
    import sys, pathlib
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for k, v in EXPRESSIONS.items():
        (out / f"{k}.svg").write_text(girl_svg(**v))
    cells = "".join(f'<div><img src="{k}.svg"><p>{k}</p></div>' for k in EXPRESSIONS)
    (out / "sheet.html").write_text(f'<html><body style="margin:0;background:#fde9c8;font:22px sans-serif"><div style="display:grid;grid-template-columns:repeat(5,310px);gap:8px;padding:10px">{cells}</div><style>img{{width:310px}}p{{margin:0;text-align:center}}</style></body></html>')
