"""Background themes for the reels. Each theme = sky css + three SVG layers (back, mid, front).
make_reel.py picks one per reel: `"scene": "night"` in script.json, otherwise it rotates by the title so
consecutive videos look different.  Themes: park, temple, night, city, room, beach.
"""

CLOUDS_WHITE = """<svg class="bg-svg" id="clouds" style="top:120px;height:420px" viewBox="0 0 1080 420"><g fill="#ffffff" opacity="0.95">
<ellipse cx="190" cy="120" rx="120" ry="48"/><ellipse cx="260" cy="95" rx="80" ry="55"/><ellipse cx="140" cy="100" rx="60" ry="40"/>
<ellipse cx="830" cy="230" rx="140" ry="52"/><ellipse cx="900" cy="200" rx="85" ry="58"/><ellipse cx="770" cy="210" rx="65" ry="42"/></g></svg>"""


def hills(c1, c2):
    return f"""<svg class="bg-svg" style="top:1080px;height:840px" viewBox="0 0 1080 840">
<path d="M0 220 C180 120 340 140 520 210 C700 120 900 110 1080 200 L1080 840 L0 840 Z" fill="{c1}"/>
<path d="M0 330 C240 270 520 290 1080 320 L1080 840 L0 840 Z" fill="{c2}"/></svg>"""


def bushes(fill, stroke):
    return f"""<svg class="bg-svg" style="top:1560px;height:360px" viewBox="0 0 1080 360">
<g fill="{fill}" stroke="{stroke}" stroke-width="6"><circle cx="40" cy="150" r="110"/><circle cx="210" cy="190" r="120"/>
<circle cx="400" cy="170" r="105"/><circle cx="600" cy="200" r="125"/><circle cx="800" cy="165" r="110"/><circle cx="1000" cy="185" r="125"/></g>
<rect x="0" y="230" width="1080" height="130" fill="{fill}"/></svg>"""


def stars(n=38):
    import random
    r = random.Random(5)
    pts = "".join(f'<circle cx="{r.randint(20,1060)}" cy="{r.randint(10,400)}" r="{r.choice([2,3,4])}"/>' for _ in range(n))
    return f'<svg class="bg-svg" id="clouds" style="top:100px;height:430px" viewBox="0 0 1080 430"><g fill="#fff8d6">{pts}</g></svg>'


THEMES = {
    "park": dict(
        sky="linear-gradient(#58bff2 0%, #a9e3ff 58%, #d8f3ff 70%)",
        back=CLOUDS_WHITE,
        mid=hills("#7fd36b", "#5cbf55"),
        front=bushes("#3fa34a", "#2a7a35"),
    ),
    "temple": dict(
        sky="linear-gradient(#ff9d4d 0%, #ffd08a 45%, #fff0c8 72%)",
        back="""<svg class="bg-svg" id="clouds" style="top:90px;height:700px" viewBox="0 0 1080 700">
<circle cx="540" cy="360" r="170" fill="#fff3c4" opacity="0.8"/>
<g fill="#c9772e"><path d="M300 640 L300 360 Q300 270 540 150 Q780 270 780 360 L780 640 Z"/>
<rect x="470" y="70" width="14" height="90"/><path d="M484 78 L560 98 L484 118 Z" fill="#e2453c"/></g>
<g fill="#a85e22"><rect x="340" y="420" width="60" height="220"/><rect x="680" y="420" width="60" height="220"/>
<path d="M470 640 L470 520 Q540 450 610 520 L610 640 Z" fill="#7a3f12"/></g></svg>""",
        mid="""<svg class="bg-svg" style="top:1180px;height:740px" viewBox="0 0 1080 740">
<rect y="0" width="1080" height="740" fill="#d9b88a"/><path d="M0 0 L1080 0 L1080 90 L0 90 Z" fill="#c79d6b"/>
<g stroke="#b08550" stroke-width="5"><path d="M0 200 H1080 M0 320 H1080 M0 460 H1080"/><path d="M180 90 V740 M540 90 V740 M900 90 V740"/></g></svg>""",
        front="""<svg class="bg-svg" style="top:1560px;height:360px" viewBox="0 0 1080 360"><rect y="170" width="1080" height="190" fill="#b88b58"/>
<g fill="#ffb02e"><ellipse cx="90" cy="150" rx="46" ry="22"/><ellipse cx="990" cy="150" rx="46" ry="22"/></g>
<g fill="#ffe27a"><path d="M90 130 C70 100 90 80 90 60 C110 80 110 100 90 130Z"/><path d="M990 130 C970 100 990 80 990 60 C1010 80 1010 100 990 130Z"/></g></svg>""",
    ),
    "night": dict(
        sky="linear-gradient(#0b1030 0%, #1b2559 55%, #3b3f86 80%)",
        back=stars() + """<svg class="bg-svg" style="top:150px;height:300px" viewBox="0 0 1080 300"><circle cx="840" cy="110" r="70" fill="#fff6cf"/>
<circle cx="812" cy="92" r="70" fill="#1b2559"/></svg>""",
        mid=hills("#1f3d4f", "#183142"),
        front=bushes("#10241f", "#0a1614"),
    ),
    "city": dict(
        sky="linear-gradient(#ff8fb1 0%, #ffc4a3 45%, #ffe9c6 75%)",
        back=CLOUDS_WHITE.replace("#ffffff", "#ffd6e0"),
        mid="""<svg class="bg-svg" style="top:900px;height:1020px" viewBox="0 0 1080 1020">
<g fill="#5b4a8a"><rect x="30" y="200" width="170" height="820"/><rect x="230" y="90" width="150" height="930"/><rect x="410" y="260" width="190" height="760"/>
<rect x="630" y="140" width="160" height="880"/><rect x="820" y="230" width="230" height="790"/></g>
<g fill="#ffe27a" opacity="0.9"><rect x="60" y="250" width="26" height="34"/><rect x="120" y="330" width="26" height="34"/><rect x="260" y="150" width="26" height="34"/>
<rect x="320" y="260" width="26" height="34"/><rect x="450" y="320" width="26" height="34"/><rect x="520" y="420" width="26" height="34"/>
<rect x="660" y="210" width="26" height="34"/><rect x="720" y="330" width="26" height="34"/><rect x="860" y="300" width="26" height="34"/><rect x="960" y="420" width="26" height="34"/></g></svg>""",
        front="""<svg class="bg-svg" style="top:1560px;height:360px" viewBox="0 0 1080 360"><rect y="150" width="1080" height="210" fill="#43405a"/>
<rect y="150" width="1080" height="24" fill="#8c88aa"/><g fill="#ffe27a"><rect x="60" y="250" width="120" height="10"/><rect x="330" y="250" width="120" height="10"/>
<rect x="600" y="250" width="120" height="10"/><rect x="870" y="250" width="120" height="10"/></g></svg>""",
    ),
    "room": dict(
        sky="linear-gradient(#ffd9e8 0%, #ffe9f2 60%, #fff4e8 100%)",
        back="""<svg class="bg-svg" id="clouds" style="top:120px;height:560px" viewBox="0 0 1080 560">
<rect x="360" y="40" width="360" height="300" rx="14" fill="#8fd6ff" stroke="#fff" stroke-width="18"/><path d="M540 40 V340 M360 190 H720" stroke="#fff" stroke-width="12"/>
<ellipse cx="450" cy="120" rx="60" ry="26" fill="#fff"/><rect x="60" y="120" width="150" height="190" rx="8" fill="#ffb3c7"/><circle cx="135" cy="200" r="42" fill="#fff"/>
<rect x="830" y="90" width="180" height="120" rx="8" fill="#c8b6ff"/></svg>""",
        mid="""<svg class="bg-svg" style="top:1150px;height:770px" viewBox="0 0 1080 770"><rect width="1080" height="770" fill="#e9c9a5"/>
<rect width="1080" height="40" fill="#d6b18a"/><g stroke="#d6b18a" stroke-width="4"><path d="M0 160 H1080 M0 300 H1080 M0 460 H1080 M0 640 H1080"/></g></svg>""",
        front="""<svg class="bg-svg" style="top:1580px;height:340px" viewBox="0 0 1080 340"><rect y="150" width="1080" height="190" fill="#e9c9a5"/>
<ellipse cx="540" cy="190" rx="520" ry="70" fill="#ff9bb5"/><g fill="#7ec8a4"><rect x="40" y="70" width="60" height="110" rx="12"/><path d="M70 70 C40 20 100 20 70 70Z"/></g></svg>""",
    ),
    "beach": dict(
        sky="linear-gradient(#35c4ff 0%, #8fe3ff 55%, #d8f7ff 74%)",
        back=CLOUDS_WHITE + """<svg class="bg-svg" style="top:140px;height:360px" viewBox="0 0 1080 360"><circle cx="900" cy="130" r="80" fill="#ffe27a"/></svg>""",
        mid="""<svg class="bg-svg" style="top:1100px;height:820px" viewBox="0 0 1080 820"><rect y="0" width="1080" height="260" fill="#2aa6d9"/>
<path d="M0 60 Q90 30 180 60 T360 60 T540 60 T720 60 T900 60 T1080 60 V120 H0Z" fill="#7ad7f5"/>
<path d="M0 240 Q270 200 540 240 T1080 230 V820 H0Z" fill="#f2d49b"/></svg>""",
        front="""<svg class="bg-svg" style="top:1500px;height:420px" viewBox="0 0 1080 420"><rect y="220" width="1080" height="200" fill="#e8c585"/>
<g stroke="#3b7a2a" stroke-width="14" fill="none"><path d="M960 400 Q990 250 940 100"/></g>
<g fill="#3fa34a"><path d="M940 100 Q860 50 800 110 Q880 100 940 100Z"/><path d="M940 100 Q1020 40 1070 100 Q1000 90 940 100Z"/><path d="M940 100 Q930 20 880 -10 Q920 40 940 100Z"/></g></svg>""",
    ),
}

def tree_kadamba(x, scale=1.0):
    return f"""<g transform="translate({x},0) scale({scale})"><rect x="-26" y="260" width="52" height="330" fill="#6b4423"/>
<g fill="#2f8f3a"><circle cx="0" cy="200" r="140"/><circle cx="-120" cy="260" r="100"/><circle cx="120" cy="260" r="100"/><circle cx="-40" cy="120" r="90"/><circle cx="70" cy="130" r="80"/></g>
<g fill="#ffd84d"><circle cx="-70" cy="190" r="12"/><circle cx="40" cy="230" r="12"/><circle cx="100" cy="170" r="12"/><circle cx="-10" cy="150" r="12"/><circle cx="-130" cy="270" r="12"/></g></g>"""


THEMES["vrindavan"] = dict(
    sky="linear-gradient(#8fe0ff 0%, #c9f3d8 55%, #fff6c8 78%)",
    back="""<svg class="bg-svg" id="clouds" style="top:60px;height:760px" viewBox="0 0 1080 760">
<g fill="#ffffff" opacity="0.9"><ellipse cx="820" cy="120" rx="120" ry="44"/><ellipse cx="880" cy="96" rx="70" ry="46"/><ellipse cx="200" cy="170" rx="100" ry="38"/></g>"""
    + tree_kadamba(230, 0.95) + tree_kadamba(900, 0.7) + """</svg>""",
    mid=hills("#8ed36b", "#62bd55"),
    front="""<svg class="bg-svg" style="top:1560px;height:360px" viewBox="0 0 1080 360"><rect y="210" width="1080" height="150" fill="#4aa84a"/>
<g stroke="#2d7a35" stroke-width="5" fill="none"><path d="M60 210 V150 M120 210 V120 M300 210 V140 M700 210 V130 M880 210 V150 M1000 210 V120"/></g>
<g fill="#ff7eb6"><circle cx="60" cy="146" r="16"/><circle cx="120" cy="116" r="16"/><circle cx="300" cy="136" r="16"/><circle cx="700" cy="126" r="16"/><circle cx="880" cy="146" r="16"/><circle cx="1000" cy="116" r="16"/></g>
<g fill="#ffffff"><circle cx="60" cy="146" r="6"/><circle cx="120" cy="116" r="6"/><circle cx="700" cy="126" r="6"/><circle cx="1000" cy="116" r="6"/></g></svg>""",
)

THEMES["gokul"] = dict(
    sky="linear-gradient(#ffd27a 0%, #ffe9b0 50%, #fff6dc 78%)",
    back="""<svg class="bg-svg" id="clouds" style="top:120px;height:760px" viewBox="0 0 1080 760">
<g fill="#fff" opacity="0.8"><ellipse cx="880" cy="90" rx="110" ry="40"/><ellipse cx="170" cy="130" rx="90" ry="34"/></g>
<g><rect x="60" y="360" width="260" height="190" fill="#d9a46b"/><polygon points="30,360 190,230 350,360" fill="#b9791f"/><rect x="150" y="440" width="80" height="110" fill="#6b4423"/>
<rect x="640" y="380" width="300" height="170" fill="#d9a46b"/><polygon points="610,380 790,250 970,380" fill="#c98a2e"/><rect x="760" y="450" width="70" height="100" fill="#6b4423"/></g></svg>""",
    mid="""<svg class="bg-svg" style="top:1200px;height:720px" viewBox="0 0 1080 720"><rect width="1080" height="720" fill="#d8b27a"/>
<path d="M0 0 C300 40 700 40 1080 0 V80 H0Z" fill="#c9a164"/>
<g fill="#ffffff" stroke="#3b2a1a" stroke-width="5"><ellipse cx="520" cy="190" rx="95" ry="48"/><circle cx="440" cy="168" r="30"/><rect x="450" y="215" width="14" height="50"/><rect x="590" y="215" width="14" height="50"/></g>
<g fill="#3b2a1a"><circle cx="470" cy="190" r="14"/><circle cx="560" cy="170" r="12"/><circle cx="430" cy="160" r="4"/></g></svg>""",
    front="""<svg class="bg-svg" style="top:1560px;height:360px" viewBox="0 0 1080 360"><rect y="200" width="1080" height="160" fill="#c49a5e"/>
<g stroke="#5a3a1a" stroke-width="6"><path d="M70 90 C10 120 10 200 70 230 C130 200 130 120 70 90Z" fill="#c8572b"/><path d="M990 90 C930 120 930 200 990 230 C1050 200 1050 120 990 90Z" fill="#c8572b"/></g>
<g fill="#fff4cf"><ellipse cx="70" cy="100" rx="42" ry="14"/><ellipse cx="990" cy="100" rx="42" ry="14"/></g></svg>""",
)

THEMES["yamuna"] = dict(
    sky="linear-gradient(#ff9d6b 0%, #ffcf94 48%, #fff0c8 74%)",
    back="""<svg class="bg-svg" id="clouds" style="top:100px;height:760px" viewBox="0 0 1080 760">
<circle cx="540" cy="360" r="130" fill="#fff3c4" opacity="0.9"/>
<g fill="#ffb577" opacity="0.8"><ellipse cx="200" cy="130" rx="120" ry="34"/><ellipse cx="860" cy="200" rx="130" ry="36"/></g>"""
    + tree_kadamba(120, 0.8) + tree_kadamba(980, 0.75).replace("#2f8f3a", "#2a7a36") + """</svg>""",
    mid="""<svg class="bg-svg" style="top:1130px;height:790px" viewBox="0 0 1080 790"><rect width="1080" height="330" fill="#2f9bd6"/>
<path d="M0 40 Q90 10 180 40 T360 40 T540 40 T720 40 T900 40 T1080 40 V90 H0Z" fill="#6ccbf2"/>
<path d="M0 150 Q120 120 240 150 T480 150 T720 150 T960 150 T1200 150 V200 H0Z" fill="#59b9e8" opacity="0.8"/>
<path d="M0 320 H1080 V790 H0Z" fill="#c9a06a"/><path d="M0 320 H1080 V350 H0Z" fill="#a98150"/></svg>""",
    front="""<svg class="bg-svg" style="top:1530px;height:390px" viewBox="0 0 1080 390"><rect y="210" width="1080" height="180" fill="#b88b58"/>
<g fill="#d8a96d" stroke="#8a5f2e" stroke-width="4"><rect x="0" y="150" width="1080" height="60"/><rect x="0" y="210" width="1080" height="40"/></g>
<g fill="#ffb02e"><ellipse cx="120" cy="140" rx="44" ry="20"/><ellipse cx="540" cy="140" rx="44" ry="20"/><ellipse cx="960" cy="140" rx="44" ry="20"/></g>
<g fill="#ffe27a"><path d="M120 122 C100 94 120 74 120 54 C140 74 140 94 120 122Z"/><path d="M540 122 C520 94 540 74 540 54 C560 74 560 94 540 122Z"/><path d="M960 122 C940 94 960 74 960 54 C980 74 980 94 960 122Z"/></g></svg>""",
)

THEMES["govardhan"] = dict(
    sky="linear-gradient(#5cc6ff 0%, #a9e6ff 56%, #e3f7ff 76%)",
    back="""<svg class="bg-svg" id="clouds" style="top:80px;height:1250px" viewBox="0 0 1080 1250">
<g fill="#fff" opacity="0.95"><ellipse cx="190" cy="110" rx="120" ry="44"/><ellipse cx="880" cy="190" rx="130" ry="46"/><ellipse cx="940" cy="160" rx="80" ry="48"/></g>
<path d="M-300 1250 L-300 820 C0 480 300 300 540 250 C780 300 1080 480 1380 820 L1380 1250 Z" fill="#7a8f57"/>
<path d="M-100 1250 L-100 920 C200 640 420 420 560 390 C720 420 900 640 1180 920 L1180 1250 Z" fill="#5f7a3f"/>
<g fill="#2f6b34"><circle cx="330" cy="470" r="34"/><circle cx="420" cy="430" r="30"/><circle cx="660" cy="420" r="32"/><circle cx="760" cy="470" r="36"/><circle cx="540" cy="380" r="28"/></g></svg>""",
    mid=hills("#84cc62", "#5eb74f"),
    front=bushes("#3fa34a", "#2a7a35"),
)

THEMES["exam_hall"] = dict(
    sky="linear-gradient(#a8c443 0%, #93b236 60%, #86a52f 100%)",
    back="""<svg class="bg-svg" id="clouds" style="top:120px;height:800px" viewBox="0 0 1080 800">
<rect x="60" y="40" width="360" height="250" rx="6" fill="#e9f6ff" stroke="#5a7a2a" stroke-width="10"/>
<path d="M240 40 V290 M60 165 H420" stroke="#5a7a2a" stroke-width="8"/>
<circle cx="860" cy="130" r="86" fill="#ffffff" stroke="#3a3a3a" stroke-width="10"/>
<path d="M860 130 V80 M860 130 L900 150" stroke="#3a3a3a" stroke-width="8" stroke-linecap="round"/>
<rect x="640" y="300" width="360" height="200" fill="#c99a5b" stroke="#6b4423" stroke-width="8"/>
<rect x="670" y="326" width="140" height="64" fill="#fff"/><rect x="830" y="326" width="140" height="64" fill="#ffe27a"/>
<rect x="670" y="410" width="140" height="64" fill="#ffd0d0"/><rect x="830" y="410" width="140" height="64" fill="#fff"/>
</svg>""",
    mid="""<svg class="bg-svg" style="top:1180px;height:740px" viewBox="0 0 1080 740"><rect width="1080" height="740" fill="#d8c6a0"/>
<rect width="1080" height="46" fill="#6f8a2a"/><g stroke="#bda97e" stroke-width="4"><path d="M0 170 H1080 M0 320 H1080 M0 500 H1080"/></g></svg>""",
    front="""<svg class="bg-svg" style="top:1440px;height:480px" viewBox="0 0 1080 480">
<rect x="0" y="60" width="1080" height="110" fill="#2f5fd0" stroke="#173a8c" stroke-width="8"/>
<rect x="0" y="170" width="1080" height="310" fill="#b78a55" stroke="#6b4423" stroke-width="8"/>
<g transform="rotate(-6 300 110)"><rect x="150" y="62" width="300" height="86" fill="#ffffff" stroke="#9aa3b8" stroke-width="4"/>
<g stroke="#9aa3b8" stroke-width="4"><path d="M170 86 H430 M170 108 H400 M170 130 H420"/></g></g>
<rect x="760" y="70" width="14" height="76" rx="7" fill="#e2453c"/><rect x="790" y="70" width="14" height="76" rx="7" fill="#1f5fbf"/></svg>""",
)

THEMES["car"] = dict(
    shade=0.08,
    sky="linear-gradient(#070b24 0%, #141a44 45%, #241f40 75%)",
    back="""<svg class="bg-svg" id="clouds" style="top:0px;height:1500px" viewBox="0 0 1080 1500">
<defs>
<linearGradient id="car-win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1238"/><stop offset="1" stop-color="#2b2a63"/></linearGradient>
<linearGradient id="car-seat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4d37"/><stop offset="1" stop-color="#4a2c20"/></linearGradient>
<radialGradient id="car-dome" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#fff2c0" stop-opacity="0.75"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></radialGradient>
<filter id="car-blur"><feGaussianBlur stdDeviation="9"/></filter>
</defs>
<rect width="1080" height="1500" fill="#1a1530"/>
<rect x="70" y="280" width="940" height="460" rx="40" fill="url(#car-win)" stroke="#2c2744" stroke-width="22"/>
<g filter="url(#car-blur)" opacity="0.95">
<circle cx="150" cy="590" r="34" fill="#ffb347"/><circle cx="270" cy="540" r="24" fill="#ff6b6b"/><circle cx="400" cy="610" r="40" fill="#ffe27a"/>
<circle cx="560" cy="560" r="28" fill="#7fd1ff"/><circle cx="700" cy="620" r="38" fill="#ffb347"/><circle cx="850" cy="550" r="30" fill="#ff6b6b"/>
<circle cx="950" cy="610" r="26" fill="#9ef0b4"/></g>
<path d="M70 690 H1010 V740 H70Z" fill="#0d0a1e" opacity="0.8"/>
<path d="M300 150 H780 L900 700 H180 Z" fill="url(#car-dome)"/>
<rect x="400" y="160" width="280" height="44" rx="22" fill="#fff6d0"/>
<rect x="0" y="760" width="1080" height="740" fill="#2a1d24"/>
<rect x="30" y="800" width="1020" height="700" rx="70" fill="url(#car-seat)"/>
<g stroke="#3a2118" stroke-width="7" opacity="0.8"><path d="M360 830 V1500 M720 830 V1500"/></g>
<g fill="#fff" opacity="0.07"><ellipse cx="200" cy="1000" rx="110" ry="260"/><ellipse cx="880" cy="1000" rx="110" ry="260"/></g></svg>""",
    mid="",
    front="",
    over="""<svg class="bg-svg" style="top:1430px;height:490px" viewBox="0 0 1080 490">
<defs><linearGradient id="car-cush" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a40"/><stop offset="1" stop-color="#55331f"/></linearGradient></defs>
<rect x="0" y="40" width="1080" height="450" fill="url(#car-cush)"/><rect x="0" y="40" width="1080" height="48" rx="22" fill="#9a6849"/>
<g stroke="#4a2c1c" stroke-width="7"><path d="M360 88 V490 M720 88 V490"/></g></svg>""",
)

KRISHNA_ORDER = ["vrindavan", "gokul", "yamuna", "govardhan", "temple", "park"]

ORDER = KRISHNA_ORDER


def pick(name, title):
    if name in THEMES:
        return name
    return ORDER[sum(map(ord, title)) % len(ORDER)]


# ---------------------------------------------------------------------------------------------------------------
# Painterly old-style Vrindavan scenes (own art, inspired by the soft forest/meadow look Sagar likes).
# Each theme: sky css, `back` = a full-canvas SVG behind the characters, `front` = grass/flowers in front of the feet.
# ---------------------------------------------------------------------------------------------------------------
import random as _random


def _grass(seed, y0, y1, n, colors):
    r = _random.Random(seed)
    out = []
    for _ in range(n):
        x = r.randint(-20, 1100)
        y = r.randint(y0, y1)
        h = r.randint(26, 70)
        c = r.choice(colors)
        out.append(f'<path d="M{x} {y} Q{x + r.randint(-14, 14)} {y - h * 0.6:.0f} {x + r.randint(-18, 18)} {y - h}" stroke="{c}" stroke-width="{r.randint(4, 8)}" fill="none" stroke-linecap="round"/>')
    return "".join(out)


def _flowers(seed, y0, y1, n, cols):
    r = _random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.randint(10, 1070), r.randint(y0, y1)
        c = r.choice(cols)
        rad = r.randint(7, 13)
        out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{rad * 0.38:.1f}" fill="#fff6c8"/>')
    return "".join(out)


def _tree(x, base, h, w, canopy="#3f9a45", trunk="#7a4a26", lean=0):
    top = base - h
    blobs = "".join(
        f'<circle cx="{x + dx * w}" cy="{top + dy * w}" r="{rr * w}" fill="url(#cg)"/>'
        for dx, dy, rr in [(-0.9, 0.5, 0.95), (0.9, 0.55, 0.9), (0, -0.1, 1.15), (-0.5, -0.7, 0.8), (0.55, -0.8, 0.85), (0, 0.9, 0.8)]
    )
    return (f'<path d="M{x - w * 0.22} {base} Q{x - w * 0.12 + lean} {base - h * 0.5} {x - w * 0.1} {top + w * 0.5} L{x + w * 0.1} {top + w * 0.5} '
            f'Q{x + w * 0.14 + lean} {base - h * 0.5} {x + w * 0.24} {base} Z" fill="url(#tr)"/>' + blobs)


_DEFS = """<defs>
<radialGradient id="cg" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="#7fd16a"/><stop offset="0.6" stop-color="#3f9a45"/><stop offset="1" stop-color="#26703a"/></radialGradient>
<linearGradient id="tr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8b5a30"/><stop offset="0.5" stop-color="#6b3f1f"/><stop offset="1" stop-color="#4c2c14"/></linearGradient>
<linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd26a"/><stop offset="0.5" stop-color="#4fb04a"/><stop offset="1" stop-color="#2e8a3c"/></linearGradient>
<linearGradient id="gr2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fbf55"/><stop offset="1" stop-color="#2f8f3e"/></linearGradient>
<linearGradient id="pathg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1c27d"/><stop offset="1" stop-color="#d79a54"/></linearGradient>
<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd6ee"/><stop offset="1" stop-color="#2f9bd6"/></linearGradient>
<filter id="bl8"><feGaussianBlur stdDeviation="9"/></filter><filter id="bl4"><feGaussianBlur stdDeviation="4"/></filter><filter id="bl14"><feGaussianBlur stdDeviation="16"/></filter>
</defs>"""

_MIST_TREES = "".join(
    f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="0.8"/>'
    for x, y, rx, ry, c in [(120, 760, 150, 230, "#6fb59a"), (360, 720, 130, 260, "#79c0a2"), (620, 780, 160, 240, "#68ad94"),
                            (880, 730, 140, 270, "#7cc3a6"), (1040, 790, 130, 220, "#6fb59a")])

THEMES["meadow"] = dict(
    sky="linear-gradient(#59b8f2 0%, #a7defa 45%, #e7f7ff 62%)",
    back=_DEFS and f"""<svg class="bg-svg" style="top:0;height:1920px" viewBox="0 0 1080 1920">{_DEFS}
<g fill="#fff" opacity="0.95" id="clouds"><ellipse cx="220" cy="360" rx="150" ry="52"/><ellipse cx="310" cy="330" rx="90" ry="58"/><ellipse cx="160" cy="342" rx="70" ry="42"/>
<ellipse cx="860" cy="520" rx="170" ry="56"/><ellipse cx="950" cy="488" rx="100" ry="60"/><ellipse cx="780" cy="500" rx="80" ry="44"/></g>
<g filter="url(#bl8)">{_MIST_TREES}</g>
<g filter="url(#bl4)" opacity="0.9"><path d="M-40 1050 C200 930 420 960 600 1010 C800 940 980 950 1140 1030 L1140 1300 L-40 1300Z" fill="#8fd27a"/></g>
<path d="M-40 1130 C260 1050 520 1090 760 1130 C900 1150 1020 1140 1140 1120 L1140 1920 L-40 1920Z" fill="url(#gr)"/>
<path d="M360 1130 C470 1190 330 1250 420 1320 C520 1400 250 1470 360 1560 C440 1640 200 1700 260 1920 L760 1920 C720 1760 880 1700 780 1590 C700 1500 900 1450 780 1370 C680 1300 820 1240 700 1180 C640 1150 560 1140 480 1130Z" fill="url(#pathg)" opacity="0.95"/>
{_tree(70, 1330, 760, 140, lean=14)}{_tree(1030, 1280, 700, 130, lean=-14)}
<path d="M-40 1420 C200 1380 420 1410 600 1400 C800 1380 960 1410 1140 1400 L1140 1920 L-40 1920Z" fill="url(#gr2)" opacity="0.55"/>
</svg>""",
    mid="",
    front=f"""<svg class="bg-svg" style="top:1380px;height:540px" viewBox="0 0 1080 540">
<path d="M-40 150 C200 110 420 150 640 125 C820 105 980 145 1140 120 L1140 540 L-40 540Z" fill="url(#gr)"/>
<g>{_grass(3, 150, 520, 120, ["#2e8a3c", "#3fa04a", "#58b84f", "#237a35"])}</g>{_flowers(7, 200, 500, 16, ["#ff7eb6", "#ffd24d", "#ffffff", "#ff9d5c"])}</svg>""".replace("<svg", "<svg", 1),
)
THEMES["meadow"]["front"] = THEMES["meadow"]["front"].replace('<svg class="bg-svg"', '<svg class="bg-svg"', 1)

THEMES["forest"] = dict(
    sky="linear-gradient(#b8dccf 0%, #d7efe3 50%, #e8f6ee 70%)",
    back=f"""<svg class="bg-svg" style="top:0;height:1920px" viewBox="0 0 1080 1920">{_DEFS}
<rect width="1080" height="1920" fill="#cfe9dc"/>
<g filter="url(#bl14)" opacity="0.9"><rect x="80" y="200" width="120" height="1100" fill="#6aa58a"/><rect x="300" y="100" width="90" height="1100" fill="#7bb79b"/><rect x="560" y="150" width="110" height="1100" fill="#5f9c84"/>
<rect x="820" y="80" width="100" height="1100" fill="#78b499"/><ellipse cx="540" cy="260" rx="620" ry="280" fill="#8fc7ac"/></g>
<g fill="#fff" opacity="0.28" filter="url(#bl8)"><polygon points="240,0 380,0 700,1300 420,1300"/><polygon points="620,0 720,0 1000,1250 800,1250"/></g>
<g filter="url(#bl4)"><rect x="-30" y="0" width="190" height="1500" fill="url(#tr)"/><rect x="900" y="0" width="210" height="1500" fill="url(#tr)"/></g>
<path d="M-40 1180 C260 1110 520 1150 760 1180 C900 1195 1020 1185 1140 1170 L1140 1920 L-40 1920Z" fill="url(#gr)"/>
<path d="M-40 1400 C200 1360 420 1390 600 1380 C800 1360 960 1390 1140 1380 L1140 1920 L-40 1920Z" fill="url(#gr2)" opacity="0.6"/>
</svg>""",
    mid="",
    front=THEMES["meadow"]["front"],
)

THEMES["pond"] = dict(
    sky="linear-gradient(#a9d8f0 0%, #d8f0f6 55%, #eef9f4 75%)",
    back=f"""<svg class="bg-svg" style="top:0;height:1920px" viewBox="0 0 1080 1920">{_DEFS}
<rect width="1080" height="1920" fill="#d6eef5"/>
<g fill="#fff" opacity="0.9" id="clouds"><ellipse cx="260" cy="420" rx="160" ry="50"/><ellipse cx="780" cy="560" rx="150" ry="48"/></g>
<g filter="url(#bl8)">{_MIST_TREES}</g>
{_tree(110, 1150, 800, 150, lean=10)}{_tree(990, 1150, 760, 140, lean=-10)}
<path d="M-40 1100 C260 1060 520 1090 760 1070 C900 1060 1020 1080 1140 1070 L1140 1920 L-40 1920Z" fill="url(#gr)"/>
<ellipse cx="540" cy="1280" rx="640" ry="190" fill="url(#wat)"/>
<g stroke="#fff" stroke-width="5" opacity="0.5" fill="none" stroke-linecap="round"><path d="M200 1250 Q260 1236 320 1250"/><path d="M600 1300 Q680 1284 760 1300"/><path d="M380 1340 Q450 1326 520 1340"/><path d="M780 1240 Q840 1226 900 1240"/></g>
<path d="M-40 1450 C200 1410 420 1440 600 1430 C800 1410 960 1440 1140 1430 L1140 1920 L-40 1920Z" fill="url(#gr2)"/>
</svg>""",
    mid="",
    front=THEMES["meadow"]["front"],
)

KRISHNA_ORDER = ["meadow", "forest", "pond"] + KRISHNA_ORDER
ORDER = KRISHNA_ORDER


# ---- ghar: old Vrindavan mud-hut room (indoor scenes: ghar ka scene) ---------------------------------
def _marigold(y, x0=0, x1=1080, n=18, sag=46):
    pts = []
    for i in range(n):
        t = i / (n - 1)
        x = x0 + (x1 - x0) * t
        yy = y + sag * 4 * t * (1 - t)
        c = "#ffb42a" if i % 2 else "#ff8a1f"
        pts.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="15" fill="{c}"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="6" fill="#ffe58a"/>')
    return f'<path d="M{x0} {y} Q{(x0 + x1) / 2} {y + sag * 2} {x1} {y}" stroke="#4a8a3a" stroke-width="4" fill="none"/>' + "".join(pts)


def _pot(x, y, s=1.0, c1="#c9703a", c2="#9a4a22"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="62" ry="14" fill="#00000030"/>'
            f'<path d="M-46 -20 C-84 -70 -70 -150 -22 -168 L22 -168 C70 -150 84 -70 46 -20 Z" fill="{c1}" stroke="{c2}" stroke-width="4"/>'
            f'<ellipse cx="0" cy="-168" rx="26" ry="8" fill="{c2}"/><path d="M-60 -92 Q0 -70 60 -92" stroke="{c2}" stroke-width="5" fill="none"/>'
            f'<path d="M-52 -120 Q0 -100 52 -120" stroke="#f0c890" stroke-width="4" fill="none"/></g>')


THEMES["ghar"] = dict(
    sky="#d9b185",
    back=f"""<svg class="bg-svg" style="top:0;height:1920px" viewBox="0 0 1080 1920">{_DEFS}
<defs><linearGradient id="wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d3a6"/><stop offset="1" stop-color="#dcae78"/></linearGradient>
<linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c58a52"/><stop offset="1" stop-color="#a86c3a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe9a0" stop-opacity="0.95"/><stop offset="1" stop-color="#ffd060" stop-opacity="0"/></radialGradient>
<linearGradient id="out" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe6f8"/><stop offset="0.55" stop-color="#e7f7ff"/><stop offset="0.56" stop-color="#7fd26a"/><stop offset="1" stop-color="#3f9a45"/></linearGradient></defs>
<rect width="1080" height="1920" fill="url(#wl)"/>
<g stroke="#c89860" stroke-width="3" opacity="0.35"><path d="M60 300 Q140 330 220 296"/><path d="M700 220 Q780 250 860 214"/><path d="M300 640 Q400 668 480 636"/><path d="M880 760 Q960 790 1040 754"/><path d="M80 900 Q170 926 250 894"/></g>
<rect x="0" y="0" width="1080" height="150" fill="#6b3f1f"/><g stroke="#4c2c14" stroke-width="6"><path d="M0 40 H1080"/><path d="M0 100 H1080"/></g>
<rect x="0" y="150" width="1080" height="22" fill="#4c2c14"/>
<path d="M700 1180 L700 600 Q700 470 820 470 Q940 470 940 600 L940 1180 Z" fill="#3a2414"/>
<path d="M716 1170 L716 604 Q716 490 820 490 Q924 490 924 604 L924 1170 Z" fill="url(#out)"/>
<ellipse cx="800" cy="860" rx="110" ry="40" fill="#5fbf55" opacity="0.8"/><circle cx="880" cy="760" r="60" fill="#3f9a45"/><rect x="866" y="760" width="22" height="200" fill="#6b3f1f"/>
<path d="M700 1180 L700 600 Q700 470 820 470 Q940 470 940 600 L940 1180" fill="none" stroke="#8a5528" stroke-width="14"/>
<rect x="110" y="420" width="190" height="260" rx="16" fill="#8a5528"/><path d="M126 668 L126 480 Q126 440 205 440 Q284 440 284 480 L284 668 Z" fill="#4a2a14"/>
<circle cx="205" cy="560" r="130" fill="url(#glow)"/><path d="M178 640 Q205 600 232 640 Z" fill="#c9703a"/><path d="M205 636 Q192 612 205 584 Q218 612 205 636Z" fill="#ffb02a"/><path d="M205 630 Q198 614 205 600 Q212 614 205 630Z" fill="#fff0a0"/>
{_marigold(220, 20, 1060, 20, 60)}
<rect x="20" y="1000" width="170" height="20" fill="#6b3f1f"/><g>{_pot(70, 1000, 0.5)}{_pot(142, 1000, 0.42, "#d98a4a", "#a85a28")}</g>
<rect x="0" y="1180" width="1080" height="740" fill="url(#fl)"/>
<rect x="0" y="1170" width="1080" height="24" fill="#8a5528"/>
<path d="M120 1560 L960 1560 L1040 1800 L40 1800 Z" fill="#e8c27a" opacity="0.9"/><g stroke="#c9953f" stroke-width="5" opacity="0.7"><path d="M150 1600 H950"/><path d="M130 1650 H970"/><path d="M110 1700 H990"/><path d="M90 1750 H1010"/></g>
</svg>""",
    mid="",
    front=f"""<svg class="bg-svg" style="top:1500px;height:420px" viewBox="0 0 1080 420">{_DEFS}
{_pot(70, 400, 0.9)}{_pot(1010, 410, 1.05, "#d98a4a", "#a85a28")}
<ellipse cx="540" cy="460" rx="700" ry="80" fill="#8a5528" opacity="0.5"/></svg>""",
)
KRISHNA_ORDER = ["ghar"] + KRISHNA_ORDER
ORDER = KRISHNA_ORDER


# ---- bazaar: old Vrindavan market lane (mela / mall / market / shopping scenes) ----------------------
def _stall(x, w, awn1, awn2, goods):
    stripes = "".join(
        f'<path d="M{x + i * w / 6} 760 L{x + (i + 1) * w / 6} 760 L{x + (i + 1) * w / 6 + 6} 830 Q{x + (i + 0.5) * w / 6} 850 {x + i * w / 6 - 6} 830 Z" fill="{awn1 if i % 2 else awn2}"/>'
        for i in range(6))
    return (f'<rect x="{x}" y="830" width="{w}" height="360" fill="#8a5528"/><rect x="{x + 14}" y="850" width="{w - 28}" height="190" fill="#4a2a14"/>'
            f'<rect x="{x - 6}" y="1030" width="{w + 12}" height="30" fill="#b87a45"/>{stripes}'
            f'<rect x="{x - 4}" y="750" width="{w + 8}" height="14" fill="#6b3f1f"/>{goods}')


def _goods(x, w, cols):
    out = []
    for i in range(7):
        cx = x + 40 + i * (w - 80) / 6
        out.append(f'<circle cx="{cx:.0f}" cy="1000" r="26" fill="{cols[i % len(cols)]}"/><circle cx="{cx - 8:.0f}" cy="992" r="7" fill="#ffffff66"/>')
    return "".join(out)


THEMES["bazaar"] = dict(
    sky="linear-gradient(#ffb36b 0%, #ffd9a0 40%, #fff0d0 62%)",
    back=f"""<svg class="bg-svg" style="top:0;height:1920px" viewBox="0 0 1080 1920">{_DEFS}
<g fill="#fff" opacity="0.8" id="clouds"><ellipse cx="240" cy="330" rx="160" ry="46"/><ellipse cx="820" cy="470" rx="150" ry="44"/></g>
<g filter="url(#bl8)" opacity="0.8"><ellipse cx="200" cy="700" rx="200" ry="150" fill="#e0b48a"/><ellipse cx="900" cy="680" rx="210" ry="170" fill="#d9a87c"/></g>
{_stall(20, 460, "#e8452c", "#ffd24d", _goods(20, 460, ["#ff9d2a", "#e8452c", "#ffd24d", "#7fd26a"]))}
{_stall(600, 460, "#2f9bd6", "#ffffff", _goods(600, 460, ["#c9703a", "#ffb02a", "#e85a8a", "#9a4a22"]))}
<g stroke="#4a2a14" stroke-width="3"><path d="M0 250 Q540 330 1080 250" fill="none"/></g>
{"".join(f'<path d="M{60 + i * 100} {262 + (i % 5) * 4 + 22 * (1 - abs(i - 5) / 5)} l22 0 l-11 44 Z" fill="{["#e8452c", "#ffd24d", "#2f9bd6", "#7fd26a", "#e85a8a"][i % 5]}"/>' for i in range(11))}
<g>{"".join(f'<g transform="translate({90 + i * 240} {560})"><line x1="0" y1="-110" x2="0" y2="-40" stroke="#4a2a14" stroke-width="3"/><rect x="-30" y="-40" width="60" height="70" rx="22" fill="#ff8a1f"/><circle cx="0" cy="-5" r="40" fill="url(#glow)"/></g>' for i in range(4))}</g>
<rect x="0" y="1180" width="1080" height="740" fill="url(#pathg)"/>
<path d="M-40 1330 C240 1300 520 1330 760 1310 C900 1300 1020 1320 1140 1310" stroke="#b9803f" stroke-width="6" fill="none" opacity="0.5"/>
<path d="M-40 1520 C240 1490 520 1520 760 1500 C900 1490 1020 1510 1140 1500" stroke="#b9803f" stroke-width="6" fill="none" opacity="0.4"/>
</svg>""",
    mid="",
    front=f"""<svg class="bg-svg" style="top:1560px;height:360px" viewBox="0 0 1080 360">{_DEFS}
{_pot(70, 350, 0.9)}{_pot(1010, 360, 1.0, "#d98a4a", "#a85a28")}</svg>""",
)
KRISHNA_ORDER = ["bazaar"] + KRISHNA_ORDER
ORDER = KRISHNA_ORDER
