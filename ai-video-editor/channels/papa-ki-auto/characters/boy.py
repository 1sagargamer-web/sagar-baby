"""Original chibi boy for the Papa Ki Auto channel (not any existing character).
boy_svg(eyes, mouth, brows, arms, tears, sweat, blush) -> SVG string (viewBox 0 0 600 820).
The builder uses the same part functions, so every video has the same art.
eyes: open|happy|closed|sad|cry|shock|wink|star   mouth: smile|grin|open|o|sad|wobble|cat
brows: normal|sad|up|angry   arms: down|cheer|pointL|pointR|heart|wave
"""
INK = "#33201a"
SKIN, SKIN2 = "#f7d2b0", "#efb98f"
HOOD, HOOD2 = "#1ea59b", "#16837b"
PANTS, SHOE = "#2f3e6b", "#f4f1ea"
HAIR, HAIR2 = "#17110f", "#3b2a24"


def _eye(cx, cy, rx=50, ry=62, pupil=1.0, big_shine=True, sad=False):
    s = '<g class="eye">'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx+3}" ry="{ry+3}" fill="{INK}"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#iris)"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+2}" rx="{rx*0.52}" ry="{ry*0.58}" fill="#0f0806"/>'
    s += f'<path d="M{cx-rx} {cy-ry*0.15} Q{cx} {cy-ry*1.25} {cx+rx} {cy-ry*0.15} Q{cx} {cy-ry*0.55} {cx-rx} {cy-ry*0.15}Z" fill="#000" opacity="0.35"/>'
    s += f'<ellipse cx="{cx-rx*0.3}" cy="{cy-ry*0.34}" rx="{rx*0.36}" ry="{ry*0.32}" fill="#fff"/>'
    s += f'<ellipse cx="{cx+rx*0.36}" cy="{cy+ry*0.34}" rx="{rx*0.16}" ry="{ry*0.14}" fill="#fff" opacity="0.95"/>'
    s += f'<circle cx="{cx+rx*0.05}" cy="{cy+ry*0.58}" r="{rx*0.07}" fill="#ffe9c8" opacity="0.9"/>'
    s += f'<path d="M{cx-rx-4} {cy-ry*0.35} Q{cx-rx*0.9} {cy-ry-2} {cx} {cy-ry-4} Q{cx+rx*0.9} {cy-ry-2} {cx+rx+4} {cy-ry*0.35}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
    if sad:
        s += f'<path d="M{cx-rx*0.8} {cy+ry*0.62} Q{cx} {cy+ry*1.0} {cx+rx*0.8} {cy+ry*0.62}" fill="none" stroke="#cdeeff" stroke-width="7" opacity="0.9"/>'
    return s + "</g>"


def _arc_eye(cx, cy, up=True, w=44):
    d = f"M{cx-w} {cy+8} Q{cx} {cy-(46 if up else -30)} {cx+w} {cy+8}" if up else f"M{cx-w} {cy-4} Q{cx} {cy+34} {cx+w} {cy-4}"
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'


def eyes_svg(kind):
    L, R = 218, 382
    y = 340
    if kind == "open":
        return _eye(L, y) + _eye(R, y)
    if kind == "happy":
        return _arc_eye(L, y, True) + _arc_eye(R, y, True)
    if kind == "closed":
        return _arc_eye(L, y, False) + _arc_eye(R, y, False)
    if kind == "sad":
        return _eye(L, y + 4, 52, 64, sad=True) + _eye(R, y + 4, 52, 64, sad=True)
    if kind == "cry":
        t = ""
        for cx in (L, R):
            t += (f'<path d="M{cx-26} {y+40} C{cx-34} {y+90} {cx-30} {y+120} {cx-18} {y+150} C{cx-6} {y+120} {cx} {y+90} {cx+4} {y+46} Z" fill="#9edcff" opacity="0.85"/>')
        return _eye(L, y + 4, 52, 64, sad=True) + _eye(R, y + 4, 52, 64, sad=True) + t
    if kind == "shock":
        out = ""
        for cx in (L, R):
            out += f'<ellipse cx="{cx}" cy="{y}" rx="48" ry="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            out += f'<circle cx="{cx}" cy="{y+2}" r="15" fill="{INK}"/><circle cx="{cx-5}" cy="{y-4}" r="5" fill="#fff"/>'
        return out
    if kind == "wink":
        return _eye(L, y) + _arc_eye(R, y, True)
    if kind == "star":
        out = _eye(L, y, 54, 66) + _eye(R, y, 54, 66)
        for cx in (L, R):
            out += f'<path d="M{cx+16} {y+22} l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5 Z" fill="#fff"/>'
        return out
    raise ValueError(kind)


def mouth_svg(kind):
    x, y = 300, 418
    if kind == "smile":
        return f'<path d="M{x-24} {y} Q{x} {y+22} {x+24} {y}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    if kind == "cat":
        return f'<path d="M{x-30} {y-2} Q{x-15} {y+20} {x} {y} Q{x+15} {y+20} {x+30} {y-2}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "grin":
        return (f'<path d="M{x-46} {y-6} Q{x} {y+66} {x+46} {y-6} Z" fill="#7a2230" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                f'<path d="M{x-28} {y+28} Q{x} {y+16} {x+28} {y+28} Q{x} {y+52} {x-28} {y+28}" fill="#ff8a95"/>'
                f'<path d="M{x-44} {y-5} L{x+44} {y-5} L{x+38} {y+9} L{x-38} {y+9} Z" fill="#fff"/>')
    if kind == "open":
        return (f'<ellipse cx="{x}" cy="{y+14}" rx="30" ry="34" fill="#7a2230" stroke="{INK}" stroke-width="6"/>'
                f'<ellipse cx="{x}" cy="{y+28}" rx="18" ry="12" fill="#ff8a95"/>')
    if kind == "o":
        return f'<ellipse cx="{x}" cy="{y+12}" rx="20" ry="28" fill="#7a2230" stroke="{INK}" stroke-width="6"/>'
    if kind == "sad":
        return f'<path d="M{x-26} {y+16} Q{x} {y-12} {x+26} {y+16}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    if kind == "wobble":
        return f'<path d="M{x-34} {y+14} q8 -16 17 0 q9 16 17 0 q9 -16 17 0 q9 16 17 0" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    raise ValueError(kind)


def brows_svg(kind):
    L, R, y = 222, 378, 268
    st = f'fill="none" stroke="{HAIR}" stroke-width="9" stroke-linecap="round"'
    if kind == "normal":
        return f'<path d="M{L-34} {y+4} Q{L} {y-12} {L+34} {y+2}" {st}/><path d="M{R-34} {y+2} Q{R} {y-12} {R+34} {y+4}" {st}/>'
    if kind == "up":
        return f'<path d="M{L-32} {y-8} Q{L} {y-26} {L+32} {y-10}" {st}/><path d="M{R-32} {y-10} Q{R} {y-26} {R+32} {y-8}" {st}/>'
    if kind == "sad":
        return f'<path d="M{L-34} {y+14} L{L+34} {y-12}" {st}/><path d="M{R-34} {y-12} L{R+34} {y+14}" {st}/>'
    if kind == "angry":
        return f'<path d="M{L-34} {y-12} L{L+34} {y+14}" {st}/><path d="M{R-34} {y+14} L{R+34} {y-12}" {st}/>'
    raise ValueError(kind)


def _limb(d, w=62, color=HOOD):
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+10}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def _hand(x, y, r=27):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>'


def arms_svg(kind):
    LS, RS = (176, 585), (424, 585)
    if kind == "down":
        return (_limb(f"M{LS[0]} {LS[1]} Q130 640 138 690") + _hand(138, 700) +
                _limb(f"M{RS[0]} {RS[1]} Q470 640 462 690") + _hand(462, 700))
    if kind == "cheer":
        return (_limb(f"M{LS[0]} {LS[1]} Q104 520 96 430") + _hand(94, 410) +
                _limb(f"M{RS[0]} {RS[1]} Q496 520 504 430") + _hand(506, 410))
    if kind == "pointL":
        return (_limb(f"M{LS[0]} {LS[1]} Q110 580 40 560") + _hand(28, 558) +
                _limb(f"M{RS[0]} {RS[1]} Q470 640 462 690") + _hand(462, 700))
    if kind == "pointR":
        return (_limb(f"M{LS[0]} {LS[1]} Q130 640 138 690") + _hand(138, 700) +
                _limb(f"M{RS[0]} {RS[1]} Q490 580 560 560") + _hand(572, 558))
    if kind == "heart":
        return (_limb(f"M{LS[0]} {LS[1]} Q200 650 262 640") + _hand(274, 636) +
                _limb(f"M{RS[0]} {RS[1]} Q400 650 338 640") + _hand(326, 636))
    if kind == "wave":
        return (_limb(f"M{LS[0]} {LS[1]} Q130 640 138 690") + _hand(138, 700) +
                _limb(f"M{RS[0]} {RS[1]} Q500 540 520 470") + _hand(522, 450))
    raise ValueError(kind)


def boy_svg(eyes="open", mouth="smile", brows="normal", arms="down", tears=False, sweat=False, blush=1.0):
    extra = ""
    if sweat:
        extra += '<path d="M470 250 C486 282 492 304 480 318 C466 328 450 316 454 296 C456 280 462 266 470 250Z" fill="#aee4ff" stroke="#5aa8d6" stroke-width="4"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -40 600 860">
<defs>
<linearGradient id="iris" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a170f"/><stop offset="0.55" stop-color="#6b3a1f"/><stop offset="1" stop-color="#d28a45"/></linearGradient>
<linearGradient id="hood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2cc3b6"/><stop offset="1" stop-color="#12756e"/></linearGradient>
<linearGradient id="hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2022"/><stop offset="1" stop-color="#0e0a0b"/></linearGradient>
<radialGradient id="cheek"><stop offset="0" stop-color="#ff7c9c" stop-opacity="0.95"/><stop offset="1" stop-color="#ff7c9c" stop-opacity="0"/></radialGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKIN}"/><stop offset="1" stop-color="{SKIN2}"/></linearGradient>
</defs>
<ellipse cx="300" cy="808" rx="190" ry="20" fill="#000" opacity="0.18"/>
<g id="legs">
 <path d="M236 720 L236 770" stroke="{INK}" stroke-width="64" stroke-linecap="round"/><path d="M236 720 L236 770" stroke="{PANTS}" stroke-width="54" stroke-linecap="round"/>
 <path d="M364 720 L364 770" stroke="{INK}" stroke-width="64" stroke-linecap="round"/><path d="M364 720 L364 770" stroke="{PANTS}" stroke-width="54" stroke-linecap="round"/>
 <ellipse cx="228" cy="792" rx="52" ry="24" fill="{SHOE}" stroke="{INK}" stroke-width="5"/>
 <ellipse cx="372" cy="792" rx="52" ry="24" fill="{SHOE}" stroke="{INK}" stroke-width="5"/>
</g>
<g id="body">
 <path d="M170 585 Q176 520 300 512 Q424 520 430 585 L440 735 Q300 770 160 735 Z" fill="url(#hood)" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
 <path d="M235 515 Q300 568 365 515" fill="none" stroke="{HOOD2}" stroke-width="22" stroke-linecap="round"/>
 <path d="M274 545 L270 610 M326 545 L330 610" stroke="#fff" stroke-width="7" stroke-linecap="round"/>
 <path d="M360 530 Q430 560 430 600 L440 735 Q400 750 372 744 Q392 640 360 530Z" fill="#0b4f4a" opacity="0.28"/>
 <path d="M232 560 Q226 600 238 640" fill="none" stroke="#7ff0e4" stroke-width="7" stroke-linecap="round" opacity="0.4"/>
 <ellipse cx="270" cy="616" rx="9" ry="7" fill="#f4f1ea" stroke="{INK}" stroke-width="3"/><ellipse cx="330" cy="616" rx="9" ry="7" fill="#f4f1ea" stroke="{INK}" stroke-width="3"/>
 <path d="M226 668 Q300 650 374 668 L384 724 Q300 746 216 724 Z" fill="{HOOD2}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
</g>
<g id="arms">{arms_svg(arms)}</g>
<g id="head" transform="translate(300 330) scale(1.1) translate(-300 -330)">
 <path d="M110 300 C96 130 190 70 300 70 C410 70 504 130 490 300 C486 392 400 520 300 520 C200 520 114 392 110 300Z" fill="{HAIR}" />
 <ellipse cx="102" cy="352" rx="30" ry="38" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>
 <ellipse cx="498" cy="352" rx="30" ry="38" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>
 <path d="M104 330 C96 460 190 524 300 524 C410 524 504 460 496 330 C490 190 410 150 300 150 C190 150 110 190 104 330Z" fill="url(#skin)" stroke="{INK}" stroke-width="5"/>
 <!-- fringe -->
 <path d="M96 318 C84 150 186 56 300 56 C414 56 516 150 504 318 C490 252 470 214 440 194 C430 226 400 238 372 224 C360 252 330 252 312 226 C294 252 262 250 244 222 C214 240 176 232 164 196 C134 214 112 252 96 318Z" fill="url(#hair)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
 <path d="M268 60 C262 20 300 -4 330 12 C304 20 304 40 316 60Z" fill="{HAIR}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
 <path d="M190 100 C230 74 280 70 300 78" fill="none" stroke="{HAIR2}" stroke-width="8" stroke-linecap="round" opacity="0.8"/>
 <path d="M150 215 C200 232 250 238 300 236 C350 238 400 232 450 215 L450 250 C400 262 350 266 300 264 C250 266 200 262 150 250Z" fill="#c9885f" opacity="0.28"/>
 <path d="M150 120 C185 84 240 70 292 72" fill="none" stroke="#9fb4ff" stroke-width="12" stroke-linecap="round" opacity="0.28"/>
 <path d="M410 98 C440 118 456 146 462 176" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.22"/>
 <path d="M172 458 C230 500 370 500 428 458" fill="none" stroke="#e29a74" stroke-width="10" stroke-linecap="round" opacity="0.35"/>
 <ellipse cx="160" cy="392" rx="52" ry="34" fill="url(#cheek)" opacity="{blush}"/>
 <ellipse cx="440" cy="392" rx="52" ry="34" fill="url(#cheek)" opacity="{blush}"/>
 <g id="brows">{brows_svg(brows)}</g>
 <g id="eyes">{eyes_svg(eyes)}</g>
 <path d="M296 372 Q300 380 306 372" fill="none" stroke="#c98b66" stroke-width="5" stroke-linecap="round"/>
 <g id="mouth">{mouth_svg(mouth)}</g>
 {extra}
</g>
</svg>'''


EXPRESSIONS = {
    "01-normal": dict(eyes="open", mouth="smile", brows="normal", arms="down"),
    "02-happy": dict(eyes="happy", mouth="grin", brows="up", arms="cheer"),
    "03-excited": dict(eyes="star", mouth="open", brows="up", arms="cheer"),
    "04-emotional": dict(eyes="sad", mouth="sad", brows="sad", arms="heart"),
    "05-crying": dict(eyes="cry", mouth="wobble", brows="sad", arms="down"),
    "06-shock": dict(eyes="shock", mouth="o", brows="up", arms="down", sweat=True),
    "07-explain": dict(eyes="open", mouth="open", brows="normal", arms="pointL"),
    "08-thanks": dict(eyes="closed", mouth="cat", brows="normal", arms="heart"),
    "09-wink-wave": dict(eyes="wink", mouth="grin", brows="up", arms="wave"),
}

if __name__ == "__main__":
    import sys, pathlib
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for k, v in EXPRESSIONS.items():
        (out / f"{k}.svg").write_text(boy_svg(**v))
    cells = "".join(f'<div><img src="{k}.svg"><p>{k}</p></div>' for k in EXPRESSIONS)
    (out / "sheet.html").write_text(f'<html><body style="margin:0;background:#fde9c8;font:22px sans-serif"><div style="display:grid;grid-template-columns:repeat(5,300px);gap:10px;padding:10px">{cells}</div><style>img{{width:300px}}p{{margin:0;text-align:center}}</style></body></html>')
