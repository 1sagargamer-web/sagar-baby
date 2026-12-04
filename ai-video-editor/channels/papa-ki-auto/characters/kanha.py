"""Original chibi Kanha-style kid for the Papa Ki Auto channel (own drawing, not traced from anyone).
Same API as boy.py: kanha_svg(eyes, mouth, brows, arms, sweat, blush). Face parts reuse boy.py.
"""
from boy import eyes_svg, mouth_svg, brows_svg, INK

SK1, SK2 = "#a9d8f5", "#6fb4e6"       # blue skin light/dark
GOLD, GOLD2 = "#f6c445", "#c98f12"
DHOTI, DHOTI2 = "#ffd23f", "#e0a410"
BELT = "#e4572e"
HAIR = "#15101a"


def _limb(d, w=44):
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+9}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="url(#sk)" stroke-width="{w}" stroke-linecap="round"/>')


def _hand(x, y, r=26):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x}" cy="{y+r*0.9}" r="0" />')


def _bangle(x, y, a=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="26" ry="9" transform="rotate({a} {x} {y})" fill="{GOLD}" stroke="{GOLD2}" stroke-width="3"/>'


def arms_svg(kind):
    LS, RS = (178, 580), (422, 580)
    if kind == "down":
        return (_limb(f"M{LS[0]} {LS[1]} Q134 640 140 690") + _bangle(142, 676, -10) + _hand(140, 705) +
                _limb(f"M{RS[0]} {RS[1]} Q466 640 460 690") + _bangle(458, 676, 10) + _hand(460, 705))
    if kind == "cheer":
        return (_limb(f"M{LS[0]} {LS[1]} Q104 520 96 430") + _bangle(98, 456, 80) + _hand(94, 410) +
                _limb(f"M{RS[0]} {RS[1]} Q496 520 504 430") + _bangle(502, 456, -80) + _hand(506, 410))
    if kind == "pointL":
        return (_limb(f"M{LS[0]} {LS[1]} Q110 580 44 560") + _bangle(80, 572, 70) + _hand(30, 558) +
                _limb(f"M{RS[0]} {RS[1]} Q466 640 460 690") + _bangle(458, 676, 10) + _hand(460, 705))
    if kind == "pointR":
        return (_limb(f"M{LS[0]} {LS[1]} Q134 640 140 690") + _bangle(142, 676, -10) + _hand(140, 705) +
                _limb(f"M{RS[0]} {RS[1]} Q490 580 556 560") + _bangle(520, 572, -70) + _hand(570, 558))
    if kind == "heart":
        return (_limb(f"M{LS[0]} {LS[1]} Q200 650 262 640") + _hand(276, 636) +
                _limb(f"M{RS[0]} {RS[1]} Q400 650 338 640") + _hand(324, 636))
    if kind == "wave":
        return (_limb(f"M{LS[0]} {LS[1]} Q134 640 140 690") + _bangle(142, 676, -10) + _hand(140, 705) +
                _limb(f"M{RS[0]} {RS[1]} Q500 540 520 470") + _bangle(512, 508, -60) + _hand(522, 450))
    raise ValueError(kind)


FEATHER = ('<g transform="translate(330 -18) rotate(24)">'
           '<path d="M0 0 C-34 40 -30 110 0 150 C30 110 34 40 0 0Z" fill="#2b9d5c" stroke="#145a34" stroke-width="4"/>'
           '<path d="M0 6 C-20 44 -18 100 0 140 C18 100 20 44 0 6Z" fill="#43c97a" opacity="0.7"/>'
           '<ellipse cx="0" cy="62" rx="19" ry="27" fill="#1d63c9" stroke="#0e2f73" stroke-width="3"/>'
           '<ellipse cx="0" cy="66" rx="11" ry="16" fill="#18c3b2"/><ellipse cx="0" cy="68" rx="5.5" ry="9" fill="#12123a"/>'
           '<ellipse cx="-2" cy="63" rx="2.5" ry="3.5" fill="#fff"/>'
           '<path d="M0 150 L-4 190" stroke="#145a34" stroke-width="5" stroke-linecap="round"/></g>')


def kanha_svg(eyes="open", mouth="smile", brows="normal", arms="down", tears=False, sweat=False, blush=1.0):
    extra = ""
    if sweat:
        extra = '<path d="M470 250 C486 282 492 304 480 318 C466 328 450 316 454 296 C456 280 462 266 470 250Z" fill="#e6f7ff" stroke="#5aa8d6" stroke-width="4"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -120 640 960">
<defs>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SK1}"/><stop offset="1" stop-color="{SK2}"/></linearGradient>
<linearGradient id="iris" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a170f"/><stop offset="0.55" stop-color="#6b3a1f"/><stop offset="1" stop-color="#d28a45"/></linearGradient>
<linearGradient id="hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d2338"/><stop offset="1" stop-color="#0d0a12"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>
<radialGradient id="cheek"><stop offset="0" stop-color="#ff6f9a" stop-opacity="0.95"/><stop offset="1" stop-color="#ff6f9a" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="300" cy="812" rx="190" ry="20" fill="#000" opacity="0.18"/>
<g id="legs">
 <path d="M240 730 L240 776" stroke="{INK}" stroke-width="58" stroke-linecap="round"/><path d="M240 730 L240 776" stroke="url(#sk)" stroke-width="48" stroke-linecap="round"/>
 <path d="M360 730 L360 776" stroke="{INK}" stroke-width="58" stroke-linecap="round"/><path d="M360 730 L360 776" stroke="url(#sk)" stroke-width="48" stroke-linecap="round"/>
 <ellipse cx="236" cy="798" rx="44" ry="20" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>
 <ellipse cx="364" cy="798" rx="44" ry="20" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>
 <rect x="206" y="768" width="60" height="12" rx="6" fill="url(#gold)" stroke="{GOLD2}" stroke-width="3"/><rect x="334" y="768" width="60" height="12" rx="6" fill="url(#gold)" stroke="{GOLD2}" stroke-width="3"/>
</g>
<g id="body">
 <path d="M176 585 Q182 524 300 516 Q418 524 424 585 L428 680 L172 680 Z" fill="url(#sk)" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
 <path d="M164 660 Q300 640 436 660 L452 758 Q300 790 148 758 Z" fill="{DHOTI}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
 <path d="M200 700 Q196 740 204 766 M262 690 Q258 738 264 776 M340 690 Q344 738 338 776 M400 700 Q404 740 396 766" stroke="{DHOTI2}" stroke-width="5" fill="none" stroke-linecap="round"/>
 <path d="M160 652 Q300 630 440 652 L440 686 Q300 666 160 686 Z" fill="{BELT}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
 <circle cx="300" cy="664" r="13" fill="url(#gold)" stroke="{GOLD2}" stroke-width="3"/>
 <path d="M214 540 Q300 626 386 540" fill="none" stroke="{GOLD2}" stroke-width="16" stroke-linecap="round"/>
 <path d="M214 540 Q300 626 386 540" fill="none" stroke="url(#gold)" stroke-width="10" stroke-linecap="round"/>
 <path d="M262 586 L300 612 L338 586" fill="none" stroke="#e4572e" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
 <circle cx="300" cy="614" r="10" fill="#e4572e" stroke="{GOLD2}" stroke-width="3"/>
 <path d="M372 540 Q420 560 424 600 L428 680 Q404 684 392 678 Q408 620 372 540Z" fill="#3a7cc0" opacity="0.28"/>
</g>
<g id="arms">{arms_svg(arms)}</g>
<g id="head" transform="translate(300 330) scale(1.1) translate(-300 -330)">
 <!-- bun with feather -->
 <ellipse cx="300" cy="24" rx="92" ry="74" fill="url(#hair)" stroke="{INK}" stroke-width="5"/>
 <path d="M232 70 Q300 96 368 70" fill="none" stroke="url(#gold)" stroke-width="16" stroke-linecap="round"/>
 <path d="M232 70 Q300 96 368 70" fill="none" stroke="{GOLD2}" stroke-width="3" stroke-linecap="round" transform="translate(0 6)"/>
 {FEATHER}
 <path d="M110 300 C96 130 190 70 300 70 C410 70 504 130 490 300 C486 392 400 520 300 520 C200 520 114 392 110 300Z" fill="url(#hair)"/>
 <ellipse cx="98" cy="354" rx="30" ry="38" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>
 <ellipse cx="502" cy="354" rx="30" ry="38" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>
 <circle cx="86" cy="400" r="14" fill="url(#gold)" stroke="{GOLD2}" stroke-width="3"/><circle cx="514" cy="400" r="14" fill="url(#gold)" stroke="{GOLD2}" stroke-width="3"/>
 <path d="M104 330 C96 462 190 526 300 526 C410 526 504 462 496 330 C490 190 410 150 300 150 C190 150 110 190 104 330Z" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>
 <!-- fringe: curly locks -->
 <path d="M96 330 C80 150 186 60 300 60 C414 60 520 150 504 330 C494 270 478 232 450 206 C446 236 424 256 400 244 C392 268 366 270 350 248 C336 266 312 262 300 238 C286 262 262 266 248 246 C230 266 206 258 196 232 C176 250 154 236 150 206 C122 232 106 270 96 330Z" fill="url(#hair)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
 <path d="M150 120 C185 84 240 70 292 72" fill="none" stroke="#a9a0ff" stroke-width="12" stroke-linecap="round" opacity="0.32"/>
 <path d="M410 98 C440 118 456 146 462 176" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="0.22"/>
 <path d="M150 232 C200 258 250 262 300 260 C350 262 400 258 450 232 L450 262 C400 280 350 284 300 282 C250 284 200 280 150 262Z" fill="#3a7cc0" opacity="0.2"/>
 <!-- tilak -->
 <path d="M282 196 Q300 214 318 196 L314 232 Q300 244 286 232Z" fill="#fff" opacity="0.92" stroke="#c9d6ea" stroke-width="2"/>
 <path d="M300 200 L300 240" stroke="#d62839" stroke-width="7" stroke-linecap="round"/>
 <path d="M172 458 C230 500 370 500 428 458" fill="none" stroke="#4d92cf" stroke-width="10" stroke-linecap="round" opacity="0.3"/>
 <ellipse cx="156" cy="394" rx="56" ry="36" fill="url(#cheek)" opacity="{blush}"/>
 <ellipse cx="444" cy="394" rx="56" ry="36" fill="url(#cheek)" opacity="{blush}"/>
 <g id="brows">{brows_svg(brows)}</g>
 <g id="eyes">{eyes_svg(eyes)}</g>
 <path d="M296 374 Q300 382 306 374" fill="none" stroke="#3a7cc0" stroke-width="5" stroke-linecap="round"/>
 <g id="mouth">{mouth_svg(mouth)}</g>
 {extra}
</g>
</svg>'''


if __name__ == "__main__":
    import sys, pathlib
    from boy import EXPRESSIONS
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for k, v in EXPRESSIONS.items():
        (out / f"{k}.svg").write_text(kanha_svg(**v))
    cells = "".join(f'<div><img src="{k}.svg"><p>{k}</p></div>' for k in EXPRESSIONS)
    (out / "sheet.html").write_text(f'<html><body style="margin:0;background:#fde9c8;font:22px sans-serif"><div style="display:grid;grid-template-columns:repeat(5,310px);gap:8px;padding:10px">{cells}</div><style>img{{width:310px}}p{{margin:0;text-align:center}}</style></body></html>')
