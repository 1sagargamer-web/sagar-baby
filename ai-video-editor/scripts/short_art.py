"""Animated art library for the faceless Shorts (all drawn by us as SVG + GSAP, no footage, nothing copied).
ART[name] = (svg_inner, js). The SVG has viewBox 0 0 700 700. In js these exist: tl (gsap timeline), T (scene start, s),
D (scene length, s), q(sel) / qa(sel) (scene-scoped querySelector / All), rng() (deterministic 0..1).
Add a new entry whenever a new experiment / idea needs a picture; the library grows every day."""

ART = {}

# ---------------------------------------------------------------- generic: bubbling flask (hook scenes)
ART["flask"] = ("""
<defs><linearGradient id="lq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58e6ff"/><stop offset="1" stop-color="#2f7bff"/></linearGradient>
<clipPath id="fc"><path d="M290 180 L290 330 L150 560 Q130 610 190 620 L510 620 Q570 610 550 560 L410 330 L410 180 Z"/></clipPath></defs>
<g class="fl"><rect x="150" y="360" width="400" height="270" fill="url(#lq)" clip-path="url(#fc)" class="liq"/>
<path d="M290 180 L290 330 L150 560 Q130 610 190 620 L510 620 Q570 610 550 560 L410 330 L410 180 Z" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>
<rect x="272" y="160" width="156" height="30" rx="12" fill="#fff"/></g><g class="bb"></g>""",
"""
const g=q('.bb');for(let i=0;i<14;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('r',8+rng()*14);c.setAttribute('cx',230+rng()*240);c.setAttribute('cy',600);c.setAttribute('fill','rgba(255,255,255,.75)');g.appendChild(c);
tl.fromTo(c,{y:0,opacity:0},{y:-(260+rng()*160),opacity:1,duration:1.4,ease:'none',repeat:Math.ceil(D/1.4),yoyo:false},T+rng()*1.2);}
tl.fromTo(q('.fl'),{scale:.6,opacity:0,transformOrigin:'350px 400px'},{scale:1,opacity:1,duration:.5,ease:'back.out(2)'},T);""")

# ---------------------------------------------------------------- science 1: baking soda + vinegar volcano
ART["volcano"] = ("""
<path d="M60 640 L270 300 Q350 250 430 300 L640 640 Z" fill="#7a4a2b"/><path d="M270 300 Q350 330 430 300 Q350 240 270 300Z" fill="#3b2415"/>
<g class="foam"></g><text x="350" y="60" text-anchor="middle" font-size="40" fill="#ffd9a0" font-weight="700">बेकिंग सोडा + सिरका = CO₂ गैस</text>""",
"""
const f=q('.foam');const N=26;
for(let i=0;i<N;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');const r=18+rng()*26;c.setAttribute('r',r);c.setAttribute('cx',350+(rng()-.5)*60);c.setAttribute('cy',290);c.setAttribute('fill',i%3?'#ff6a2b':'#ffb347');f.appendChild(c);
const dx=(rng()-.5)*420,dy=-(80+rng()*170),fall=330+rng()*200;
tl.fromTo(c,{x:0,y:0,opacity:0,scale:.3},{x:dx*.55,y:dy,opacity:1,scale:1,duration:.7,ease:'power2.out'},T+.8+i*.12);
tl.to(c,{x:dx,y:fall,duration:1.6,ease:'power1.in'},T+1.5+i*.12);}
tl.fromTo(q('path'),{scale:.9,transformOrigin:'350px 640px'},{scale:1,duration:.5,ease:'back.out(2)'},T);""")

# ---------------------------------------------------------------- science 2: density tower
ART["density"] = ("""
<g transform="translate(-110 0)">
<rect x="180" y="150" width="240" height="460" rx="26" fill="rgba(255,255,255,.08)"/>
<rect class="l1" x="192" y="610" width="216" height="0" fill="#e08a00"/><rect class="l2" x="192" y="610" width="216" height="0" fill="#37d67a"/>
<rect class="l3" x="192" y="610" width="216" height="0" fill="#3d8bff"/><rect class="l4" x="192" y="610" width="216" height="0" fill="#ffe14d"/>
<rect x="180" y="150" width="240" height="460" rx="26" fill="none" stroke="#fff" stroke-width="12"/>
<g font-size="38" font-weight="700" fill="#fff"><text class="t1" x="450" y="560" opacity="0">शहद (सबसे भारी)</text><text class="t2" x="450" y="470" opacity="0">साबुन</text>
<text class="t3" x="450" y="380" opacity="0">पानी</text><text class="t4" x="450" y="290" opacity="0">तेल (सबसे हल्का)</text></g></g>""",
"""
const hs=[[1,90,520],[2,90,430],[3,90,340],[4,90,250]];
let b=610;const col=[ '#e08a00','#37d67a','#3d8bff','#ffe14d'];
[[1,520],[2,430],[3,340],[4,250]].forEach(([k,top],i)=>{const h=90+(k==4?0:0);
tl.to(q('.l'+k),{attr:{y:top,height:90},duration:.9,ease:'power2.out'},T+.4+i*1.1);
tl.to(q('.t'+k),{opacity:1,duration:.3},T+.9+i*1.1);});
""")

# ---------------------------------------------------------------- science 3: egg in fresh vs salt water
ART["egg"] = ("""
<g><rect x="60" y="260" width="250" height="360" rx="24" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="10"/>
<rect x="390" y="260" width="250" height="360" rx="24" fill="rgba(120,190,255,.55)" stroke="#fff" stroke-width="10"/></g>
<g class="salt"></g><ellipse class="e1" cx="185" cy="100" rx="42" ry="56" fill="#f4e3c1"/><ellipse class="e2" cx="515" cy="100" rx="42" ry="56" fill="#f4e3c1"/>
<text x="185" y="680" text-anchor="middle" font-size="40" fill="#fff" font-weight="700">सादा पानी</text><text x="515" y="680" text-anchor="middle" font-size="40" fill="#ffd34d" font-weight="700">नमक वाला पानी</text>""",
"""
const s=q('.salt');for(let i=0;i<22;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('r',4+rng()*3);c.setAttribute('cx',410+rng()*210);c.setAttribute('cy',150);c.setAttribute('fill','#fff');s.appendChild(c);
tl.fromTo(c,{y:0,opacity:1},{y:150+rng()*300,opacity:0,duration:1.6,ease:'power1.in'},T+.4+i*.07);}
tl.fromTo(q('.e1'),{y:0},{y:470,duration:1.4,ease:'power2.in'},T+1.2);tl.fromTo(q('.e2'),{y:0},{y:290,duration:1.4,ease:'power2.out'},T+1.2);
tl.to(q('.e2'),{y:'+=14',duration:.9,yoyo:true,repeat:5,ease:'sine.inOut'},T+2.7);""")

# ---------------------------------------------------------------- science 4: static balloon bends water
ART["static"] = ("""
<rect x="90" y="60" width="150" height="40" rx="14" fill="#9aa7b4"/><rect x="150" y="98" width="30" height="40" fill="#9aa7b4"/>
<path class="st" d="M165 140 L165 640" stroke="#4fb8ff" stroke-width="16" fill="none" stroke-linecap="round"/>
<g class="bal"><ellipse cx="0" cy="0" rx="96" ry="120" fill="#ff4d6d"/><path d="M-14 120 L14 120 L0 140Z" fill="#ff4d6d"/><ellipse cx="-34" cy="-44" rx="20" ry="34" fill="rgba(255,255,255,.4)"/><text x="0" y="14" text-anchor="middle" font-size="64" font-weight="800" fill="#fff">− − −</text></g>
""",
"""
const st=q('.st'),bal=q('.bal');const o={x:560,b:0};
gsap.set(bal,{x:560,y:300});
function upd(){const bend=o.b*(560-300)*.55;st.setAttribute('d','M165 140 Q'+(165+bend*.2)+' 340 '+(165+bend)+' 640');}
tl.to(o,{b:0,duration:.01},T);
tl.to(o,{x:300,duration:1.4,ease:'power2.inOut',onUpdate:()=>{gsap.set(bal,{x:o.x});}},T+.8);
tl.to(o,{b:1,duration:1.4,ease:'power2.inOut',onUpdate:upd},T+.8);
tl.to(o,{x:560,b:0,duration:1.2,ease:'power2.inOut',onUpdate:()=>{gsap.set(bal,{x:o.x});upd();}},T+D-1.6);""")

# ---------------------------------------------------------------- science 5: water stays in the upside-down glass
ART["glass"] = ("""
<g class="gl"><rect class="w" x="252" y="192" width="196" height="256" fill="#43b3ff"/><rect x="250" y="190" width="200" height="260" rx="14" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="10"/>
<rect class="card" x="236" y="178" width="228" height="12" rx="4" fill="#fff6d6"/></g>
<g class="ar" opacity="0" fill="#ffd34d"><path d="M350 600 L310 540 L340 540 L340 480 L360 480 L360 540 L390 540Z"/><path d="M200 600 L170 550 L192 550 L192 500 L208 500 L208 550 L230 550Z"/><path d="M500 600 L470 550 L492 550 L492 500 L508 500 L508 550 L530 550Z"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" fill="#ffd34d" font-weight="700">हवा का दबाव नीचे से ऊपर धक्का देता है</text>""",
"""
const gl=q('.gl');gsap.set(gl,{svgOrigin:'350px 320px'});
tl.to(gl,{rotation:180,duration:1.5,ease:'power2.inOut'},T+.9);
tl.to(q('.ar'),{opacity:1,duration:.5},T+2.6);
tl.fromTo(q('.ar'),{y:0},{y:-18,duration:.5,yoyo:true,repeat:5,ease:'sine.inOut'},T+2.6);""")

# ---------------------------------------------------------------- psychology: brain / head hook
ART["head"] = ("""
<defs><radialGradient id="gl2"><stop offset="0" stop-color="#ff3b3b" stop-opacity=".9"/><stop offset="1" stop-color="#ff3b3b" stop-opacity="0"/></radialGradient></defs>
<circle class="glow" cx="350" cy="320" r="300" fill="url(#gl2)"/>
<path d="M350 90 C210 90 140 200 160 310 C170 370 140 400 150 450 C160 500 220 490 250 500 L250 620 L440 620 L440 500 C520 470 560 400 550 300 C540 180 470 90 350 90Z" fill="#1c1c1f" stroke="#ff3b3b" stroke-width="10"/>
<g class="dots" fill="#ff6b6b"></g>""",
"""
const g=q('.dots');for(let i=0;i<18;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('r',6+rng()*6);c.setAttribute('cx',230+rng()*220);c.setAttribute('cy',150+rng()*230);g.appendChild(c);
tl.fromTo(c,{opacity:0,scale:0,transformOrigin:'center'},{opacity:1,scale:1,duration:.4,ease:'back.out(3)'},T+.3+i*.12);tl.to(c,{opacity:.3,duration:.6,yoyo:true,repeat:6},T+1.5+rng());}
tl.fromTo(q('.glow'),{scale:.7,opacity:0,transformOrigin:'350px 320px'},{scale:1,opacity:1,duration:1.2,ease:'power2.out'},T);
tl.to(q('.glow'),{scale:1.08,duration:.9,yoyo:true,repeat:8,ease:'sine.inOut',transformOrigin:'350px 320px'},T+1.3);""")

# ---------------------------------------------------------------- psychology 1: spotlight effect
ART["spotlight"] = ("""
<defs><radialGradient id="sp"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
<g class="crowd" fill="#2a2a2e"></g><circle class="spot" cx="350" cy="420" r="230" fill="url(#sp)" opacity="0"/>
<g class="me"><circle cx="350" cy="330" r="42" fill="#ff5b5b"/><rect x="305" y="378" width="90" height="140" rx="30" fill="#ff5b5b"/></g>
<g class="eyes" fill="#ffd34d"></g>""",
"""
const cr=q('.crowd'),ns='http://www.w3.org/2000/svg';
[[90,520],[190,560],[510,560],[610,520],[130,640],[570,640]].forEach(([x,y],i)=>{const g=document.createElementNS(ns,'g');
g.innerHTML='<circle cx="'+x+'" cy="'+(y-60)+'" r="30"/><rect x="'+(x-30)+'" y="'+(y-26)+'" width="60" height="90" rx="22"/>';cr.appendChild(g);
tl.fromTo(g,{opacity:0,y:30},{opacity:1,y:0,duration:.4},T+.2+i*.1);});
tl.to(q('.spot'),{opacity:1,duration:.6},T+.8);tl.to(q('.spot'),{attr:{r:70},duration:1.4,ease:'power2.inOut'},T+2.4);
tl.fromTo(q('.me'),{scale:1.25,transformOrigin:'350px 420px'},{scale:1,duration:1.4,ease:'power2.inOut'},T+2.4);""")

# ---------------------------------------------------------------- psychology 2: Zeigarnik (unfinished tasks)
ART["checklist"] = ("""
<g font-size="46" font-weight="700" fill="#fff"><g class="r1"><rect x="110" y="140" width="64" height="64" rx="12" fill="none" stroke="#fff" stroke-width="8"/><path class="k1" d="M124 172 L142 190 L168 150" stroke="#38e07b" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="80" stroke-dashoffset="80"/><rect x="210" y="165" width="380" height="14" rx="7" fill="#555"/></g>
<g class="r2"><rect x="110" y="270" width="64" height="64" rx="12" fill="none" stroke="#fff" stroke-width="8"/><path class="k2" d="M124 302 L142 320 L168 280" stroke="#38e07b" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="80" stroke-dashoffset="80"/><rect x="210" y="295" width="300" height="14" rx="7" fill="#555"/></g>
<g class="r3"><rect class="box3" x="110" y="400" width="64" height="64" rx="12" fill="none" stroke="#ff5b5b" stroke-width="8"/><rect x="210" y="425" width="340" height="14" rx="7" fill="#ff5b5b"/><text x="570" y="460" font-size="60">?</text></g>
<g class="r4" opacity="0"><circle class="ring" cx="350" cy="560" r="40" fill="none" stroke="#ff5b5b" stroke-width="8"/></g></g>""",
"""
tl.to(q('.k1'),{attr:{'stroke-dashoffset':0},duration:.5},T+.5);tl.to(q('.k2'),{attr:{'stroke-dashoffset':0},duration:.5},T+1.2);
tl.to(q('.box3'),{attr:{'stroke-width':14},duration:.5,yoyo:true,repeat:9,ease:'sine.inOut'},T+2);
tl.fromTo(q('.r3'),{x:-6},{x:6,duration:.08,yoyo:true,repeat:11},T+2.2);
tl.to(q('.r4'),{opacity:1,duration:.3},T+2.2);tl.fromTo(q('.ring'),{attr:{r:30},opacity:1},{attr:{r:150},opacity:0,duration:1.2,repeat:4,ease:'power1.out'},T+2.2);""")

# ---------------------------------------------------------------- psychology 3: Ben Franklin effect (favour -> liking)
ART["favour"] = ("""
<g class="a"><circle cx="170" cy="300" r="52" fill="#4fb8ff"/><rect x="120" y="360" width="100" height="170" rx="34" fill="#4fb8ff"/></g>
<g class="b"><circle cx="530" cy="300" r="52" fill="#ff9f43"/><rect x="480" y="360" width="100" height="170" rx="34" fill="#ff9f43"/></g>
<g class="bk" opacity="0"><rect x="260" y="150" width="180" height="120" rx="28" fill="#fff"/><path d="M350 245 L334 275 L372 255Z" fill="#fff"/><path d="M350 245c-70-40-30-85 0-55 30-30 70 15 0 55z" fill="#ff3b5c" transform="translate(0,-5) scale(1)"/></g>
<g class="gift" opacity="0"><rect x="300" y="450" width="100" height="80" fill="#ffd34d"/><rect x="340" y="450" width="20" height="80" fill="#ff3b5c"/><rect x="290" y="430" width="120" height="30" fill="#ffe27a"/></g>""",
"""
tl.fromTo(q('.a'),{x:-80,opacity:0},{x:0,opacity:1,duration:.5,ease:'back.out(2)'},T+.2);tl.fromTo(q('.b'),{x:80,opacity:0},{x:0,opacity:1,duration:.5,ease:'back.out(2)'},T+.4);
tl.fromTo(q('.gift'),{opacity:0,x:-190,y:0},{opacity:1,x:0,duration:.8,ease:'power2.out'},T+1.2);tl.to(q('.gift'),{x:190,duration:.9,ease:'power2.inOut'},T+2.3);
tl.fromTo(q('.bk'),{opacity:0,scale:0,transformOrigin:'350px 250px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+3.3);""")

# ---------------------------------------------------------------- psychology 4: Pratfall effect (small mistake = more likable)
ART["pratfall"] = ("""
<g class="p"><circle cx="300" cy="300" r="62" fill="#ff9f43"/><rect x="238" y="372" width="124" height="190" rx="40" fill="#ff9f43"/></g>
<g class="cup"><path d="M380 330 L470 330 L460 410 L390 410Z" fill="#fff"/><path d="M470 345 q40 0 36 30 q-4 24 -40 20" fill="none" stroke="#fff" stroke-width="10"/></g>
<path class="sp" d="M430 330 Q470 400 520 520 Q500 560 470 540 Q450 480 430 410Z" fill="#8a5a3c" opacity="0"/>
<g class="hr" opacity="0" fill="#ff3b5c"><path d="M520 180c-60-55-10-110 20-70 30-40 80 15 20 70z"/><path d="M590 260c-40-40-5-78 15-50 20-28 56 10 14 50z"/></g>""",
"""
tl.fromTo(q('.p'),{y:60,opacity:0},{y:0,opacity:1,duration:.5,ease:'back.out(2)'},T+.2);tl.fromTo(q('.cup'),{opacity:0},{opacity:1,duration:.3},T+.4);
tl.to(q('.cup'),{rotation:55,transformOrigin:'430px 370px',duration:.6,ease:'power2.in'},T+1.4);tl.to(q('.sp'),{opacity:1,duration:.4},T+1.9);
tl.to(q('.p'),{rotation:-6,transformOrigin:'300px 560px',duration:.25,yoyo:true,repeat:3},T+1.6);
tl.fromTo(q('.hr'),{opacity:0,y:30},{opacity:1,y:0,duration:.7,ease:'back.out(3)'},T+3);tl.to(q('.hr'),{y:-14,duration:.6,yoyo:true,repeat:5,ease:'sine.inOut'},T+3.8);""")

# ---------------------------------------------------------------- psychology 5: peak-end rule
ART["peakend"] = ("""
<path d="M70 600 L630 600 M70 600 L70 140" stroke="#666" stroke-width="8" fill="none"/>
<path class="ln" d="M80 500 C140 460 170 520 230 440 C290 360 330 220 380 190 C430 160 470 330 520 360 C570 390 590 280 620 250" fill="none" stroke="#ff3b3b" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<circle class="pk" cx="380" cy="190" r="0" fill="#ffd34d"/><circle class="en" cx="620" cy="250" r="0" fill="#ffd34d"/>
<g font-size="40" font-weight="700" fill="#ffd34d"><text class="tp" x="380" y="140" text-anchor="middle" opacity="0">सबसे अच्छा पल</text><text class="te" x="610" y="210" text-anchor="end" opacity="0">आखिरी पल</text></g>""",
"""
tl.to(q('.ln'),{attr:{'stroke-dashoffset':0},duration:2.4,ease:'none'},T+.4);
tl.fromTo(q('.pk'),{attr:{r:0}},{attr:{r:20},duration:.4,ease:'back.out(3)'},T+1.7);tl.to(q('.tp'),{opacity:1,duration:.3},T+1.8);
tl.fromTo(q('.en'),{attr:{r:0}},{attr:{r:20},duration:.4,ease:'back.out(3)'},T+2.9);tl.to(q('.te'),{opacity:1,duration:.3},T+3);""")

# ---------------------------------------------------------------- outro: follow arrow
ART["follow"] = ("""
<circle class="c" cx="350" cy="320" r="170" fill="#ff3b3b"/><path d="M350 230 L350 410 M270 330 L350 410 L430 330" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round" class="ar"/>
<rect x="190" y="560" width="320" height="84" rx="42" fill="#fff"/><text x="350" y="618" text-anchor="middle" font-size="44" font-weight="800" fill="#d90429">FOLLOW</text>""",
"""
tl.fromTo(q('.c'),{scale:0,transformOrigin:'350px 320px'},{scale:1,duration:.6,ease:'back.out(2)'},T);tl.to(q('.ar'),{y:16,duration:.5,yoyo:true,repeat:9,ease:'sine.inOut'},T+.7);""")


# ================================================================ DAY 2 ART (21 Dec) ================================================
# ---------------------------------------------------------------- science: lava lamp (oil + water + fizz tablet)
ART["lava"] = ("""
<defs><clipPath id="jc"><rect x="200" y="120" width="300" height="470" rx="40"/></clipPath></defs>
<g clip-path="url(#jc)"><rect x="200" y="120" width="300" height="470" fill="#3d8bff"/><rect x="200" y="120" width="300" height="190" fill="#ffd34d"/>
<g class="bl"></g></g>
<rect x="200" y="120" width="300" height="470" rx="40" fill="none" stroke="#fff" stroke-width="12"/>
<text x="350" y="200" text-anchor="middle" font-size="40" font-weight="800" fill="#7a4a00">तेल</text><text x="350" y="660" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">तेल + पानी + फिज़ टैबलेट</text>""",
"""
const g=q('.bl');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<9;i++){const c=document.createElementNS(ns,'ellipse');const r=26+rng()*22;c.setAttribute('rx',r);c.setAttribute('ry',r*1.25);c.setAttribute('cx',250+rng()*200);c.setAttribute('cy',560);c.setAttribute('fill',i%2?'#ff5b3b':'#ff9f1c');g.appendChild(c);
const up=-(230+rng()*80);tl.fromTo(c,{y:0,opacity:0},{y:up,opacity:1,duration:2.2+rng(),ease:'sine.inOut',repeat:Math.ceil(D/3.2),yoyo:true},T+.5+i*.45);}
""")

# ---------------------------------------------------------------- science: milk + colours + soap
ART["milk"] = ("""
<circle cx="350" cy="330" r="270" fill="#fff" stroke="#ccd" stroke-width="12"/><circle cx="350" cy="330" r="240" fill="#fdfdf6"/>
<g class="dots"></g><text x="350" y="680" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">दूध + रंग + साबुन की एक बूँद</text>""",
"""
const g=q('.dots');const ns='http://www.w3.org/2000/svg';const cols=['#ff3b5c','#2f7bff','#2ecc71','#ffc107'];
const pos=[[290,270],[410,270],[290,390],[410,390]];
pos.forEach(([x,y],i)=>{const c=document.createElementNS(ns,'circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',26);c.setAttribute('fill',cols[i]);g.appendChild(c);
tl.fromTo(c,{scale:0,transformOrigin:x+'px '+y+'px'},{scale:1,duration:.4,ease:'back.out(3)'},T+.3+i*.2);
const dx=(x-350)*1.7,dy=(y-330)*1.7;
tl.to(c,{x:dx,y:dy,attr:{r:62},duration:2.2,ease:'power2.out'},T+2.0);
for(let k=0;k<4;k++){const s=document.createElementNS(ns,'circle');s.setAttribute('cx',x);s.setAttribute('cy',y);s.setAttribute('r',10+rng()*14);s.setAttribute('fill',cols[i]);s.setAttribute('opacity','.0');g.appendChild(s);
tl.fromTo(s,{x:0,y:0,opacity:0},{x:(rng()-.5)*220+dx*.9,y:(rng()-.5)*220+dy*.9,opacity:.8,duration:2.4,ease:'power2.out'},T+2.0+k*.15);}});
const dr=document.createElementNS(ns,'circle');dr.setAttribute('cx',350);dr.setAttribute('cy',60);dr.setAttribute('r',22);dr.setAttribute('fill','#7fd4ff');g.appendChild(dr);
tl.fromTo(dr,{y:0,opacity:0},{y:270,opacity:1,duration:.7,ease:'power2.in'},T+1.2);tl.to(dr,{opacity:0,duration:.2},T+1.95);
""")

# ---------------------------------------------------------------- science: elephant toothpaste foam
ART["foam"] = ("""
<path d="M270 330 L270 600 Q270 630 300 630 L400 630 Q430 630 430 600 L430 330 L400 250 L300 250Z" fill="rgba(255,255,255,.18)" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>
<g class="fm"></g><text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">एलीफेंट टूथपेस्ट: झाग का सैलाब</text>""",
"""
const g=q('.fm');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<46;i++){const c=document.createElementNS(ns,'circle');const r=24+rng()*22;c.setAttribute('r',r);c.setAttribute('cx',350+(rng()-.5)*70);c.setAttribute('cy',280);c.setAttribute('fill',['#ff4d6d','#ffffff','#7ad7ff'][i%3]);g.appendChild(c);
const hgt=-(20+i*3+rng()*30);const dx=(rng()-.5)*160+(i%2?60:-60)*(i/46);
tl.fromTo(c,{x:0,y:0,scale:0,opacity:0},{x:dx,y:hgt,scale:1,opacity:1,duration:.7,ease:'power2.out'},T+.9+i*.06);}
""")

# ---------------------------------------------------------------- science: invisible ink (lemon juice + heat)
ART["ink"] = ("""
<rect x="110" y="240" width="480" height="340" rx="14" fill="#f4e7c5" stroke="#d2bb85" stroke-width="8"/>
<text class="sec" x="350" y="430" text-anchor="middle" font-size="68" font-weight="800" fill="#7a3e00" opacity="0">विज्ञान जादू है!</text>
<g class="bulb"><circle cx="350" cy="110" r="52" fill="#ffd34d"/><rect x="326" y="158" width="48" height="34" rx="8" fill="#888"/></g>
<g class="lem"><ellipse cx="560" cy="120" rx="62" ry="46" fill="#ffe14d"/><path d="M620 120 q20 -8 18 -22" stroke="#7bc043" stroke-width="10" fill="none"/></g>
<text x="350" y="650" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">नींबू का रस + गर्मी = गुप्त संदेश</text>""",
"""
tl.fromTo(q('.bulb'),{opacity:.3},{opacity:1,duration:.6},T+.8);
tl.to(q('.bulb circle'),{attr:{r:62},duration:.5,yoyo:true,repeat:5,ease:'sine.inOut'},T+1);
tl.fromTo(q('.sec'),{opacity:0},{opacity:1,duration:2.2,ease:'power1.in'},T+1.6);
tl.fromTo(q('.lem'),{rotation:-12,transformOrigin:'560px 120px'},{rotation:12,duration:.6,yoyo:true,repeat:3},T+.2);""")

# ---------------------------------------------------------------- science: water walks through paper towels
ART["capillary"] = ("""
<g stroke="#fff" stroke-width="10" fill="rgba(255,255,255,.1)"><rect x="40" y="380" width="170" height="220" rx="16"/><rect x="265" y="380" width="170" height="220" rx="16"/><rect x="490" y="380" width="170" height="220" rx="16"/></g>
<rect class="w1" x="46" y="440" width="158" height="154" fill="#ff3b5c"/><rect class="w3" x="496" y="440" width="158" height="154" fill="#2f7bff"/><rect class="w2" x="271" y="594" width="158" height="0" fill="#a56bff"/>
<path class="p1" d="M125 470 L125 340 Q125 300 165 300 L350 300 Q390 300 390 340 L390 420" stroke="#f1ead2" stroke-width="22" fill="none" stroke-linecap="round"/>
<path class="p2" d="M575 470 L575 340 Q575 300 535 300 L350 300 Q310 300 310 340 L310 420" stroke="#f1ead2" stroke-width="22" fill="none" stroke-linecap="round"/>
<text x="350" y="680" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">पानी कागज़ पर चढ़ता है! (कैपिलरी एक्शन)</text>""",
"""
tl.fromTo(q('.p1'),{opacity:0},{opacity:1,duration:.5},T+.3);tl.fromTo(q('.p2'),{opacity:0},{opacity:1,duration:.5},T+.5);
tl.to(q('.w1'),{attr:{y:500,height:94},duration:3,ease:'none'},T+1.5);tl.to(q('.w3'),{attr:{y:500,height:94},duration:3,ease:'none'},T+1.5);
tl.to(q('.w2'),{attr:{y:480,height:114},duration:3,ease:'none'},T+2.5);""")

# ---------------------------------------------------------------- science: dancing raisins in fizzy water
ART["raisins"] = ("""
<defs><clipPath id="rc"><rect x="220" y="120" width="260" height="480" rx="30"/></clipPath></defs>
<rect x="220" y="120" width="260" height="480" rx="30" fill="#7ad7ff" opacity=".55"/>
<g clip-path="url(#rc)"><g class="rz"></g></g>
<rect x="220" y="120" width="260" height="480" rx="30" fill="none" stroke="#fff" stroke-width="12"/>
<text x="350" y="670" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">गैस के बुलबुले किशमिश को ऊपर उठाते हैं</text>""",
"""
const g=q('.rz');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<22;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',5+rng()*6);c.setAttribute('cx',240+rng()*220);c.setAttribute('cy',590);c.setAttribute('fill','rgba(255,255,255,.85)');g.appendChild(c);
tl.fromTo(c,{y:0,opacity:0},{y:-(300+rng()*200),opacity:1,duration:1.6+rng(),ease:'none',repeat:Math.ceil(D/2),},T+rng()*1.5);}
[[290,560],[350,570],[410,555],[320,580]].forEach(([x,y],i)=>{const r=document.createElementNS(ns,'ellipse');r.setAttribute('cx',x);r.setAttribute('cy',y);r.setAttribute('rx',22);r.setAttribute('ry',15);r.setAttribute('fill','#5a2d0c');g.appendChild(r);
tl.to(r,{y:-(250+i*40),duration:1.6,ease:'sine.inOut',yoyo:true,repeat:Math.ceil(D/3),repeatDelay:.3},T+.8+i*.4);
tl.to(r,{rotation:25,transformOrigin:x+'px '+y+'px',duration:.7,yoyo:true,repeat:6},T+.8+i*.4);});
""")

# ---------------------------------------------------------------- psychology: bystander effect
ART["bystander"] = ("""
<rect x="150" y="610" width="400" height="26" rx="10" fill="#33333a"/>
<g class="fall"><rect x="260" y="560" width="170" height="44" rx="22" fill="#4fb8ff"/><circle cx="445" cy="580" r="30" fill="#4fb8ff"/></g>
<g class="ppl" fill="#8d8d97"></g><g class="hl" opacity="0"><text x="350" y="120" text-anchor="middle" font-size="76" font-weight="800" fill="#ff5b5b">तुम! मदद करो!</text></g>""",
"""
const g=q('.ppl');const ns='http://www.w3.org/2000/svg';
[[130,520],[250,500],[350,490],[450,500],[570,520]].forEach(([x,y],i)=>{const gg=document.createElementNS(ns,'g');
gg.innerHTML='<circle cx="'+x+'" cy="'+(y-90)+'" r="34"/><rect x="'+(x-36)+'" y="'+(y-48)+'" width="72" height="120" rx="26"/><text x="'+(x+44)+'" y="'+(y-120)+'" font-size="40" fill="#ffd34d">?</text>';g.appendChild(gg);
tl.fromTo(gg,{opacity:0,y:30},{opacity:1,y:0,duration:.4},T+.2+i*.15);gg.setAttribute('class','pp'+i);});
tl.to(q('.pp2'),{x:0,fill:'#ff5b5b',duration:.3},T+3.0);tl.to(q('.pp2 circle,.pp2 rect'),{fill:'#ff5b5b',duration:.3},T+3.0);
tl.to(q('.pp2'),{y:0,scale:1.15,transformOrigin:'350px 560px',duration:.6,ease:'back.out(2)'},T+3.2);
tl.fromTo(q('.hl'),{opacity:0,scale:.6,transformOrigin:'350px 100px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+3.0);""")

# ---------------------------------------------------------------- psychology: Dunning-Kruger curve
ART["dunning"] = ("""
<path d="M70 610 L640 610 M70 610 L70 120" stroke="#666" stroke-width="8" fill="none"/>
<path class="ln" d="M80 560 C120 300 150 170 190 170 C240 170 260 470 330 520 C420 570 520 330 630 190" fill="none" stroke="#ff3b3b" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<circle class="pk" cx="190" cy="170" r="0" fill="#ffd34d"/>
<g font-size="38" font-weight="800" fill="#ffd34d"><text class="t1" x="215" y="150" opacity="0">मुझे सब पता है! 😎</text><text class="t2" x="340" y="580" opacity="0">अरे, मुझे कुछ नहीं पता 😰</text></g>
<text x="355" y="665" text-anchor="middle" font-size="36" font-weight="700" fill="#fff">जानकारी →</text>""",
"""
tl.to(q('.ln'),{attr:{'stroke-dashoffset':0},duration:3.4,ease:'none'},T+.4);
tl.fromTo(q('.pk'),{attr:{r:0}},{attr:{r:20},duration:.4,ease:'back.out(3)'},T+1.1);tl.to(q('.t1'),{opacity:1,duration:.3},T+1.2);
tl.to(q('.t2'),{opacity:1,duration:.3},T+2.4);""")

# ---------------------------------------------------------------- psychology: halo effect
ART["halo"] = ("""
<defs><radialGradient id="hg"><stop offset="0" stop-color="#ffd34d" stop-opacity=".8"/><stop offset="1" stop-color="#ffd34d" stop-opacity="0"/></radialGradient></defs>
<circle class="gw" cx="350" cy="300" r="260" fill="url(#hg)" opacity="0"/>
<g class="pr"><circle cx="350" cy="300" r="78" fill="#ffb27a"/><rect x="270" y="385" width="160" height="200" rx="50" fill="#ff9f43"/><circle cx="325" cy="290" r="9" fill="#222"/><circle cx="375" cy="290" r="9" fill="#222"/><path d="M320 330 Q350 355 380 330" stroke="#222" stroke-width="8" fill="none" stroke-linecap="round"/></g>
<ellipse class="hl" cx="350" cy="190" rx="86" ry="20" fill="none" stroke="#ffd34d" stroke-width="14" opacity="0"/>
<g font-size="44" font-weight="800" fill="#fff"><text class="a1" x="30" y="300" opacity="0">✔ होशियार</text><text class="a2" x="470" y="360" opacity="0">✔ ईमानदार</text><text class="a3" x="30" y="460" opacity="0">✔ भरोसेमंद</text></g>""",
"""
tl.fromTo(q('.pr'),{y:50,opacity:0},{y:0,opacity:1,duration:.5,ease:'back.out(2)'},T+.2);
tl.to(q('.gw'),{opacity:1,duration:.7},T+1);tl.to(q('.hl'),{opacity:1,duration:.4},T+1.1);tl.to(q('.hl'),{y:-10,duration:.6,yoyo:true,repeat:8,ease:'sine.inOut'},T+1.5);
['a1','a2','a3'].forEach((k,i)=>tl.fromTo(q('.'+k),{opacity:0,x:i%2?30:-30},{opacity:1,x:0,duration:.4},T+1.8+i*.7));""")

# ---------------------------------------------------------------- psychology: mere exposure effect
ART["exposure"] = ("""
<g class="fc"></g>
<rect x="110" y="480" width="480" height="40" rx="20" fill="#2a2a30"/><rect class="bar" x="110" y="480" width="0" height="40" rx="20" fill="#ff3b5c"/>
<path class="hr" d="M350 640 c-70 -45 -30 -95 0 -62 c30 -33 70 17 0 62z" fill="#ff3b5c" opacity="0"/>
<text x="350" y="450" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">जितनी बार देखा, उतना ज़्यादा पसंद</text>""",
"""
const g=q('.fc');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<4;i++){const x=95+i*140;const gg=document.createElementNS(ns,'g');
gg.innerHTML='<rect x="'+x+'" y="150" width="120" height="150" rx="22" fill="#2a2a30" stroke="#ff5b5b" stroke-width="6"/><circle cx="'+(x+60)+'" cy="210" r="30" fill="#ffb27a"/><rect x="'+(x+25)+'" y="248" width="70" height="40" rx="16" fill="#ff9f43"/><text x="'+(x+60)+'" y="140" text-anchor="middle" font-size="34" fill="#fff" font-weight="800">x'+(i+1)+'</text>';g.appendChild(gg);
tl.fromTo(gg,{opacity:0,y:-40},{opacity:1,y:0,duration:.4,ease:'back.out(2)'},T+.4+i*.9);}
tl.to(q('.bar'),{attr:{width:480},duration:3.6,ease:'none'},T+.4);
tl.fromTo(q('.hr'),{opacity:0,scale:0,transformOrigin:'350px 610px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+3.4);
tl.to(q('.hr'),{scale:1.2,duration:.4,yoyo:true,repeat:6,transformOrigin:'350px 610px'},T+4);""")

# ---------------------------------------------------------------- psychology: foot-in-the-door (stairs)
ART["stairs"] = ("""
<g class="st" fill="#2a2a30" stroke="#ff5b5b" stroke-width="6"><rect x="70" y="520" width="110" height="100"/><rect x="180" y="440" width="110" height="180"/><rect x="290" y="340" width="110" height="280"/><rect x="400" y="220" width="110" height="400"/><rect x="510" y="90" width="110" height="530"/></g>
<g class="hm"><circle cx="0" cy="-60" r="30" fill="#4fb8ff"/><rect x="-26" y="-28" width="52" height="86" rx="20" fill="#4fb8ff"/></g>
<g font-size="40" font-weight="800" fill="#ffd34d"><text x="125" y="660" text-anchor="middle">छोटी हाँ</text><text x="565" y="660" text-anchor="middle">बड़ी हाँ</text></g>""",
"""
const h=q('.hm');gsap.set(h,{x:125,y:515});
[[235,435],[345,335],[455,215],[565,85]].forEach(([x,y],i)=>{tl.to(h,{x:x,y:y,duration:.55,ease:'power2.out'},T+1+i*1.0);
tl.to(h,{scaleY:.9,transformOrigin:'center bottom',duration:.12,yoyo:true,repeat:1},T+1+i*1.0+.5);});""")

# ---------------------------------------------------------------- psychology: anchoring (price tags)
ART["anchor"] = ("""
<g class="t1"><rect x="90" y="150" width="300" height="190" rx="26" fill="#2a2a30" stroke="#888" stroke-width="8"/><text x="240" y="270" text-anchor="middle" font-size="76" font-weight="800" fill="#bbb">₹9,999</text><path class="cut" d="M110 320 L370 170" stroke="#ff3b3b" stroke-width="14" stroke-linecap="round" opacity="0"/></g>
<g class="t2" opacity="0"><rect x="300" y="330" width="320" height="210" rx="26" fill="#ff3b3b"/><text x="460" y="460" text-anchor="middle" font-size="84" font-weight="800" fill="#fff">₹4,999</text><text x="460" y="510" text-anchor="middle" font-size="36" font-weight="700" fill="#ffe27a">सस्ता लगा ना? 🤔</text></g>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">पहला आँकड़ा दिमाग को पकड़ लेता है</text>""",
"""
tl.fromTo(q('.t1'),{opacity:0,x:-80},{opacity:1,x:0,duration:.5,ease:'back.out(2)'},T+.3);
tl.to(q('.cut'),{opacity:1,duration:.3},T+1.8);
tl.fromTo(q('.t2'),{opacity:0,scale:.5,transformOrigin:'460px 430px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+2.4);
tl.to(q('.t2'),{scale:1.06,duration:.5,yoyo:true,repeat:5,transformOrigin:'460px 430px'},T+3.1);""")

# ---------------------------------------------------------------- outro: SUBSCRIBE + LIKE + COMMENT card
ART["subscribe"] = ("""
<g class="sb"><rect x="70" y="120" width="560" height="170" rx="85" fill="#ff0033"/><path d="M120 175 L120 235 L168 205Z" fill="#fff"/><text x="395" y="226" text-anchor="middle" font-size="66" font-weight="800" fill="#fff">SUBSCRIBE</text></g>
<g class="bell"><g transform="translate(87 90) scale(.75)"><path d="M350 360 c-60 0 -80 50 -80 100 l0 40 -26 26 h212 l-26 -26 l0 -40 c0 -50 -20 -100 -80 -100z" fill="#ffd34d"/><circle cx="350" cy="560" r="20" fill="#ffd34d"/></g></g>
<g class="lk"><g transform="translate(-70 60) scale(.8)"><path d="M120 470 h60 v130 h-60z M190 600 v-130 l50 -90 c30 0 40 25 30 55 h90 c25 0 35 25 25 50 l-30 100 c-5 15 -20 15 -30 15z" fill="#4fb8ff" transform="translate(-10 0)"/></g></g>
<g class="cm"><rect x="470" y="440" width="170" height="130" rx="30" fill="#2ecc71"/><path d="M520 570 L500 620 L560 570Z" fill="#2ecc71"/><circle cx="520" cy="505" r="9" fill="#fff"/><circle cx="555" cy="505" r="9" fill="#fff"/><circle cx="590" cy="505" r="9" fill="#fff"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#fff">LIKE   •   SUBSCRIBE   •   COMMENT</text>""",
"""
tl.fromTo(q('.sb'),{scale:0,transformOrigin:'350px 205px'},{scale:1,duration:.6,ease:'back.out(2)'},T);
tl.to(q('.sb'),{scale:1.05,duration:.45,yoyo:true,repeat:12,transformOrigin:'350px 205px',ease:'sine.inOut'},T+.8);
tl.fromTo(q('.bell'),{opacity:0,scale:0,transformOrigin:'350px 450px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+.5);
tl.to(q('.bell'),{rotation:14,transformOrigin:'350px 360px',duration:.18,yoyo:true,repeat:11},T+1.2);
tl.fromTo(q('.lk'),{opacity:0,y:60},{opacity:1,y:0,duration:.5,ease:'back.out(2)'},T+.9);tl.to(q('.lk'),{y:-16,duration:.4,yoyo:true,repeat:9,ease:'sine.inOut'},T+1.5);
tl.fromTo(q('.cm'),{opacity:0,scale:0,transformOrigin:'555px 500px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+1.3);""")


# ================================================================ DAY 3 ART (22 Dec) ================================================
ART["clip"] = ("""
<rect x="150" y="330" width="400" height="280" rx="24" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="10"/>
<rect x="156" y="336" width="388" height="8" fill="rgba(255,255,255,.7)"/>
<g class="cl"><path d="M300 305 h110 a14 14 0 0 1 0 28 h-100 a8 8 0 0 1 0 -16 h80" fill="none" stroke="#c9d3de" stroke-width="7" stroke-linecap="round"/></g>
<circle class="sp" cx="350" cy="120" r="0" fill="#ffd34d"/>
<text x="350" y="680" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">पानी की सतह खिंची रहती है (सरफेस टेंशन)</text>""",
"""
tl.fromTo(q('.cl'),{y:-170,opacity:0},{y:0,opacity:1,duration:.8,ease:'power2.out'},T+.4);
tl.to(q('.cl'),{y:3,duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'},T+1.3);
tl.fromTo(q('.sp'),{attr:{r:0},y:0,opacity:1},{attr:{r:20},y:190,duration:.8,ease:'power2.in'},T+3);
tl.to(q('.sp'),{opacity:0,duration:.2},T+3.8);
tl.to(q('.cl'),{y:240,rotation:8,transformOrigin:'350px 320px',duration:1.2,ease:'power2.in'},T+3.8);""")

ART["vortex"] = ("""
<g class="b1"><rect x="150" y="100" width="170" height="290" rx="36" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="10"/></g>
<g class="b2"><rect x="150" y="400" width="170" height="250" rx="36" fill="rgba(120,190,255,.25)" stroke="#fff" stroke-width="10"/></g>
<rect x="215" y="380" width="40" height="30" fill="#fff"/>
<g class="sw"></g><text x="500" y="260" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">घुमाओ और</text><text x="500" y="310" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">बन गया भँवर 🌪️</text>""",
"""
const g=q('.sw');const ns='http://www.w3.org/2000/svg';
const w=document.createElementNS(ns,'rect');w.setAttribute('x',156);w.setAttribute('y',200);w.setAttribute('width',158);w.setAttribute('height',184);w.setAttribute('fill','#3d8bff');g.appendChild(w);
tl.to(w,{attr:{y:340,height:44},duration:3.5,ease:'none'},T+2.2);
const w2=document.createElementNS(ns,'rect');w2.setAttribute('x',156);w2.setAttribute('y',650);w2.setAttribute('width',158);w2.setAttribute('height',0);w2.setAttribute('fill','#3d8bff');g.appendChild(w2);
tl.to(w2,{attr:{y:540,height:110},duration:3.5,ease:'none'},T+2.2);
tl.to(q('.b1'),{rotation:-10,transformOrigin:'235px 390px',duration:.12,yoyo:true,repeat:11},T+1.2);
for(let i=0;i<8;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',5);c.setAttribute('fill','#fff');g.appendChild(c);
tl.fromTo(c,{x:235,y:300,opacity:0},{x:235,y:410,opacity:1,duration:.8,ease:'none',repeat:3},T+2.4+i*.3);}
""")

ART["yeast"] = ("""
<rect x="230" y="330" width="170" height="290" rx="30" fill="rgba(255,235,170,.35)" stroke="#fff" stroke-width="10"/>
<rect x="290" y="270" width="50" height="70" fill="rgba(255,255,255,.3)" stroke="#fff" stroke-width="8"/>
<ellipse class="bal" cx="315" cy="240" rx="10" ry="12" fill="#ff4d6d"/>
<g class="bb"></g><text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">ख़मीर + चीनी = गैस, गुब्बारा फूल गया</text>""",
"""
const g=q('.bb');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<12;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',4+rng()*5);c.setAttribute('cx',250+rng()*130);c.setAttribute('cy',600);c.setAttribute('fill','rgba(255,255,255,.8)');g.appendChild(c);
tl.fromTo(c,{y:0,opacity:0},{y:-(120+rng()*180),opacity:1,duration:1.4,ease:'none',repeat:Math.ceil(D/1.4)},T+rng()*1.2);}
tl.to(q('.bal'),{attr:{rx:90,ry:110,cy:190},duration:D-1.5,ease:'power1.inOut'},T+1.2);""")

ART["cereal"] = ("""
<g class="fl"></g><g class="mg"><rect x="-70" y="-30" width="70" height="60" fill="#ff3b3b"/><rect x="0" y="-30" width="70" height="60" fill="#3d8bff"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">नाश्ते के अनाज में लोहा होता है</text>""",
"""
const g=q('.fl');const ns='http://www.w3.org/2000/svg';gsap.set(q('.mg'),{x:560,y:120});
const bowl=document.createElementNS(ns,'path');bowl.setAttribute('d','M100 400 Q350 760 600 400 Z');bowl.setAttribute('fill','rgba(255,255,255,.2)');bowl.setAttribute('stroke','#fff');bowl.setAttribute('stroke-width','10');g.appendChild(bowl);
for(let i=0;i<16;i++){const c=document.createElementNS(ns,'circle');const x=190+rng()*320,y=470+rng()*70;c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',16);c.setAttribute('fill','#d79a4a');c.setAttribute('stroke','#a86f2a');c.setAttribute('stroke-width','5');g.appendChild(c);
tl.fromTo(c,{opacity:0},{opacity:1,duration:.3},T+.2+i*.05);
tl.to(c,{x:(350-x)*.9,y:-(y-250)*(.7+rng()*.3),duration:1.1,ease:'power2.in'},T+2.6+i*.12);}
tl.to(q('.mg'),{x:350,y:200,duration:1.2,ease:'power2.inOut'},T+1.2);""")

ART["rainbow"] = ("""
<rect x="200" y="330" width="260" height="280" rx="30" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="10"/>
<path class="ray" d="M30 150 L200 400" stroke="#fffbe0" stroke-width="14" stroke-linecap="round" opacity="0"/>
<g class="rb" opacity="0" stroke-width="12" stroke-linecap="round"><path d="M460 400 L650 340" stroke="#ff3b3b"/><path d="M460 420 L650 385" stroke="#ff9f1c"/><path d="M460 440 L650 430" stroke="#ffe14d"/><path d="M460 460 L650 475" stroke="#2ecc71"/><path d="M460 480 L650 520" stroke="#3d8bff"/><path d="M460 500 L650 565" stroke="#8a4fff"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">सफ़ेद रोशनी = सात रंग</text>""",
"""
tl.fromTo(q('.ray'),{opacity:0},{opacity:1,duration:.6},T+.5);
tl.fromTo(q('.rb'),{opacity:0,x:-30},{opacity:1,x:0,duration:1.2,ease:'power2.out'},T+1.6);""")

ART["icesalt"] = ("""
<rect x="190" y="330" width="320" height="280" rx="26" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="10"/>
<rect class="ice" x="290" y="300" width="120" height="90" rx="16" fill="#cdf3ff" stroke="#fff" stroke-width="6"/>
<path class="str" d="M350 160 L350 420" stroke="#ffd34d" stroke-width="8"/><g class="slt"></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">नमक + धागा = बर्फ़ उठ गई</text>""",
"""
const g=q('.slt');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<14;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',4);c.setAttribute('cx',310+rng()*80);c.setAttribute('cy',80);c.setAttribute('fill','#fff');g.appendChild(c);tl.fromTo(c,{y:0,opacity:1},{y:230,opacity:0,duration:.9,ease:'power1.in'},T+.4+i*.08);}
tl.fromTo(q('.str'),{attr:{y2:330}},{attr:{y2:420},duration:.8},T+1.8);
tl.to(q('.ice'),{y:-150,duration:1.2,ease:'power2.inOut'},T+3);tl.to(q('.str'),{attr:{y1:20},duration:1.2,ease:'power2.inOut'},T+3);""")

ART["spoon"] = ("""
<path class="st1" d="M250 120 L350 360" stroke="#ffd34d" stroke-width="6"/><path class="st2" d="M450 120 L350 360" stroke="#ffd34d" stroke-width="6"/>
<g class="sp"><ellipse cx="350" cy="420" rx="50" ry="70" fill="#c9d3de"/><rect x="340" y="480" width="20" height="110" rx="8" fill="#c9d3de"/></g>
<g class="wv" opacity="0" fill="none" stroke="#7ad7ff" stroke-width="8"><circle cx="350" cy="200" r="60"/><circle cx="350" cy="200" r="110"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">धागा आवाज़ को कान तक पहुँचाता है</text>""",
"""
tl.fromTo(q('.sp'),{rotation:-12,transformOrigin:'350px 120px'},{rotation:12,duration:.5,yoyo:true,repeat:5,ease:'sine.inOut'},T+.5);
tl.fromTo(q('.wv'),{opacity:0,scale:.5,transformOrigin:'350px 200px'},{opacity:1,scale:1.3,duration:.9,repeat:4},T+1.4);""")

ART["barnum"] = ("""
<rect x="110" y="140" width="480" height="420" rx="40" fill="#2a2a30" stroke="#ff5b5b" stroke-width="8"/>
<text x="350" y="230" text-anchor="middle" font-size="46" font-weight="800" fill="#ffd34d">आज का राशिफल ✨</text>
<g fill="#888"><rect class="r1" x="170" y="290" width="360" height="16" rx="8"/><rect class="r2" x="170" y="340" width="300" height="16" rx="8"/><rect class="r3" x="170" y="390" width="340" height="16" rx="8"/></g>
<g class="bd" opacity="0"><rect x="150" y="450" width="400" height="80" rx="40" fill="#ff3b3b"/><text x="350" y="505" text-anchor="middle" font-size="42" font-weight="800" fill="#fff">अरे, ये तो मेरे बारे में है! 😲</text></g>""",
"""
['.r1','.r2','.r3'].forEach((k,i)=>{tl.fromTo(q(k),{opacity:0,scaleX:0,transformOrigin:'170px 300px'},{opacity:1,scaleX:1,duration:.5},T+.5+i*.6);tl.to(q(k),{fill:'#ffd34d',duration:.3},T+2.4);});
tl.fromTo(q('.bd'),{opacity:0,scale:.5,transformOrigin:'350px 490px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+2.7);""")

ART["placebo"] = ("""
<g class="pill"><rect x="260" y="280" width="180" height="90" rx="45" fill="#fff"/><path d="M350 280 h-45 a45 45 0 0 0 0 90 h45z" fill="#ff7b7b"/></g>
<text class="lb" x="350" y="420" text-anchor="middle" font-size="44" font-weight="800" fill="#ffd34d" opacity="0">सिर्फ़ चीनी की गोली!</text>
<g class="hp" opacity="0"><circle cx="350" cy="580" r="70" fill="#ffd34d"/><circle cx="325" cy="565" r="9" fill="#222"/><circle cx="375" cy="565" r="9" fill="#222"/><path d="M315 600 Q350 635 385 600" stroke="#222" stroke-width="8" fill="none" stroke-linecap="round"/></g>""",
"""
tl.fromTo(q('.pill'),{y:-120,opacity:0,rotation:-30,transformOrigin:'350px 325px'},{y:0,opacity:1,rotation:0,duration:.7,ease:'bounce.out'},T+.3);
tl.to(q('.lb'),{opacity:1,duration:.4},T+1.6);
tl.fromTo(q('.hp'),{opacity:0,scale:0,transformOrigin:'350px 580px'},{opacity:1,scale:1,duration:.5,ease:'back.out(3)'},T+2.6);
tl.to(q('.hp'),{scale:1.1,duration:.4,yoyo:true,repeat:6,transformOrigin:'350px 580px'},T+3.2);""")

ART["serial"] = ("""
<g font-size="46" font-weight="800" fill="#fff"><g class="i1"><rect x="150" y="140" width="400" height="70" rx="20" fill="#2a2a30"/><text x="350" y="192" text-anchor="middle">1. सेब</text></g>
<g class="i2"><rect x="150" y="230" width="400" height="70" rx="20" fill="#2a2a30"/><text x="350" y="282" text-anchor="middle">2. कलम</text></g>
<g class="i3"><rect x="150" y="320" width="400" height="70" rx="20" fill="#2a2a30"/><text x="350" y="372" text-anchor="middle">3. चाबी</text></g>
<g class="i4"><rect x="150" y="410" width="400" height="70" rx="20" fill="#2a2a30"/><text x="350" y="462" text-anchor="middle">4. घड़ी</text></g>
<g class="i5"><rect x="150" y="500" width="400" height="70" rx="20" fill="#2a2a30"/><text x="350" y="552" text-anchor="middle">5. किताब</text></g></g>
<text x="350" y="640" text-anchor="middle" font-size="38" font-weight="800" fill="#ffd34d">पहला और आखिरी सबसे याद रहता है</text>""",
"""
for(let i=1;i<=5;i++)tl.fromTo(q('.i'+i),{opacity:0,x:-60},{opacity:1,x:0,duration:.4},T+.3+i*.4);
[1,5].forEach(k=>tl.to(q('.i'+k+' rect'),{fill:'#ff3b3b',duration:.4},T+3.2));
[2,3,4].forEach(k=>tl.to(q('.i'+k),{opacity:.25,duration:.4},T+3.2));""")

ART["cocktail"] = ("""
<g class="ppl"></g><g class="nm" opacity="0"><rect x="190" y="130" width="320" height="90" rx="45" fill="#ff3b3b"/><text x="350" y="193" text-anchor="middle" font-size="52" font-weight="800" fill="#fff">"राहुल!" 👂</text></g>
<g class="wv" fill="none" stroke="#7a7a85" stroke-width="6"></g>""",
"""
const g=q('.ppl'),w=q('.wv');const ns='http://www.w3.org/2000/svg';
[[120,520],[240,500],[470,500],[590,520]].forEach(([x,y],i)=>{const gg=document.createElementNS(ns,'g');gg.setAttribute('fill','#8d8d97');
gg.innerHTML='<circle cx="'+x+'" cy="'+(y-80)+'" r="32"/><rect x="'+(x-34)+'" y="'+(y-42)+'" width="68" height="110" rx="26"/>';g.appendChild(gg);
const c=document.createElementNS(ns,'circle');c.setAttribute('cx',x);c.setAttribute('cy',y-80);c.setAttribute('r',40);w.appendChild(c);
tl.fromTo(c,{attr:{r:40},opacity:.9},{attr:{r:150},opacity:0,duration:1.4,repeat:5,ease:'power1.out'},T+.4+i*.25);});
const me=document.createElementNS(ns,'g');me.setAttribute('fill','#4fb8ff');me.innerHTML='<circle cx="350" cy="440" r="38"/><rect x="312" y="484" width="76" height="130" rx="28"/>';g.appendChild(me);
tl.fromTo(q('.nm'),{opacity:0,scale:.5,transformOrigin:'350px 175px'},{opacity:1,scale:1,duration:.4,ease:'back.out(3)'},T+3);
tl.to(me,{fill:'#ffd34d',duration:.3},T+3.1);""")

ART["sunk"] = ("""
<g class="cn"></g><path d="M170 330 Q350 470 530 330 L500 600 L200 600Z" fill="#2a2a30" stroke="#ff5b5b" stroke-width="8"/>
<text x="350" y="240" text-anchor="middle" font-size="46" font-weight="800" fill="#ff5b5b" class="q" opacity="0">अब छोड़ूँ कैसे? 😩</text>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">जो डूब गया, उसके पीछे और मत डालो</text>""",
"""
const g=q('.cn');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<7;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',30);c.setAttribute('cx',350+(rng()-.5)*140);c.setAttribute('cy',60);c.setAttribute('fill','#ffd34d');c.setAttribute('stroke','#c79b00');c.setAttribute('stroke-width','6');g.appendChild(c);
tl.fromTo(c,{y:0,opacity:0},{y:380+rng()*60,opacity:1,duration:.7,ease:'power2.in'},T+.4+i*.5);}
tl.to(q('.q'),{opacity:1,duration:.4},T+3.6);""")


# ================================================================ DAY 4 ART (23 Dec) ================================================
ART["bag"] = ("""
<path d="M170 230 L170 600 Q170 630 200 630 L500 630 Q530 630 530 600 L530 230 Z" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="10"/>
<rect class="wt" x="176" y="330" width="348" height="294" fill="#3d8bff" opacity=".7"/>
<g class="pn"></g><text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">प्लास्टिक पेंसिल के चारों ओर सिकुड़ जाता है</text>""",
"""
const g=q('.pn');const ns='http://www.w3.org/2000/svg';
[240,350,460].forEach((x,i)=>{const r=document.createElementNS(ns,'rect');r.setAttribute('x',x-9);r.setAttribute('width',18);r.setAttribute('rx',6);r.setAttribute('fill',['#ffd34d','#ff6b6b','#7bd88f'][i]);r.setAttribute('y',60);r.setAttribute('height',230);g.appendChild(r);
tl.to(r,{attr:{height:520},duration:.8,ease:'power2.in'},T+.8+i*.9);});
for(let i=0;i<6;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',6);c.setAttribute('cx',215+rng()*270);c.setAttribute('cy',500+rng()*100);c.setAttribute('fill','rgba(255,255,255,.8)');g.appendChild(c);
tl.to(c,{y:-30,duration:1.2,yoyo:true,repeat:5,ease:'sine.inOut'},T+rng());}
""")

ART["orange"] = ("""
<rect x="110" y="280" width="480" height="330" rx="26" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="10"/>
<g class="o1"><circle cx="230" cy="130" r="70" fill="#ff9f1c"/><path d="M230 60 q10 -22 32 -20" stroke="#4caf50" stroke-width="10" fill="none"/></g>
<g class="o2"><circle cx="470" cy="130" r="64" fill="#ffd9a0"/><path d="M430 130 q40 30 80 0" stroke="#e8b878" stroke-width="6" fill="none"/></g>
<text x="350" y="648" text-anchor="middle" font-size="36" font-weight="800" fill="#ffd34d">छिलके के साथ: तैरता है</text><text x="350" y="690" text-anchor="middle" font-size="36" font-weight="800" fill="#fff">छिलके के बिना: डूबता है</text>""",
"""
tl.fromTo(q('.o1'),{y:0},{y:215,duration:.9,ease:'power2.in'},T+.6);tl.to(q('.o1'),{y:226,duration:.7,yoyo:true,repeat:4,ease:'sine.inOut'},T+1.5);
tl.fromTo(q('.o2'),{y:0},{y:395,duration:1.1,ease:'power2.in'},T+1.2);""")

ART["cabbage"] = ("""
<g><rect x="90" y="260" width="140" height="300" rx="20" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="8"/><rect class="g1" x="96" y="320" width="128" height="234" fill="#8a4fff"/>
<rect x="280" y="260" width="140" height="300" rx="20" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="8"/><rect class="g2" x="286" y="320" width="128" height="234" fill="#8a4fff"/>
<rect x="470" y="260" width="140" height="300" rx="20" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="8"/><rect class="g3" x="476" y="320" width="128" height="234" fill="#8a4fff"/></g>
<g font-size="38" font-weight="800" fill="#fff" text-anchor="middle"><text x="160" y="620">नींबू 🍋</text><text x="350" y="620">पानी 💧</text><text x="540" y="620">साबुन 🧼</text></g>
<circle class="dr" cx="160" cy="130" r="18" fill="#ffe14d"/>""",
"""
tl.to(q('.g1'),{attr:{fill:'#ff3b7a'},duration:1.2},T+1.5);tl.to(q('.g3'),{attr:{fill:'#2ecc71'},duration:1.2},T+2.6);
tl.fromTo(q('.dr'),{y:0,opacity:1},{y:150,opacity:0,duration:.7,ease:'power2.in'},T+.8);""")

ART["cans"] = ("""
<rect x="110" y="250" width="480" height="360" rx="26" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="10"/>
<g class="c1"><rect x="190" y="100" width="90" height="140" rx="14" fill="#ff3b3b"/><text x="235" y="190" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">REG</text></g>
<g class="c2"><rect x="420" y="100" width="90" height="140" rx="14" fill="#aab4c0"/><text x="465" y="190" text-anchor="middle" font-size="34" font-weight="800" fill="#223">DIET</text></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">चीनी वाला कैन भारी, डाइट वाला हल्का</text>""",
"""
tl.fromTo(q('.c1'),{y:0},{y:330,duration:1.2,ease:'power2.in'},T+.8);
tl.fromTo(q('.c2'),{y:0},{y:140,duration:1,ease:'power2.in'},T+.8);tl.to(q('.c2'),{y:150,duration:.7,yoyo:true,repeat:4,ease:'sine.inOut'},T+1.9);""")

ART["comb"] = ("""
<g class="pp"></g><g class="cm"><rect x="-120" y="-24" width="240" height="48" rx="12" fill="#ff7bd0"/><g fill="#ff7bd0"><rect x="-110" y="20" width="10" height="40"/><rect x="-80" y="20" width="10" height="40"/><rect x="-50" y="20" width="10" height="40"/><rect x="-20" y="20" width="10" height="40"/><rect x="10" y="20" width="10" height="40"/><rect x="40" y="20" width="10" height="40"/><rect x="70" y="20" width="10" height="40"/><rect x="100" y="20" width="10" height="40"/></g></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">स्टैटिक बिजली कागज़ को खींचती है</text>""",
"""
const g=q('.pp');const ns='http://www.w3.org/2000/svg';gsap.set(q('.cm'),{x:350,y:120});
for(let i=0;i<14;i++){const r=document.createElementNS(ns,'rect');const x=170+rng()*360;r.setAttribute('x',x);r.setAttribute('y',590);r.setAttribute('width',16);r.setAttribute('height',10);r.setAttribute('fill','#fff');g.appendChild(r);
tl.to(r,{y:-(250+rng()*60),x:(350-x)*.5,rotation:rng()*180,duration:.7,ease:'power2.out'},T+2.5+i*.08);}
tl.to(q('.cm'),{y:300,duration:1,ease:'power2.inOut'},T+1.6);""")

ART["skewer"] = ("""
<g class="bl"><ellipse cx="350" cy="350" rx="150" ry="190" fill="#4fb8ff"/><path d="M335 535 L365 535 L350 560Z" fill="#4fb8ff"/><ellipse cx="300" cy="280" rx="26" ry="50" fill="rgba(255,255,255,.4)"/></g>
<path class="sk" d="M350 40 L350 580" stroke="#c9d3de" stroke-width="10" stroke-linecap="round"/>
<text x="350" y="680" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">मोटी जगह से घुसाओ, गुब्बारा नहीं फटता</text>""",
"""
tl.fromTo(q('.bl'),{scale:.8,transformOrigin:'350px 350px'},{scale:1,duration:.7,ease:'back.out(2)'},T+.2);
tl.fromTo(q('.sk'),{attr:{y1:-300,y2:240}},{attr:{y1:40,y2:580},duration:1.4,ease:'power2.inOut'},T+1.6);""")

ART["straw"] = ("""
<rect x="200" y="330" width="300" height="290" rx="26" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="10"/>
<rect class="wt" x="206" y="400" width="288" height="214" fill="#3d8bff" opacity=".7"/>
<g class="sw"><rect x="332" y="100" width="22" height="430" rx="8" fill="rgba(255,255,255,.35)" stroke="#fff" stroke-width="5"/><rect class="in" x="337" y="520" width="12" height="0" fill="#3d8bff"/></g>
<circle class="fg" cx="343" cy="80" r="0" fill="#ffb27a"/><text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">ऊपर से उँगली = हवा रुकी, पानी रुका</text>""",
"""
tl.to(q('.in'),{attr:{y:420,height:110},duration:.8},T+.6);
tl.to(q('.fg'),{attr:{r:30},duration:.3},T+1.7);
tl.to(q('.sw'),{y:-150,duration:1,ease:'power2.inOut'},T+2.2);tl.to(q('.fg'),{y:-150,duration:1,ease:'power2.inOut'},T+2.2);""")

ART["baader"] = ("""
<g class="cars"></g><text class="tx" x="350" y="130" text-anchor="middle" font-size="60" font-weight="800" fill="#ffd34d" opacity="0">नई कार सीखी… 🚗</text>
<text class="tx2" x="350" y="672" text-anchor="middle" font-size="54" font-weight="800" fill="#ff5b5b" opacity="0">अब हर जगह वही कार!</text>""",
"""
const g=q('.cars');const ns='http://www.w3.org/2000/svg';
const pos=[[120,300],[360,260],[560,330],[200,430],[470,470],[330,380],[120,520],[570,540]];
pos.forEach(([x,y],i)=>{const c=document.createElementNS(ns,'g');c.innerHTML='<rect x="'+(x-50)+'" y="'+y+'" width="100" height="36" rx="12" fill="'+(i==5?'#ff3b3b':'#8d8d97')+'"/><circle cx="'+(x-26)+'" cy="'+(y+38)+'" r="11" fill="#222"/><circle cx="'+(x+26)+'" cy="'+(y+38)+'" r="11" fill="#222"/>';g.appendChild(c);
tl.fromTo(c,{opacity:0,x:-60},{opacity:1,x:0,duration:.4},T+.8+i*.15);if(i!=5)tl.to(c,{fill:'#ff3b3b',opacity:1,duration:.1},T+2.8);});
g.querySelectorAll('rect').forEach((r,i)=>{tl.to(r,{attr:{fill:'#ff3b3b'},duration:.4},T+2.8+i*.15);});
tl.to(q('.tx'),{opacity:1,duration:.4},T+.3);tl.to(q('.tx2'),{opacity:1,duration:.4},T+3.4);""")

ART["confirm"] = ("""
<g class="pr"><rect x="110" y="150" width="200" height="300" rx="24" fill="#2a2a30" stroke="#4fb8ff" stroke-width="6"/><text x="210" y="220" text-anchor="middle" font-size="40" font-weight="800" fill="#4fb8ff">मेरे हक़ में</text></g>
<g class="co"><rect x="390" y="150" width="200" height="300" rx="24" fill="#2a2a30" stroke="#ff5b5b" stroke-width="6"/><text x="490" y="220" text-anchor="middle" font-size="40" font-weight="800" fill="#ff5b5b">मेरे खिलाफ़</text></g>
<g class="ch"></g><text class="tx" x="350" y="600" text-anchor="middle" font-size="46" font-weight="800" fill="#ffd34d" opacity="0">सिर्फ़ वही देखते हैं जो पसंद है 👀</text>""",
"""
const g=q('.ch');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<7;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',16);c.setAttribute('cx',350);c.setAttribute('cy',60);c.setAttribute('fill',i<5?'#4fb8ff':'#ff5b5b');g.appendChild(c);
const tx=i<5?150+(i%3)*50:450+(i%2)*50,ty=280+Math.floor(i/3)*70;
tl.fromTo(c,{opacity:0,x:0,y:0},{opacity:1,x:tx-350,y:ty-60,duration:.7,ease:'power2.out'},T+.6+i*.35);
if(i>=5)tl.to(c,{opacity:.12,duration:.5},T+3.2);}
tl.to(q('.tx'),{opacity:1,duration:.4},T+3.3);""")

ART["decoy"] = ("""
<g font-size="34" font-weight="800" fill="#fff" text-anchor="middle">
<g class="d1"><rect x="60" y="180" width="170" height="260" rx="22" fill="#2a2a30" stroke="#888" stroke-width="6"/><text x="145" y="260">छोटा</text><text x="145" y="330" font-size="46" fill="#ffd34d">₹100</text></g>
<g class="d2"><rect x="265" y="180" width="170" height="260" rx="22" fill="#2a2a30" stroke="#ff5b5b" stroke-width="6" stroke-dasharray="12 8"/><text x="350" y="260">मीडियम</text><text x="350" y="330" font-size="46" fill="#ffd34d">₹180</text></g>
<g class="d3"><rect class="big" x="470" y="180" width="170" height="260" rx="22" fill="#2a2a30" stroke="#888" stroke-width="6"/><text x="555" y="260">बड़ा</text><text x="555" y="330" font-size="46" fill="#ffd34d">₹190</text></g></g>
<text class="tx" x="350" y="560" text-anchor="middle" font-size="46" font-weight="800" fill="#ff5b5b" opacity="0">बड़ा वाला सस्ता लगा ना? 🤔</text>""",
"""
['.d1','.d2','.d3'].forEach((k,i)=>tl.fromTo(q(k),{opacity:0,y:50},{opacity:1,y:0,duration:.4,ease:'back.out(2)'},T+.4+i*.5));
tl.to(q('.d2'),{opacity:.3,duration:.5},T+2.4);tl.to(q('.big'),{attr:{stroke:'#38e07b','stroke-width':12},duration:.5},T+3);
tl.to(q('.tx'),{opacity:1,duration:.4},T+3.2);""")

ART["ikea"] = ("""
<g class="bx"><rect x="210" y="260" width="280" height="260" rx="14" fill="#c99a5b"/><rect x="210" y="260" width="280" height="40" fill="#b58648"/></g>
<g class="pl"></g><g class="hr" opacity="0"><path d="M350 200c-70-60-12-120 0-80 12-40 70 20 0 80z" fill="#ff3b5c"/></g>
<text x="350" y="640" text-anchor="middle" font-size="44" font-weight="800" fill="#ffd34d">खुद बनाओ, तो ज़्यादा प्यारा लगे 💛</text>""",
"""
const g=q('.pl');const ns='http://www.w3.org/2000/svg';
const parts=[[230,300,40,220],[430,300,40,220],[270,320,160,30],[270,420,160,30]];
parts.forEach(([x,y,w,h],i)=>{const r=document.createElementNS(ns,'rect');r.setAttribute('x',x);r.setAttribute('y',y);r.setAttribute('width',w);r.setAttribute('height',h);r.setAttribute('fill','#e8c58c');r.setAttribute('opacity',0);g.appendChild(r);
tl.fromTo(r,{opacity:0,x:(i%2?200:-200),y:-80},{opacity:1,x:0,y:0,duration:.6,ease:'power2.out'},T+1+i*.8);});
tl.to(q('.bx'),{opacity:0,y:60,duration:.5},T+.6);
tl.fromTo(q('.hr'),{opacity:0,scale:0,transformOrigin:'350px 160px'},{opacity:1,scale:1.3,duration:.5,ease:'back.out(3)'},T+4.4);""")

ART["reactance"] = ("""
<g class="dr"><rect x="150" y="130" width="400" height="120" rx="28" fill="#ff3b3b"/><text x="350" y="210" text-anchor="middle" font-size="64" font-weight="800" fill="#fff">मत छूना! 🚫</text></g>
<g class="bt"><circle cx="350" cy="430" r="90" fill="#ffd34d"/><text x="350" y="450" text-anchor="middle" font-size="40" font-weight="800" fill="#7a4a00">बटन</text></g>
<g class="hd" opacity="0"><circle cx="560" cy="430" r="30" fill="#ffb27a"/><rect x="560" y="410" width="120" height="40" rx="18" fill="#ffb27a"/></g>
<text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">मना करो, तो और मन करता है 😅</text>""",
"""
tl.fromTo(q('.dr'),{opacity:0,y:-60},{opacity:1,y:0,duration:.5,ease:'back.out(2)'},T+.3);
tl.to(q('.hd'),{opacity:1,duration:.2},T+1.6);tl.to(q('.hd'),{x:-170,duration:1.1,ease:'power2.inOut'},T+1.8);
tl.to(q('.bt'),{scale:.9,duration:.2,yoyo:true,repeat:1,transformOrigin:'350px 430px'},T+3.1);
tl.to(q('.tx'),{opacity:1,duration:.4},T+3.5);""")


# ================================================================ DAY 5 ART (24 Dec) ================================================
ART["pepper"] = ("""
<ellipse cx="350" cy="420" rx="280" ry="110" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="8"/>
<g class="pp"></g><g class="fn"><rect x="330" y="40" width="40" height="150" rx="18" fill="#ffb27a"/></g>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">साबुन से पानी की परत टूटती है</text>""",
"""
const g=q('.pp');const ns='http://www.w3.org/2000/svg';const dots=[];
for(let i=0;i<46;i++){const a=rng()*6.28,r=Math.sqrt(rng())*200;const c=document.createElementNS(ns,'circle');const x=350+Math.cos(a)*r,y=420+Math.sin(a)*r*.38;c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',4);c.setAttribute('fill','#222');g.appendChild(c);dots.push([c,x,y]);}
tl.fromTo(q('.fn'),{y:0},{y:290,duration:.9,ease:'power2.inOut'},T+1);
dots.forEach(([c,x,y])=>{const dx=x-350,dy=y-420;const d=Math.hypot(dx/200,dy/80)||1;tl.to(c,{x:dx*1.0/d*0.9,y:dy*1.0/d*0.9*.4,duration:.5,ease:'power3.out'},T+1.9);});
tl.to(q('.fn'),{y:0,duration:.6},T+3);""")

ART["droplens"] = ("""
<rect x="100" y="330" width="500" height="260" rx="20" fill="#f4f1e8"/><text class="tt" x="350" y="500" text-anchor="middle" font-size="64" font-weight="800" fill="#333">विज्ञान</text>
<ellipse class="dr" cx="350" cy="470" rx="0" ry="0" fill="rgba(120,190,255,.55)" stroke="#9fd8ff" stroke-width="5"/>
<text x="350" y="670" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">पानी की बूँद = छोटा आताशी शीशा 🔍</text>""",
"""
tl.to(q('.dr'),{attr:{rx:90,ry:60},duration:.9,ease:'back.out(2)'},T+.8);
tl.to(q('.tt'),{scale:1.0,duration:0.01},T);
tl.fromTo(q('.tt'),{scale:1,transformOrigin:'350px 480px'},{scale:1.5,duration:1,ease:'power2.inOut'},T+1.8);""")

ART["rubberegg"] = ("""
<rect x="190" y="280" width="320" height="330" rx="26" fill="rgba(255,255,255,.14)" stroke="#fff" stroke-width="10"/>
<rect x="196" y="340" width="308" height="264" fill="rgba(255,255,255,.18)"/>
<g class="eg"><ellipse cx="350" cy="520" rx="62" ry="80" fill="#fff6dd"/></g><g class="bb"></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">सिरके में खोल घुल गया, अंडा रबर जैसा!</text>""",
"""
const g=q('.bb');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<14;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('r',5+rng()*5);c.setAttribute('cx',290+rng()*120);c.setAttribute('cy',560);c.setAttribute('fill','rgba(255,255,255,.8)');g.appendChild(c);
tl.fromTo(c,{y:0,opacity:1},{y:-200,opacity:0,duration:1.3,repeat:2,ease:'sine.out'},T+.5+rng()*1.5);}
tl.to(q('.eg'),{attr:{},scale:1.25,transformOrigin:'350px 520px',duration:2,ease:'sine.inOut'},T+1);
tl.to(q('.eg'),{y:-30,duration:.35,yoyo:true,repeat:5,ease:'sine.inOut'},T+3.4);""")

ART["coinhop"] = ("""
<g><rect x="270" y="360" width="160" height="260" rx="30" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="8"/><rect x="310" y="310" width="80" height="60" rx="14" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="8"/></g>
<g class="co"><ellipse cx="350" cy="306" rx="46" ry="12" fill="#ffd34d" stroke="#b8860b" stroke-width="4"/></g>
<g class="hd" opacity="0"><circle cx="190" cy="500" r="40" fill="#ffb27a"/><rect x="190" y="480" width="90" height="40" rx="18" fill="#ffb27a"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">गर्म हवा फैलती है, सिक्का उछलता है</text>""",
"""
tl.to(q('.hd'),{opacity:1,duration:.3},T+.6);tl.to(q('.hd'),{x:30,duration:.6},T+.9);
[2.0,2.9,3.6].forEach(t=>{tl.to(q('.co'),{y:-34,rotation:-12,transformOrigin:'350px 306px',duration:.12,yoyo:true,repeat:1},T+t);});""")

ART["hotcold"] = ("""
<rect x="90" y="280" width="230" height="300" rx="22" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="8"/><rect x="380" y="280" width="230" height="300" rx="22" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="8"/>
<rect x="96" y="340" width="218" height="234" fill="#7ec8ff" opacity=".8"/><rect class="hw" x="386" y="340" width="218" height="234" fill="#ffb3b3" opacity=".8"/>
<g class="dd"><circle cx="205" cy="360" r="14" fill="#ff3b3b"/><circle cx="495" cy="360" r="14" fill="#3b6bff"/></g>
<text x="205" y="640" text-anchor="middle" font-size="36" font-weight="800" fill="#7ec8ff">ठंडा 🧊</text><text x="495" y="640" text-anchor="middle" font-size="36" font-weight="800" fill="#ff8a8a">गर्म 🔥</text>""",
"""
const d=q('.dd');
tl.fromTo(d.children[0],{y:-40,opacity:0},{y:0,opacity:1,duration:.4},T+.8);tl.fromTo(d.children[1],{y:-40,opacity:0},{y:0,opacity:1,duration:.4},T+.8);
tl.to(d.children[0],{y:150,scale:3,opacity:.25,duration:.5,ease:'power2.out'},T+1.4);tl.to(d.children[0],{y:210,scale:5,opacity:.15,duration:1.6},T+1.9);
tl.to(d.children[1],{y:70,scaleX:6,scaleY:.9,opacity:.35,duration:2.4,transformOrigin:'495px 360px'},T+1.4);""")

ART["oobleck"] = ("""
<ellipse cx="350" cy="470" rx="230" ry="90" fill="#e9e1c8" stroke="#fff" stroke-width="8"/>
<g class="fi"><circle cx="350" cy="200" r="54" fill="#ffb27a"/><rect x="326" y="230" width="48" height="100" rx="20" fill="#ffb27a"/></g>
<text class="t1" x="350" y="650" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">ज़ोर से मारो = ठोस 🧱</text><text class="t2" x="350" y="650" text-anchor="middle" font-size="42" font-weight="800" fill="#7ee0ff" opacity="0">धीरे से डालो = तरल 💧</text>""",
"""
tl.fromTo(q('.fi'),{y:0},{y:170,duration:.2,ease:'power4.in'},T+1);tl.to(q('.t1'),{opacity:1,duration:.3},T+1.3);
tl.to(q('.fi'),{y:0,duration:.5},T+2);tl.to(q('.t1'),{opacity:0,duration:.2},T+2.5);
tl.to(q('.fi'),{y:200,duration:2,ease:'sine.inOut'},T+2.7);tl.to(q('.t2'),{opacity:1,duration:.3},T+3);""")

ART["cupphone"] = ("""
<g><rect x="40" y="330" width="130" height="160" rx="20" fill="#ff7b9c"/><rect x="530" y="330" width="130" height="160" rx="20" fill="#7bc4ff"/></g>
<path class="st" d="M170 410 L530 410" stroke="#fff" stroke-width="5"/><g class="wv"></g>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">धागा आवाज़ को कंपन बनाकर पहुँचाता है</text>""",
"""
const g=q('.wv');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<6;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('cx',170);c.setAttribute('cy',410);c.setAttribute('r',10);c.setAttribute('fill','none');c.setAttribute('stroke','#ffd34d');c.setAttribute('stroke-width',5);g.appendChild(c);
tl.fromTo(c,{x:0,opacity:1},{x:340,opacity:0,duration:1.2,ease:'none'},T+.8+i*.55);}
tl.fromTo(q('.st'),{y:0},{y:5,duration:.06,yoyo:true,repeat:30},T+.8);""")

ART["pygmalion"] = ("""
<g class="tc"><circle cx="190" cy="220" r="60" fill="#ffb27a"/><rect x="150" y="280" width="80" height="180" rx="30" fill="#4f7cff"/></g>
<g class="st"><circle cx="500" cy="380" r="46" fill="#ffd9a0"/><rect x="465" y="430" width="70" height="150" rx="24" fill="#8a4fff"/></g>
<text class="bub" x="350" y="95" text-anchor="middle" font-size="44" font-weight="800" fill="#ffd34d" opacity="0">तुम बहुत होशियार हो! 🌟</text>
<g class="up" opacity="0" fill="#ffd34d"><path d="M500 330 l30 -50 l30 50 z"/></g>
<text class="tx" x="350" y="680" text-anchor="middle" font-size="42" font-weight="800" fill="#fff" opacity="0">भरोसा रखो, नतीजा सुधरता है</text>""",
"""
tl.to(q('.bub'),{opacity:1,duration:.4},T+.6);
tl.to(q('.st'),{y:-70,scale:1.25,transformOrigin:'500px 580px',duration:1.2,ease:'back.out(2)'},T+2);
tl.to(q('.up'),{opacity:1,y:-30,duration:.6},T+2.6);tl.to(q('.tx'),{opacity:1,duration:.4},T+3.2);""")

ART["restorff"] = ("""
<g class="gr"></g><text class="tx" x="350" y="680" text-anchor="middle" font-size="44" font-weight="800" fill="#ffd34d" opacity="0">जो अलग दिखे, वही याद रहता है ⭐</text>""",
"""
const g=q('.gr');const ns='http://www.w3.org/2000/svg';
for(let r=0;r<4;r++)for(let c=0;c<4;c++){const e=document.createElementNS(ns,'rect');const odd=(r==2&&c==1);
e.setAttribute('x',120+c*125);e.setAttribute('y',160+r*115);e.setAttribute('width',90);e.setAttribute('height',80);e.setAttribute('rx',16);e.setAttribute('fill',odd?'#ff3b3b':'#5a5a68');g.appendChild(e);
tl.fromTo(e,{opacity:0,scale:.6,transformOrigin:(120+c*125+45)+'px '+(160+r*115+40)+'px'},{opacity:1,scale:odd?1.2:1,duration:.35,ease:'back.out(2)'},T+.4+(r*4+c)*.08);
if(!odd)tl.to(e,{opacity:.35,duration:.5},T+2.6);}
tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["framing"] = ("""
<g class="a"><rect x="60" y="180" width="270" height="300" rx="26" fill="#2a2a30" stroke="#38e07b" stroke-width="7"/><text x="195" y="270" text-anchor="middle" font-size="46" font-weight="800" fill="#38e07b">90% ज़िंदा</text><text x="195" y="350" text-anchor="middle" font-size="64">😊</text></g>
<g class="b"><rect x="370" y="180" width="270" height="300" rx="26" fill="#2a2a30" stroke="#ff5b5b" stroke-width="7"/><text x="505" y="270" text-anchor="middle" font-size="46" font-weight="800" fill="#ff5b5b">10% मरते हैं</text><text x="505" y="350" text-anchor="middle" font-size="64">😨</text></g>
<text class="tx" x="350" y="590" text-anchor="middle" font-size="44" font-weight="800" fill="#ffd34d" opacity="0">बात एक, पेश करने का तरीका दो!</text>""",
"""
tl.fromTo(q('.a'),{opacity:0,x:-60},{opacity:1,x:0,duration:.5},T+.4);tl.fromTo(q('.b'),{opacity:0,x:60},{opacity:1,x:0,duration:.5},T+1.2);
tl.to(q('.tx'),{opacity:1,duration:.4},T+2.8);""")

ART["streisand"] = ("""
<rect x="130" y="200" width="440" height="300" rx="20" fill="#2a2a30" stroke="#888" stroke-width="6"/>
<rect class="bar" x="160" y="320" width="380" height="60" fill="#000"/><text class="sec" x="350" y="365" text-anchor="middle" font-size="44" font-weight="800" fill="#ff5b5b">गुप्त!</text>
<g class="ey" data-layout-ignore></g><text class="tx" x="350" y="620" text-anchor="middle" font-size="44" font-weight="800" fill="#ffd34d" opacity="0">छिपाओ, तो और फैलता है 👀</text>""",
"""
const g=q('.ey');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<9;i++){const t=document.createElementNS(ns,'text');t.textContent='👀';t.setAttribute('font-size',44);t.setAttribute('x',i<5?60+i*130:110+(i-5)*140);t.setAttribute('y',i<5?150:560);g.appendChild(t);
tl.fromTo(t,{opacity:0,scale:0,transformOrigin:'center'},{opacity:1,scale:1,duration:.3},T+1.2+i*.3);}
tl.to(q('.tx'),{opacity:1,duration:.4},T+4);""")

ART["curse"] = ("""
<g class="tp"><circle cx="190" cy="250" r="60" fill="#ffb27a"/><rect x="150" y="310" width="80" height="170" rx="30" fill="#4f7cff"/><rect class="tb" x="250" y="420" width="130" height="30" rx="8" fill="#c99a5b"/></g>
<g class="li"><circle cx="520" cy="270" r="50" fill="#ffd9a0"/><rect x="485" y="320" width="70" height="150" rx="24" fill="#8a4fff"/><text x="520" y="180" text-anchor="middle" font-size="60" font-weight="800" fill="#ff5b5b">?</text></g>
<g class="nt" data-layout-ignore></g><text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">जो हमें पता है, वो दूसरों को आसान लगता है</text>""",
"""
const g=q('.nt');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<6;i++){const t=document.createElementNS(ns,'text');t.textContent='♪';t.setAttribute('font-size',52);t.setAttribute('fill','#7ee0ff');t.setAttribute('x',260+i*48);t.setAttribute('y',400);g.appendChild(t);
tl.fromTo(t,{opacity:0,y:0},{opacity:1,y:-120-rng()*40,duration:.8},T+.6+i*.35);}
tl.to(q('.tb'),{y:6,duration:.12,yoyo:true,repeat:20},T+.6);
tl.to(q('.tx'),{opacity:1,duration:.4},T+3.4);""")


# ================================================================ DAY 6 ART (25 Dec) ================================================
ART["diver"] = ("""
<rect x="230" y="120" width="240" height="500" rx="40" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="10"/><rect x="236" y="190" width="228" height="424" fill="#3d8bff" opacity=".6"/>
<g class="dv"><rect x="325" y="230" width="50" height="76" rx="22" fill="#ff5b5b"/><ellipse cx="350" cy="258" rx="12" ry="16" fill="#fff"/></g>
<g class="hd" opacity="0"><circle cx="560" cy="380" r="34" fill="#ffb27a"/><rect x="480" y="360" width="90" height="40" rx="18" fill="#ffb27a"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">दबाओ तो डूबे, छोड़ो तो तैरे</text>""",
"""
tl.to(q('.hd'),{opacity:1,duration:.2},T+.5);
tl.to(q('.hd'),{x:-30,duration:.3,yoyo:true,repeat:1},T+1);tl.to(q('.dv'),{y:300,duration:1,ease:'power2.in'},T+1);
tl.to(q('.dv'),{y:0,duration:1.2,ease:'power2.out'},T+2.6);tl.to(q('.hd'),{x:-30,duration:.3,yoyo:true,repeat:1},T+3.6);""")

ART["bentpencil"] = ("""
<rect x="150" y="360" width="400" height="260" rx="22" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="10"/>
<line x1="420" y1="100" x2="330" y2="360" stroke="#ffd34d" stroke-width="22" stroke-linecap="round"/>
<line class="bp" x1="330" y1="360" x2="330" y2="360" stroke="#ffd34d" stroke-width="22" stroke-linecap="round"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">पानी में पेंसिल मुड़ी दिखती है 🔍</text>""",
"""
tl.to(q('.bp'),{attr:{x2:250,y2:560},duration:1.2,ease:'power2.out'},T+1.2);""")

ART["soapboat"] = ("""
<ellipse cx="350" cy="420" rx="300" ry="100" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="8"/>
<g class="bt"><path d="M270 400 L430 400 L400 440 L300 440 Z" fill="#ff7b9c"/><rect x="345" y="350" width="10" height="50" fill="#fff"/><path d="M355 355 L400 385 L355 385Z" fill="#ffd34d"/></g>
<g class="sp" opacity="0"><circle cx="250" cy="425" r="10" fill="#fff"/></g>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">साबुन पीछे से धकेलता है, नाव आगे!</text>""",
"""
tl.to(q('.sp'),{opacity:1,duration:.3},T+1);tl.to(q('.bt'),{x:-30,duration:.01},T+1);
tl.to(q('.bt'),{x:150,duration:2.2,ease:'power2.out'},T+1.3);tl.to(q('.sp'),{x:80,scale:5,opacity:.2,duration:1.4},T+1.3);""")

ART["newsruler"] = ("""
<rect x="80" y="480" width="540" height="40" fill="#6b4a2b"/>
<g class="rl"><rect x="100" y="430" width="300" height="24" fill="#ffd34d"/><rect x="380" y="430" width="140" height="24" fill="#ffd34d"/></g>
<rect class="np" x="130" y="390" width="250" height="40" fill="#f4f1e8"/>
<g class="hm"><rect x="440" y="140" width="40" height="150" rx="10" fill="#aab4c0"/><rect x="420" y="120" width="130" height="40" rx="10" fill="#c9d3de"/></g>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">हवा का दबाव अखबार को पकड़े रखता है</text>""",
"""
tl.to(q('.hm'),{rotation:-40,transformOrigin:'520px 140px',duration:.5},T+.6);tl.to(q('.hm'),{y:260,rotation:0,duration:.25,ease:'power4.in'},T+1.2);
tl.to(q('.rl'),{rotation:-8,transformOrigin:'380px 450px',duration:.2,yoyo:true,repeat:1},T+1.45);""")

ART["vanishcoin"] = ("""
<rect x="150" y="560" width="400" height="30" fill="#6b4a2b"/>
<circle cx="350" cy="545" r="34" fill="#ffd34d" stroke="#b8860b" stroke-width="5"/>
<g class="gl"><path d="M250 330 L450 330 L430 560 L270 560Z" fill="rgba(120,190,255,.45)" stroke="#fff" stroke-width="8"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">गिलास रखा और सिक्का गायब! 🪙</text>""",
"""
tl.fromTo(q('.gl'),{y:-250,opacity:0},{y:0,opacity:1,duration:.8,ease:'power2.out'},T+1);
tl.to(q('circle'),{opacity:0.05,duration:.5},T+1.8);""")

ART["newtondisc"] = ("""
<g class="ds"><circle cx="350" cy="320" r="190" fill="#fff"/>
<path d="M350 320 L350 130 A190 190 0 0 1 515 225Z" fill="#ff3b3b"/><path d="M350 320 L515 225 A190 190 0 0 1 515 415Z" fill="#ff9f1c"/><path d="M350 320 L515 415 A190 190 0 0 1 350 510Z" fill="#ffe14d"/><path d="M350 320 L350 510 A190 190 0 0 1 185 415Z" fill="#38e07b"/><path d="M350 320 L185 415 A190 190 0 0 1 185 225Z" fill="#3d8bff"/><path d="M350 320 L185 225 A190 190 0 0 1 350 130Z" fill="#8a4fff"/></g>
<circle class="wh" cx="350" cy="320" r="190" fill="#fff" opacity="0"/>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">तेज़ घूमो तो सारे रंग सफ़ेद!</text>""",
"""
tl.to(q('.ds'),{rotation:1440,transformOrigin:'350px 320px',duration:3.2,ease:'power2.in'},T+.8);tl.to(q('.wh'),{opacity:.9,duration:1.4},T+2.5);""")

ART["fanball"] = ("""
<rect x="300" y="560" width="100" height="70" rx="14" fill="#555"/><g class="ar" fill="rgba(255,255,255,.35)"><rect x="330" y="300" width="40" height="250" rx="20"/></g>
<circle class="bl" cx="350" cy="560" r="44" fill="#ff7b9c"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">तेज़ हवा गेंद को हवा में टिकाए रखती है</text>""",
"""
tl.to(q('.bl'),{y:-290,duration:1,ease:'power2.out'},T+1);
tl.to(q('.bl'),{x:12,duration:.15,yoyo:true,repeat:18,ease:'sine.inOut'},T+2);tl.to(q('.bl'),{y:-280,duration:.4,yoyo:true,repeat:6},T+2);""")

ART["ballstack"] = ("""
<rect x="150" y="610" width="400" height="14" fill="#6b4a2b"/>
<g class="bg"><circle cx="350" cy="140" r="70" fill="#ff7b2b"/></g>
<g class="sm"><circle cx="350" cy="62" r="24" fill="#ffe14d"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">छोटी गेंद बड़ी से कई गुना ऊँची उछली!</text>""",
"""
tl.to(q('.bg'),{y:400,duration:.9,ease:'power2.in'},T+1);tl.to(q('.sm'),{y:400,duration:.9,ease:'power2.in'},T+1);
tl.to(q('.sm'),{y:-100,duration:.9,ease:'power3.out'},T+1.9);tl.to(q('.bg'),{y:300,duration:.4,ease:'power2.out'},T+1.9);tl.to(q('.bg'),{y:400,duration:.4,ease:'power2.in'},T+2.3);""")

ART["endow"] = ("""
<g class="mg"><rect x="220" y="260" width="140" height="170" rx="26" fill="#ff7b9c"/><path d="M360 300 q70 0 70 50 q0 50 -70 50" stroke="#ff7b9c" stroke-width="22" fill="none"/></g>
<g class="p1"><rect x="90" y="500" width="200" height="80" rx="20" fill="#2a2a30" stroke="#38e07b" stroke-width="6"/><text x="190" y="555" text-anchor="middle" font-size="38" font-weight="800" fill="#38e07b">₹100</text></g>
<g class="p2" opacity="0"><rect x="410" y="500" width="200" height="80" rx="20" fill="#2a2a30" stroke="#ff5b5b" stroke-width="6"/><text x="510" y="555" text-anchor="middle" font-size="38" font-weight="800" fill="#ff5b5b">₹250</text></g>
<text class="tx" x="350" y="660" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d" opacity="0">मेरा है, तो ज़्यादा कीमती! 💛</text>""",
"""
tl.fromTo(q('.mg'),{opacity:0,y:-60},{opacity:1,y:0,duration:.5},T+.4);tl.to(q('.p2'),{opacity:1,duration:.4},T+2.2);tl.to(q('.mg'),{scale:1.15,transformOrigin:'290px 345px',duration:.4},T+2.2);tl.to(q('.tx'),{opacity:1,duration:.4},T+3.2);""")

ART["lossav"] = ("""
<g><rect x="70" y="200" width="250" height="260" rx="26" fill="#2a2a30" stroke="#38e07b" stroke-width="7"/><text x="195" y="300" text-anchor="middle" font-size="44" font-weight="800" fill="#38e07b">+₹500</text><text x="195" y="380" text-anchor="middle" font-size="60">😀</text></g>
<g><rect x="380" y="200" width="250" height="260" rx="26" fill="#2a2a30" stroke="#ff5b5b" stroke-width="7"/><text x="505" y="300" text-anchor="middle" font-size="44" font-weight="800" fill="#ff5b5b">-₹500</text><text class="sd" x="505" y="430" text-anchor="middle" font-size="60">😭</text></g>
<text class="tx" x="350" y="580" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">नुकसान का दर्द, फ़ायदे से दुगना! 😢</text>""",
"""
tl.fromTo(q('.sd'),{attr:{'font-size':40}},{attr:{'font-size':90},duration:.8,ease:'back.out(2)'},T+1.5);tl.to(q('.tx'),{opacity:1,duration:.4},T+2.6);""")

ART["choice"] = ("""
<g class="jr"></g><text class="tx" x="350" y="620" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">ज़्यादा विकल्प = ज़्यादा उलझन 😵</text>""",
"""
const g=q('.jr');const ns='http://www.w3.org/2000/svg';const cols=['#ff5b5b','#ffd34d','#38e07b','#3d8bff','#8a4fff','#ff9f1c'];
for(let i=0;i<24;i++){const r=document.createElementNS(ns,'rect');const x=80+(i%6)*95,y=170+Math.floor(i/6)*105;r.setAttribute('x',x);r.setAttribute('y',y);r.setAttribute('width',70);r.setAttribute('height',80);r.setAttribute('rx',14);r.setAttribute('fill',cols[i%6]);g.appendChild(r);
tl.fromTo(r,{opacity:0,scale:.4,transformOrigin:(x+35)+'px '+(y+40)+'px'},{opacity:1,scale:1,duration:.25},T+.5+i*.09);}
tl.to(q('.tx'),{opacity:1,duration:.4},T+3.2);""")

ART["hawthorne"] = ("""
<g class="wk"><circle cx="190" cy="360" r="46" fill="#ffb27a"/><rect x="155" y="410" width="70" height="140" rx="24" fill="#4f7cff"/></g>
<g class="ey" opacity="0"><ellipse cx="520" cy="200" rx="70" ry="42" fill="#fff"/><circle cx="520" cy="200" r="24" fill="#222"/></g>
<rect class="bar" x="290" y="470" width="30" height="80" fill="#38e07b"/><rect class="bar2" x="340" y="470" width="30" height="80" fill="#38e07b"/>
<text class="tx" x="350" y="650" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">देखे जाओ, तो काम बेहतर करते हैं 👀</text>""",
"""
tl.to(q('.ey'),{opacity:1,duration:.4},T+.8);tl.fromTo(q('.bar'),{scaleY:.4,transformOrigin:'305px 550px'},{scaleY:1.7,duration:.8},T+1.5);tl.fromTo(q('.bar2'),{scaleY:.4,transformOrigin:'355px 550px'},{scaleY:2.1,duration:.8},T+1.8);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["mandela"] = ("""
<g class="lg"><rect x="170" y="180" width="360" height="300" rx="26" fill="#2a2a30" stroke="#888" stroke-width="6"/><text x="350" y="320" text-anchor="middle" font-size="90">🐵</text><text class="ta" x="350" y="420" text-anchor="middle" font-size="48" font-weight="800" fill="#fff">पूँछ थी ना?</text></g>
<text class="q" x="350" y="130" text-anchor="middle" font-size="60" font-weight="800" fill="#ff5b5b" opacity="0">??</text>
<text class="tx" x="350" y="610" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">कई लोग एक ही गलत बात याद रखते हैं 🤯</text>""",
"""
tl.to(q('.q'),{opacity:1,duration:.3},T+1);tl.to(q('.ta'),{x:6,duration:.1,yoyo:true,repeat:10},T+1.2);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")


# ================================================================ DAY 7 ART (26 Dec) ================================================
ART["rainjar"] = ("""
<rect x="190" y="230" width="320" height="380" rx="30" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="10"/><rect x="196" y="330" width="308" height="274" fill="#4fa8ff" opacity=".55"/>
<g class="cl"><ellipse cx="260" cy="320" rx="80" ry="40" fill="#fff"/><ellipse cx="350" cy="290" rx="90" ry="50" fill="#fff"/><ellipse cx="440" cy="320" rx="80" ry="40" fill="#fff"/></g><g class="rn"></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">बादल भारी हुआ, तो बारिश!</text>""",
"""
const g=q('.rn');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<10;i++){const c=document.createElementNS(ns,'ellipse');c.setAttribute('cx',240+rng()*220);c.setAttribute('cy',350);c.setAttribute('rx',7);c.setAttribute('ry',12);c.setAttribute('fill','#ff5b8a');g.appendChild(c);
tl.fromTo(c,{y:0,opacity:0},{y:230,opacity:1,duration:1,ease:'power1.in'},T+1+i*.3);}""")

ART["lemonbat"] = ("""
<g class="lm"></g><path class="wr" d="M170 470 L530 470" stroke="#c9d3de" stroke-width="6"/>
<g class="bu" opacity=".25"><circle cx="350" cy="200" r="60" fill="#ffe14d"/><rect x="325" y="255" width="50" height="40" rx="8" fill="#aab4c0"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">नींबू के रस से छोटी बिजली बनती है ⚡</text>""",
"""
const g=q('.lm');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<3;i++){const e=document.createElementNS(ns,'ellipse');e.setAttribute('cx',190+i*160);e.setAttribute('cy',500);e.setAttribute('rx',60);e.setAttribute('ry',42);e.setAttribute('fill','#ffe14d');g.appendChild(e);
tl.fromTo(e,{opacity:0,y:-40},{opacity:1,y:0,duration:.4},T+.5+i*.3);}
tl.to(q('.bu'),{opacity:1,duration:.5},T+2.2);tl.to(q('.bu'),{scale:1.1,transformOrigin:'350px 200px',duration:.25,yoyo:true,repeat:5},T+2.7);""")

ART["rulerpitch"] = ("""
<rect x="60" y="480" width="260" height="70" fill="#6b4a2b"/>
<g class="rl"><rect x="80" y="440" width="520" height="22" rx="4" fill="#ffd34d"/></g><g class="nt"></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">छोटा हिस्सा = ऊँची आवाज़ 🎵</text>""",
"""
const g=q('.nt');const ns='http://www.w3.org/2000/svg';
tl.to(q('.rl'),{rotation:6,transformOrigin:'300px 451px',duration:.08,yoyo:true,repeat:20},T+.8);
tl.to(q('.rl'),{x:-150,duration:.8},T+2.4);tl.to(q('.rl'),{rotation:14,transformOrigin:'300px 451px',duration:.04,yoyo:true,repeat:40},T+3.3);
for(let i=0;i<4;i++){const t=document.createElementNS(ns,'text');t.textContent='♪';t.setAttribute('font-size',60);t.setAttribute('fill','#7ee0ff');t.setAttribute('x',380+i*55);t.setAttribute('y',340);g.appendChild(t);tl.fromTo(t,{opacity:0,y:0},{opacity:1,y:-60,duration:.6},T+.9+i*.25);}""")

ART["spinegg"] = ("""
<g class="e1"><ellipse cx="210" cy="460" rx="70" ry="90" fill="#fff6dd"/></g><g class="e2"><ellipse cx="490" cy="460" rx="70" ry="90" fill="#f0c98a"/></g>
<text x="210" y="620" text-anchor="middle" font-size="36" font-weight="800" fill="#7ee0ff">उबला: सीधा घूमे</text><text x="490" y="620" text-anchor="middle" font-size="36" font-weight="800" fill="#ff8a8a">कच्चा: लड़खड़ाए</text>""",
"""
tl.to(q('.e1'),{scaleX:.25,duration:.4,transformOrigin:'210px 460px'},T+1);tl.to(q('.e1'),{scaleX:1,duration:.15,yoyo:true,repeat:30,ease:'none',transformOrigin:'210px 460px'},T+1.4);
tl.to(q('.e2'),{rotation:18,transformOrigin:'490px 540px',duration:.4,yoyo:true,repeat:6,ease:'sine.inOut'},T+1);tl.to(q('.e2'),{scaleX:.3,duration:.4,transformOrigin:'490px 460px'},T+3.6);""")

ART["pinhole"] = ("""
<rect x="130" y="260" width="300" height="260" rx="14" fill="#2a2a30" stroke="#fff" stroke-width="8"/><circle cx="130" cy="390" r="8" fill="#fff"/><rect x="430" y="260" width="12" height="260" fill="#aab4c0" opacity=".35"/>
<g class="rs"><line x1="40" y1="170" x2="130" y2="390" stroke="#ffd34d" stroke-width="5"/><line x1="40" y1="610" x2="130" y2="390" stroke="#ffd34d" stroke-width="5"/><line x1="130" y1="390" x2="430" y2="530" stroke="#ffd34d" stroke-width="5"/><line x1="130" y1="390" x2="430" y2="250" stroke="#ffd34d" stroke-width="5"/></g>
<text class="im" x="330" y="450" text-anchor="middle" font-size="90" transform="rotate(180 330 450)" opacity="0">🌳</text>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">छोटे छेद से उल्टी तस्वीर बनती है</text>""",
"""
tl.fromTo(q('.rs'),{opacity:0},{opacity:1,duration:.8},T+.8);tl.to(q('.im'),{opacity:1,duration:.6},T+2);""")

ART["balrocket"] = ("""
<line x1="60" y1="400" x2="640" y2="400" stroke="#fff" stroke-width="4"/>
<g class="rk"><ellipse cx="170" cy="430" rx="70" ry="40" fill="#ff5b8a"/><path d="M100 430 L70 410 L70 450Z" fill="#ff5b8a"/></g><g class="ar" opacity="0"><path d="M60 430 L10 430" stroke="#7ee0ff" stroke-width="8"/></g>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">हवा पीछे, गुब्बारा आगे! 🚀</text>""",
"""
tl.to(q('.ar'),{opacity:1,duration:.2},T+1.2);tl.to(q('.rk'),{x:380,duration:1.8,ease:'power2.in'},T+1.4);tl.to(q('.ar'),{x:380,duration:1.8,ease:'power2.in'},T+1.4);""")

ART["ricelift"] = ("""
<g><rect x="250" y="370" width="200" height="250" rx="30" fill="rgba(255,255,255,.14)" stroke="#fff" stroke-width="8"/><rect x="256" y="440" width="188" height="174" fill="#f4eed8"/></g>
<g class="bt"><rect x="320" y="180" width="60" height="150" rx="16" fill="rgba(120,190,255,.55)" stroke="#fff" stroke-width="5"/></g><rect class="st" x="345" y="330" width="10" height="260" fill="#c99a5b"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">दबाए चावल बनी पकड़, बोतल हवा में!</text>""",
"""
tl.fromTo(q('.st'),{y:-160},{y:0,duration:.8},T+.6);tl.to(q('.bt'),{y:-90,duration:.9,ease:'power2.out'},T+2.2);tl.to(q('.st'),{y:-90,duration:.9,ease:'power2.out'},T+2.2);""")

ART["coinfunnel"] = ("""
<path d="M180 220 L520 220 L380 450 L320 450Z" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="8"/><rect x="320" y="450" width="60" height="70" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="6"/>
<ellipse class="cn" cx="300" cy="260" rx="32" ry="14" fill="#ffd34d" stroke="#b8860b" stroke-width="4"/>
<text x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">सिक्का गोल घूमते हुए देर तक नहीं गिरता</text>""",
"""
for(let i=0;i<14;i++){const a=i*.9;tl.to(q('.cn'),{x:Math.cos(a)*80*(1-i/16),y:i*10+Math.sin(a)*14,duration:.3,ease:'none'},T+.8+i*.22);}
tl.to(q('.cn'),{x:0,y:230,duration:.5,ease:'power2.in'},T+4);""")

ART["fae"] = ("""
<g class="tw"><circle cx="190" cy="250" r="55" fill="#ffb27a"/><rect x="155" y="305" width="70" height="170" rx="26" fill="#4f7cff"/></g>
<g class="bg"><text x="480" y="220" text-anchor="middle" font-size="44" font-weight="800" fill="#ff5b5b" opacity="0">लेट हो गया! 😤</text></g>
<g class="me"><circle cx="500" cy="380" r="46" fill="#ffd9a0"/><rect x="465" y="430" width="70" height="140" rx="24" fill="#8a4fff"/></g>
<text class="tx" x="350" y="650" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d" opacity="0">दूसरे की गलती इरादा, अपनी मजबूरी 😅</text>""",
"""
tl.to(q('.bg text'),{opacity:1,duration:.4},T+.8);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);tl.to(q('.me'),{y:-20,duration:.2,yoyo:true,repeat:3},T+2);""")

ART["selfserv"] = ("""
<g><rect x="60" y="190" width="260" height="280" rx="26" fill="#2a2a30" stroke="#38e07b" stroke-width="7"/><text x="190" y="290" text-anchor="middle" font-size="42" font-weight="800" fill="#38e07b">पास हुआ</text><text x="190" y="390" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">मेरी मेहनत!</text></g>
<g><rect x="380" y="190" width="260" height="280" rx="26" fill="#2a2a30" stroke="#ff5b5b" stroke-width="7"/><text x="510" y="290" text-anchor="middle" font-size="42" font-weight="800" fill="#ff5b5b">फेल हुआ</text><text x="510" y="390" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">टीचर बुरा!</text></g>
<text class="tx" x="350" y="580" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">जीत अपनी, हार दूसरों की 🙃</text>""",
"""
tl.to(q('.tx'),{opacity:1,duration:.4},T+2.8);""")

ART["contrast"] = ("""
<rect x="70" y="240" width="270" height="270" fill="#555"/><rect x="360" y="240" width="270" height="270" fill="#ddd"/>
<rect class="g1" x="170" y="340" width="70" height="70" fill="#999"/><rect class="g2" x="460" y="340" width="70" height="70" fill="#999"/>
<text class="tx" x="350" y="620" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">दोनों वर्ग एक रंग के हैं! 🤯</text>""",
"""
tl.fromTo(q('.g1'),{opacity:0},{opacity:1,duration:.4},T+.8);tl.fromTo(q('.g2'),{opacity:0},{opacity:1,duration:.4},T+1.2);tl.to(q('.tx'),{opacity:1,duration:.4},T+2.8);""")

ART["illusory"] = ("""
<g class="sy"></g><text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">बार बार सुनी बात सच लगती है 🔁</text>""",
"""
const g=q('.sy');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<8;i++){const t=document.createElementNS(ns,'text');t.textContent='"सच है!"';t.setAttribute('font-size',44);t.setAttribute('font-weight',800);t.setAttribute('fill',i==7?'#38e07b':'#9aa');t.setAttribute('x',350);t.setAttribute('y',200+i*55);t.setAttribute('text-anchor','middle');g.appendChild(t);
tl.fromTo(t,{opacity:0,x:i%2?-80:80},{opacity:1,x:0,duration:.3},T+.4+i*.3);}
tl.to(q('.tx'),{opacity:1,duration:.4},T+3.2);""")

ART["optimism"] = ("""
<g><circle cx="350" cy="320" r="130" fill="#ffd34d"/><circle cx="310" cy="290" r="14" fill="#333"/><circle cx="390" cy="290" r="14" fill="#333"/><path class="sm" d="M290 350 Q350 410 410 350" stroke="#333" stroke-width="12" fill="none"/></g>
<text class="b1" x="350" y="560" text-anchor="middle" font-size="44" font-weight="800" fill="#fff" opacity="0">"मेरे साथ बुरा नहीं होगा"</text>
<text class="tx" x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d" opacity="0">हम सोचते हैं हमें ही कम खतरा है 😎</text>""",
"""
tl.to(q('.b1'),{opacity:1,duration:.4},T+1);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);tl.fromTo(q('.sm'),{scale:1,transformOrigin:'350px 380px'},{scale:1.2,duration:.5,yoyo:true,repeat:3},T+1.3);""")

ART["spacing"] = ("""
<g class="bx"></g><text x="190" y="190" text-anchor="middle" font-size="36" font-weight="800" fill="#ff8a8a">एक रात में रटा</text><text x="510" y="190" text-anchor="middle" font-size="36" font-weight="800" fill="#7ee0ff">रोज़ थोड़ा थोड़ा</text>
<text class="tx" x="350" y="650" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">थोड़ा थोड़ा दोहराओ, ज़्यादा याद रहे 📚</text>""",
"""
const g=q('.bx');const ns='http://www.w3.org/2000/svg';
for(let k=0;k<2;k++)for(let i=0;i<5;i++){const r=document.createElementNS(ns,'rect');const x=k?400+i*45:100+i*45,h=k?60+i*50:300-i*60;r.setAttribute('x',x);r.setAttribute('y',560-h);r.setAttribute('width',32);r.setAttribute('height',h);r.setAttribute('fill',k?'#38e07b':'#ff5b5b');g.appendChild(r);
tl.fromTo(r,{scaleY:0,transformOrigin:x+'px 560px'},{scaleY:1,duration:.4},T+.6+i*.3+(k?.15:0));}
tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")


# ================================================================ DAY 8 ART (27 Dec) ================================================
ART["warmballoon"] = ("""
<rect x="260" y="400" width="180" height="230" rx="30" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="8"/><rect x="310" y="350" width="80" height="60" rx="12" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="8"/>
<g class="bl"><ellipse cx="350" cy="300" rx="22" ry="30" fill="#ff5b8a"/></g><rect class="wt" x="266" y="560" width="168" height="64" fill="#ff9f6b" opacity="0"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">गर्म हवा फैलती है, गुब्बारा फूलता है</text>""",
"""
tl.to(q('.wt'),{opacity:.7,duration:.5},T+.6);tl.to(q('.bl'),{scale:3.2,svgOrigin:'350px 330px',duration:2.4,ease:'power1.inOut'},T+1.4);""")

ART["papers"] = ("""
<g class="fl"><rect x="150" y="90" width="150" height="100" rx="6" fill="#f4f1e8"/></g><g class="cr"><circle cx="520" cy="140" r="46" fill="#f4f1e8" stroke="#bbb" stroke-width="5"/></g>
<rect x="100" y="600" width="500" height="14" fill="#6b4a2b"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">चपटा कागज़ हवा में ज़्यादा रुकता है</text>""",
"""
tl.to(q('.cr'),{y:410,duration:.9,ease:'power2.in'},T+1);tl.to(q('.fl'),{y:410,x:40,rotation:12,svgOrigin:'225px 140px',duration:2.4,ease:'sine.inOut'},T+1);""")

ART["galileo"] = ("""
<g class="bk"><rect x="250" y="80" width="200" height="50" rx="8" fill="#4f7cff"/></g><g class="pp"><rect x="270" y="62" width="160" height="12" fill="#fff"/></g>
<rect x="150" y="600" width="400" height="14" fill="#6b4a2b"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">ऊपर रखा कागज़ भी साथ गिरा! 📘</text>""",
"""
tl.to(q('.bk'),{y:470,duration:1,ease:'power2.in'},T+1.2);tl.to(q('.pp'),{y:470,duration:1,ease:'power2.in'},T+1.2);""")

ART["holes"] = ("""
<rect x="200" y="160" width="160" height="440" rx="26" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="8"/><rect x="206" y="200" width="148" height="396" fill="#3d8bff" opacity=".6"/>
<g class="st"></g><rect x="150" y="600" width="400" height="12" fill="#6b4a2b"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">नीचे का छेद = सबसे दूर तक धार</text>""",
"""
const g=q('.st');const ns='http://www.w3.org/2000/svg';
[[280,60],[400,130],[520,200]].forEach(([y,l],i)=>{const p=document.createElementNS(ns,'path');const d=[120,230,340][i];
p.setAttribute('d','M360 '+y+' Q '+(360+d*.5)+' '+(y)+' '+(360+d)+' 600');p.setAttribute('stroke','#7ec8ff');p.setAttribute('stroke-width',8);p.setAttribute('fill','none');g.appendChild(p);
tl.fromTo(p,{opacity:0},{opacity:1,duration:.4},T+1+i*.6);});""")

ART["singglass"] = ("""
<path d="M270 300 L430 300 L400 480 L300 480Z" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="8"/><rect x="345" y="480" width="10" height="90" fill="#fff"/><rect x="290" y="565" width="120" height="14" fill="#fff"/>
<g class="fg"><circle cx="150" cy="320" r="34" fill="#ffb27a"/><rect x="150" y="305" width="110" height="30" rx="14" fill="#ffb27a"/></g><g class="wv"></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">गीली उँगली से गिलास गाने लगता है 🎶</text>""",
"""
const g=q('.wv');const ns='http://www.w3.org/2000/svg';
tl.to(q('.fg'),{x:30,duration:.2,yoyo:true,repeat:11,ease:'sine.inOut'},T+1);
for(let i=0;i<5;i++){const c=document.createElementNS(ns,'ellipse');c.setAttribute('cx',350);c.setAttribute('cy',300);c.setAttribute('rx',90);c.setAttribute('ry',20);c.setAttribute('fill','none');c.setAttribute('stroke','#ffd34d');c.setAttribute('stroke-width',4);g.appendChild(c);
tl.fromTo(c,{opacity:.9,scale:.8,svgOrigin:'350px 300px'},{opacity:0,scale:1.8,duration:.9},T+1.2+i*.4);}""")

ART["forkbal"] = ("""
<rect x="150" y="560" width="400" height="14" fill="#6b4a2b"/><g class="tp"><rect x="347" y="430" width="6" height="130" fill="#c99a5b"/></g>
<g class="fk"><rect x="240" y="410" width="220" height="14" fill="#c9d3de"/><rect x="236" y="424" width="10" height="70" fill="#c9d3de"/><rect x="454" y="424" width="10" height="70" fill="#c9d3de"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">भार का केंद्र नीचे, तो संतुलन बना रहे</text>""",
"""
tl.fromTo(q('.fk'),{y:-200,opacity:0},{y:0,opacity:1,duration:.7,ease:'bounce.out'},T+.8);tl.to(q('.fk'),{rotation:3,svgOrigin:'350px 410px',duration:.3,yoyo:true,repeat:5},T+2);""")

ART["floatneedle"] = ("""
<ellipse cx="350" cy="440" rx="250" ry="90" fill="rgba(120,190,255,.4)" stroke="#fff" stroke-width="8"/><g class="nd"><rect x="290" y="432" width="120" height="8" rx="4" fill="#c9d3de"/><rect x="290" y="432" width="40" height="8" rx="4" fill="#ff3b3b"/></g>
<g class="mg"><rect x="540" y="130" width="40" height="110" rx="10" fill="#ff3b3b"/><rect x="540" y="240" width="40" height="40" fill="#3d8bff"/></g>
<text x="350" y="650" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">चुंबक से सुई दिशा बताने लगती है 🧭</text>""",
"""
tl.to(q('.mg'),{x:-60,y:180,duration:.8},T+.8);tl.to(q('.mg'),{x:0,y:0,duration:.8},T+1.8);tl.to(q('.nd'),{rotation:-60,svgOrigin:'350px 436px',duration:1.2,ease:'elastic.out(1,.4)'},T+2.6);""")

ART["parachute"] = ("""
<g class="pc"><path d="M200 220 Q350 80 500 220Z" fill="#ff7b9c"/><line x1="200" y1="220" x2="350" y2="380" stroke="#fff" stroke-width="4"/><line x1="500" y1="220" x2="350" y2="380" stroke="#fff" stroke-width="4"/><ellipse cx="350" cy="410" rx="30" ry="40" fill="#fff6dd"/></g>
<rect x="150" y="600" width="400" height="14" fill="#6b4a2b"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">हवा का दबाव गिरने की रफ़्तार धीमी करे</text>""",
"""
tl.to(q('.pc'),{y:150,duration:3,ease:'sine.out'},T+.8);tl.to(q('.pc'),{x:20,duration:.7,yoyo:true,repeat:4,ease:'sine.inOut'},T+.8);""")

ART["bandwagon"] = ("""
<g class="cr"></g><text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">भीड़ जिधर, हम भी उधर! 🏃</text>""",
"""
const g=q('.cr');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<10;i++){const c=document.createElementNS(ns,'circle');const x=120+(i%5)*110,y=280+Math.floor(i/5)*110;c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',32);c.setAttribute('fill',i==9?'#ff5b5b':'#4f7cff');g.appendChild(c);
tl.fromTo(c,{opacity:0,y:-60},{opacity:1,y:0,duration:.3},T+.4+i*.15);}
tl.to(q('.cr circle:last-child'),{fill:'#4f7cff',duration:.4},T+2.6);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["availability"] = ("""
<g class="pl"><text x="120" y="220" font-size="120">✈️</text></g><g class="cr"><text x="400" y="330" font-size="120">🚗</text></g>
<text x="190" y="390" text-anchor="middle" font-size="40" font-weight="800" fill="#ff5b5b">खबरों में दिखा</text><text x="490" y="470" text-anchor="middle" font-size="40" font-weight="800" fill="#fff">रोज़ होता है</text>
<text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">जो याद आए, वही ज़्यादा लगे 🤔</text>""",
"""
tl.fromTo(q('.pl'),{scale:.6,svgOrigin:'180px 180px'},{scale:1.5,duration:.8,ease:'back.out(2)'},T+.6);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["gambler"] = ("""
<g class="cn"></g><text class="q" x="560" y="300" font-size="110" font-weight="800" fill="#ff5b5b" opacity="0">?</text>
<text class="tx" x="350" y="620" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">हर बार 50-50, पिछला नतीजा बेअसर 🎲</text>""",
"""
const g=q('.cn');const ns='http://www.w3.org/2000/svg';
for(let i=0;i<5;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('cx',90+i*100);c.setAttribute('cy',300);c.setAttribute('r',38);c.setAttribute('fill','#ffd34d');g.appendChild(c);
tl.fromTo(c,{opacity:0,scale:.3,transformOrigin:(90+i*100)+'px 300px'},{opacity:1,scale:1,duration:.3},T+.5+i*.3);}
tl.to(q('.q'),{opacity:1,duration:.3},T+2.3);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["planning"] = ("""
<g><rect x="90" y="220" width="220" height="40" rx="14" fill="#3d8bff"/><text x="200" y="205" text-anchor="middle" font-size="36" font-weight="800" fill="#7ec8ff">सोचा: 2 दिन</text></g>
<g><rect class="rl" x="90" y="360" width="520" height="40" rx="14" fill="#ff5b5b"/><text x="350" y="345" text-anchor="middle" font-size="36" font-weight="800" fill="#ff8a8a">असल में: 5 दिन</text></g>
<text class="tx" x="350" y="600" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">काम में हमेशा ज़्यादा वक़्त लगता है ⏰</text>""",
"""
tl.fromTo(q('.rl'),{scaleX:.05,svgOrigin:'90px 380px'},{scaleX:1,duration:1.6},T+1);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["hedonic"] = ("""
<path class="ln" d="M90 520 L130 280 L230 280 L330 380 L430 440 L530 450 L610 455" stroke="#38e07b" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<text x="150" y="250" font-size="60">🎉</text><text x="470" y="520" text-anchor="middle" font-size="40" font-weight="800" fill="#fff">फिर सामान्य!</text>
<text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">नई चीज़ की खुशी जल्दी उतर जाती है 😌</text>""",
"""
tl.fromTo(q('.ln'),{strokeDasharray:1000,strokeDashoffset:1000},{strokeDashoffset:0,duration:2.2,ease:'power1.inOut'},T+.5);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")


# ================================================================ DAY 9 ART (28 Dec) ================================================
ART["bern"] = ("""
<g class="p1"><rect x="260" y="150" width="60" height="260" rx="6" fill="#f4f1e8"/></g><g class="p2"><rect x="380" y="150" width="60" height="260" rx="6" fill="#f4f1e8"/></g>
<line x1="290" y1="140" x2="290" y2="150" stroke="#fff" stroke-width="5"/><line x1="410" y1="140" x2="410" y2="150" stroke="#fff" stroke-width="5"/>
<g class="br" opacity="0"><circle cx="350" cy="560" r="34" fill="#ffb27a"/><path d="M350 520 L350 430" stroke="#7ee0ff" stroke-width="8" stroke-linecap="round"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">बीच में फूँको, कागज़ पास आ जाते हैं</text>""",
"""
tl.to(q('.br'),{opacity:1,duration:.3},T+1);tl.to(q('.p1'),{x:52,duration:.7,ease:'power2.out'},T+1.6);tl.to(q('.p2'),{x:-52,duration:.7,ease:'power2.out'},T+1.6);""")

ART["icewrap"] = ("""
<g class="a"><rect x="110" y="380" width="200" height="200" rx="16" fill="#c9d3de"/><rect class="ia" x="170" y="300" width="80" height="80" rx="10" fill="#cfefff"/><text x="210" y="620" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">धातु की प्लेट</text></g>
<g class="b"><rect x="390" y="380" width="200" height="200" rx="16" fill="#a87b4f"/><rect class="ib" x="450" y="300" width="80" height="80" rx="10" fill="#cfefff"/><text x="490" y="620" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">लकड़ी का तख्ता</text></g>
<text class="tx" x="350" y="690" text-anchor="middle" font-size="38" font-weight="800" fill="#ffd34d" opacity="0">धातु गर्मी जल्दी पहुँचाती है 🔥</text>""",
"""
tl.to(q('.ia'),{attr:{height:20},y:60,duration:2.4,ease:'power1.in'},T+1);tl.to(q('.ib'),{attr:{height:70},y:10,duration:2.4,ease:'power1.in'},T+1);tl.to(q('.tx'),{opacity:1,duration:.4},T+3.4);""")

ART["hanger"] = ("""
<path d="M200 100 L350 190 L500 100" stroke="#c9d3de" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M200 100 L200 380 M500 100 L500 380" stroke="#fff" stroke-width="5"/>
<g class="hg"><path d="M250 380 L350 300 L450 380Z" fill="none" stroke="#c9d3de" stroke-width="12" stroke-linejoin="round"/><line x1="250" y1="380" x2="450" y2="380" stroke="#c9d3de" stroke-width="12"/></g>
<g class="wv"></g><text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">धागा आवाज़ को कान तक पहुँचाता है 🔔</text>""",
"""
const g=q('.wv');const ns='http://www.w3.org/2000/svg';
tl.to(q('.hg'),{rotation:8,svgOrigin:'350px 300px',duration:.2,yoyo:true,repeat:9,ease:'sine.inOut'},T+.8);
for(let i=0;i<4;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('cx',350);c.setAttribute('cy',420);c.setAttribute('r',20);c.setAttribute('fill','none');c.setAttribute('stroke','#ffd34d');c.setAttribute('stroke-width',4);g.appendChild(c);
tl.fromTo(c,{opacity:.9,scale:.4,svgOrigin:'350px 420px'},{opacity:0,scale:3,svgOrigin:'350px 420px',duration:.9},T+.9+i*.45);}""")

ART["butter"] = ("""
<rect x="240" y="220" width="220" height="360" rx="30" fill="rgba(255,255,255,.14)" stroke="#fff" stroke-width="8"/>
<g class="cr"><rect class="cm" x="246" y="300" width="208" height="274" fill="#fff6dd"/></g><rect class="bt" x="290" y="500" width="0" height="0" rx="10" fill="#ffd34d"/>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">खूब हिलाओ, क्रीम से मक्खन बन जाता है</text>""",
"""
tl.to(q('.cr'),{x:10,duration:.1,yoyo:true,repeat:30,ease:'none'},T+.8);
tl.to(q('.cm'),{attr:{fill:'#f3ecc9'},duration:2,ease:'none'},T+1);tl.to(q('.bt'),{attr:{width:120,height:90,y:490},duration:1,ease:'back.out(2)'},T+3.2);""")

ART["moonph"] = ("""
<circle cx="350" cy="200" r="50" fill="#ffd34d"/><circle cx="350" cy="430" r="40" fill="#4f9bff"/>
<g class="mn"><circle cx="350" cy="430" r="140" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="3"/><g class="mb"><circle cx="350" cy="290" r="22" fill="#e8e8f0"/><path class="sh" d="M350 268 A22 22 0 0 1 350 312Z" fill="#111"/></g></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">चाँद का जितना हिस्सा सूरज से रौशन, उतना दिखे 🌙</text>""",
"""
tl.to(q('.mb'),{rotation:360,svgOrigin:'350px 430px',duration:4,ease:'none'},T+.6);""")

ART["celery"] = ("""
<rect x="260" y="300" width="180" height="300" rx="24" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="8"/><rect class="wt" x="266" y="420" width="168" height="174" fill="#ff3b6b" opacity=".75"/>
<rect x="335" y="130" width="30" height="400" rx="12" fill="#7bd88f"/><g class="lf"><circle cx="330" cy="130" r="26" fill="#4caf50"/><circle cx="370" cy="130" r="26" fill="#4caf50"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">पौधा रंगीन पानी ऊपर खींचता है</text>""",
"""
tl.to(q('.lf circle'),{attr:{fill:'#ff3b6b'},duration:2.4,ease:'none'},T+1.4);""")

ART["cardflick"] = ("""
<rect x="260" y="470" width="180" height="120" rx="12" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="6"/>
<g class="cd"><rect x="240" y="440" width="220" height="14" fill="#f4f1e8"/></g><circle class="cn" cx="350" cy="418" r="22" fill="#ffd34d" stroke="#b8860b" stroke-width="4"/>
<g class="fg" opacity="0"><circle cx="80" cy="445" r="28" fill="#ffb27a"/><rect x="80" y="432" width="110" height="26" rx="12" fill="#ffb27a"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d">जड़ता: सिक्का वहीं रुका, गिलास में गिरा</text>""",
"""
tl.to(q('.fg'),{opacity:1,duration:.2},T+.6);tl.to(q('.fg'),{x:50,duration:.15,ease:'power4.in'},T+1.6);tl.to(q('.cd'),{x:500,duration:.3,ease:'power4.in'},T+1.7);tl.to(q('.cn'),{y:90,duration:.4,ease:'power2.in'},T+1.85);""")

ART["airweight"] = ("""
<line x1="130" y1="330" x2="570" y2="330" stroke="#c99a5b" stroke-width="12" stroke-linecap="round"/><rect x="342" y="330" width="16" height="200" fill="#c99a5b"/>
<g class="l"><line x1="170" y1="330" x2="170" y2="400" stroke="#fff" stroke-width="3"/><ellipse class="bl" cx="170" cy="450" rx="54" ry="70" fill="#ff5b8a"/></g>
<g class="r"><line x1="530" y1="330" x2="530" y2="400" stroke="#fff" stroke-width="3"/><ellipse cx="530" cy="450" rx="54" ry="70" fill="#4f9bff"/></g>
<text class="tx" x="350" y="640" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd34d" opacity="0">हवा में भी वज़न होता है! ⚖️</text>""",
"""
tl.to(q('.bl'),{opacity:0,duration:.1},T+2.2);tl.to(q('.l'),{y:-30,duration:.5},T+2.2);tl.to(q('.r'),{y:30,duration:.5},T+2.2);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["loafing"] = ("""
<g class="pr"></g><text class="tx" x="350" y="650" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">टीम बड़ी, तो हर कोई कम ज़ोर लगाए 🪢</text>""",
"""
const g=q('.pr');const ns='http://www.w3.org/2000/svg';
const l=document.createElementNS(ns,'line');l.setAttribute('x1',60);l.setAttribute('x2',640);l.setAttribute('y1',380);l.setAttribute('y2',380);l.setAttribute('stroke','#c99a5b');l.setAttribute('stroke-width',10);g.appendChild(l);
for(let i=0;i<6;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('cx',110+i*100);c.setAttribute('cy',330);c.setAttribute('r',28);c.setAttribute('fill','#4f7cff');g.appendChild(c);
tl.fromTo(c,{opacity:0,y:-40},{opacity:1,y:0,duration:.3},T+.4+i*.2);
tl.to(c,{x:-(i<2?30:i<4?14:4),duration:.5},T+2);}
tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["hindsight"] = ("""
<g><rect x="110" y="200" width="480" height="150" rx="22" fill="#2a2a30" stroke="#888" stroke-width="6"/><text x="350" y="285" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">मैच से पहले: "कौन जीतेगा?"</text></g>
<g class="af" opacity="0"><rect x="110" y="400" width="480" height="150" rx="22" fill="#2a2a30" stroke="#ffd34d" stroke-width="6"/><text x="350" y="485" text-anchor="middle" font-size="46" font-weight="800" fill="#ffd34d">बाद में: "मुझे तो पता था!"</text></g>
<text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">नतीजे के बाद सब आसान लगता है 😏</text>""",
"""
tl.to(q('.af'),{opacity:1,duration:.5},T+1.6);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["control"] = ("""
<g><rect x="200" y="260" width="300" height="200" rx="24" fill="#2a2a30" stroke="#888" stroke-width="6"/><text class="dc" x="350" y="400" text-anchor="middle" font-size="140" font-weight="800" fill="#fff">6</text></g>
<g class="hd"><circle cx="560" cy="200" r="28" fill="#ffb27a"/><rect x="520" y="180" width="30" height="80" rx="12" fill="#ffb27a" transform="rotate(30 535 220)"/></g>
<text class="tx" x="350" y="620" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">ज़ोर से फेंकें तो लगे बड़ा नंबर आएगा 🎲</text>""",
"""
tl.to(q('.hd'),{x:-40,y:30,rotation:-15,svgOrigin:'560px 200px',duration:.3,yoyo:true,repeat:2},T+.6);tl.to(q('.dc'),{rotation:10,svgOrigin:'350px 380px',duration:.15,yoyo:true,repeat:5},T+1.4);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["pareid"] = ("""
<rect x="190" y="180" width="320" height="360" rx="26" fill="#8a7a6a"/>
<circle cx="280" cy="330" r="30" fill="#222"/><circle cx="420" cy="330" r="30" fill="#222"/><path class="sm" d="M270 440 Q350 500 430 440" stroke="#222" stroke-width="16" fill="none" stroke-linecap="round"/>
<text class="tx" x="350" y="640" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">बेजान चीज़ों में भी चेहरे दिखते हैं 😮</text>""",
"""
tl.from(q('rect'),{opacity:0,duration:.5},T+.3);tl.from(q('circle'),{scale:0,svgOrigin:'350px 330px',duration:.5,stagger:.2},T+1);tl.from(q('.sm'),{opacity:0,duration:.4},T+1.8);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")

ART["rosy"] = ("""
<g><rect x="90" y="210" width="240" height="260" rx="26" fill="#2a2a30" stroke="#888" stroke-width="6"/><text x="210" y="300" text-anchor="middle" font-size="36" font-weight="800" fill="#aab">उस वक़्त</text><text x="210" y="390" text-anchor="middle" font-size="70">😩</text></g>
<g class="rs"><rect x="370" y="210" width="240" height="260" rx="26" fill="#2a2a30" stroke="#ff9fb8" stroke-width="6"/><text x="490" y="300" text-anchor="middle" font-size="36" font-weight="800" fill="#ff9fb8">अब याद करो</text><text x="490" y="390" text-anchor="middle" font-size="70">🥰</text></g>
<text class="tx" x="350" y="610" text-anchor="middle" font-size="42" font-weight="800" fill="#ffd34d" opacity="0">पुराने दिन ज़्यादा सुनहरे याद आते हैं ✨</text>""",
"""
tl.fromTo(q('.rs'),{opacity:0,x:60},{opacity:1,x:0,duration:.5},T+1.3);tl.to(q('.tx'),{opacity:1,duration:.4},T+3);""")


# ================================================================ DAY 10 ART (29 Dec) ===============================================
_TX = lambda s, y=690, c="#ffd34d", fs=40: f'<text x="350" y="{y}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{c}">{s}</text>'

ART["airseal"] = ("""
<g class="g0"><rect x="240" y="260" width="220" height="280" rx="20" fill="rgba(120,190,255,.35)" stroke="#fff" stroke-width="8"/><rect x="248" y="330" width="204" height="204" fill="#4f9bff" opacity=".8"/></g>
<rect class="cd" x="226" y="548" width="248" height="12" fill="#f4f1e8"/>
""" + _TX("हवा का दबाव कार्ड को रोके रखता है 💧"),
"""
tl.from(q('.g0'),{y:-80,opacity:0,duration:.5},T+.2);tl.to(q('.g0'),{rotation:180,svgOrigin:'350px 400px',duration:1,ease:'power2.inOut'},T+1.2);tl.to(q('.cd'),{y:-0,duration:.1},T+2.3);""")

ART["bridge"] = ("""
<rect x="100" y="400" width="130" height="160" fill="#8a6a45"/><rect x="470" y="400" width="130" height="160" fill="#8a6a45"/>
<g class="br"><rect x="220" y="392" width="260" height="10" fill="#f4f1e8"/></g>
<g class="br2" opacity="0"><path d="M220 400 l20 -30 l20 30 l20 -30 l20 30 l20 -30 l20 30 l20 -30 l20 30 l20 -30 l20 30 l20 -30 l20 30" stroke="#f4f1e8" stroke-width="6" fill="#f4f1e8"/></g>
<g class="co"></g>""" + _TX("मोड़ने से कागज़ मज़बूत हो जाता है 🌉"),
"""
const g=q('.co');const ns='http://www.w3.org/2000/svg';
tl.to(q('.br'),{y:30,duration:1,ease:'power2.in'},T+1);tl.to(q('.br'),{opacity:0,duration:.2},T+2);tl.to(q('.br2'),{opacity:1,duration:.3},T+2.3);
for(let i=0;i<4;i++){const c=document.createElementNS(ns,'circle');c.setAttribute('cx',290+i*40);c.setAttribute('cy',350);c.setAttribute('r',16);c.setAttribute('fill','#ffd34d');g.appendChild(c);tl.from(c,{y:-200,opacity:0,duration:.3},T+3+i*.25);}""")

ART["rbguitar"] = ("""
<rect x="200" y="260" width="300" height="300" rx="14" fill="#8a6a45"/><circle cx="350" cy="410" r="60" fill="#2a1a0c"/>
<line class="s1" x1="230" y1="300" x2="470" y2="300" stroke="#ffd34d" stroke-width="6"/><line class="s2" x1="230" y1="340" x2="470" y2="340" stroke="#ffd34d" stroke-width="3"/>
""" + _TX("पतला रबर बैंड ऊँची आवाज़ देता है 🎸"),
"""
tl.to(q('.s1'),{attr:{y1:285,y2:285},duration:.06,yoyo:true,repeat:9,ease:'none'},T+1);tl.to(q('.s2'),{attr:{y1:328,y2:328},duration:.03,yoyo:true,repeat:19,ease:'none'},T+2);""")

ART["eggarch"] = ("""
<g class="hd"><ellipse cx="350" cy="400" rx="80" ry="105" fill="#fff6dd" stroke="#d9c99a" stroke-width="4"/></g>
<g class="hd2"><path d="M330 330 v140 M370 330 v140" stroke="rgba(255,255,255,0)" /></g>
<path d="M350 170 l0 70" stroke="#ff5b8a" stroke-width="10" stroke-linecap="round"/><path d="M350 170 l-30 30 M350 170 l30 30" stroke="#ff5b8a" stroke-width="10" stroke-linecap="round"/>
<path d="M350 640 l0 -70" stroke="#ff5b8a" stroke-width="10" stroke-linecap="round"/><path d="M350 570 l-30 -30 M350 570 l30 -30" stroke="#ff5b8a" stroke-width="10" stroke-linecap="round"/>
""" + _TX("अंडे के सिरों पर दबाव, फिर भी नहीं टूटता 🥚", 700, fs=36),
"""
tl.to(q('.hd'),{scale:1.04,svgOrigin:'350px 400px',duration:.2,yoyo:true,repeat:5},T+1.4);""")

ART["tablecloth"] = ("""
<rect x="100" y="480" width="500" height="20" fill="#8a6a45"/><rect class="tc" x="130" y="472" width="440" height="10" fill="#e84b6a"/>
<rect class="pl" x="330" y="420" width="40" height="52" rx="8" fill="rgba(255,255,255,.7)"/>
""" + _TX("जड़ता: कपड़ा खिंचा, बर्तन वहीं रहे 🍽️"),
"""
tl.to(q('.tc'),{x:520,opacity:0,duration:.25,ease:'power4.in'},T+1.6);tl.to(q('.pl'),{y:2,duration:.15,yoyo:true,repeat:1},T+1.7);""")

ART["doublecone"] = ("""
<path d="M120 560 L350 470 L580 560" stroke="#8a6a45" stroke-width="12" fill="none"/><path d="M120 560 L350 520 L580 560" stroke="#8a6a45" stroke-width="12" fill="none" opacity="0"/>
<path d="M90 580 L350 430" stroke="#c9d3de" stroke-width="10" stroke-linecap="round"/><path d="M610 580 L350 430" stroke="#c9d3de" stroke-width="10" stroke-linecap="round"/>
<g class="cn"><path d="M300 470 L350 520 L400 470 L350 420Z" fill="#ffd34d" stroke="#b8860b" stroke-width="4"/></g>
""" + _TX("शंकु ऊपर चढ़ता दिखता है, पर असल में नीचे जाता है 🔺"),
"""
tl.fromTo(q('.cn'),{x:-130,y:100},{x:150,y:50,duration:3,ease:'none'},T+1);""")

ART["sugar"] = ("""
<rect x="110" y="320" width="200" height="240" rx="20" fill="rgba(255,100,60,.35)" stroke="#fff" stroke-width="8"/><rect x="390" y="320" width="200" height="240" rx="20" fill="rgba(80,170,255,.35)" stroke="#fff" stroke-width="8"/>
<rect class="c1" x="170" y="520" width="80" height="30" fill="#fff"/><rect class="c2" x="450" y="520" width="80" height="30" fill="#fff"/>
<text x="210" y="610" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">गर्म पानी</text><text x="490" y="610" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">ठंडा पानी</text>
""" + _TX("गर्म पानी में चीनी जल्दी घुलती है ☕"),
"""
tl.to(q('.c1'),{attr:{height:0},y:30,duration:1.2},T+1);tl.to(q('.c2'),{attr:{height:20},y:10,duration:3},T+1);""")

ART["rbheat"] = ("""
<g class="rb"><ellipse cx="350" cy="400" rx="150" ry="40" fill="none" stroke="#ff7a5a" stroke-width="16"/></g>
<circle class="th" cx="350" cy="250" r="30" fill="#4f9bff"/><rect x="340" y="160" width="20" height="90" fill="#fff"/>
""" + _TX("रबर खींचने पर थोड़ा गर्म होता है 🌡️"),
"""
tl.to(q('.rb'),{scaleX:1.5,svgOrigin:'350px 400px',duration:1.2},T+1);tl.to(q('.th'),{attr:{fill:'#ff5a3a'},duration:1.5},T+1.4);""")

ART["sundial"] = ("""
<circle class="sn" cx="140" cy="150" r="42" fill="#ffd34d"/><rect x="330" y="360" width="16" height="140" fill="#8a6a45"/>
<polygon class="sh" points="338,500 338,500 338,500" fill="rgba(0,0,0,.45)"/><rect x="100" y="500" width="500" height="14" fill="#4a7a4a"/>
""" + _TX("सूरज की ऊँचाई से परछाई छोटी-बड़ी होती है ☀️", fs=36),
"""
tl.to(q('.sn'),{x:420,y:-30,duration:3.5,ease:'none'},T+.8);
const sh=q('.sh');const o={v:0};tl.to(o,{v:1,duration:3.5,ease:'none',onUpdate:()=>{const x=338-250*(1-o.v)+ (o.v*0);const L=260-Math.abs(o.v-.5)*420;const dir=o.v<.5?-1:1;sh.setAttribute('points','338,500 338,512 '+(338+dir*L)+',512 '+(338+dir*L)+',506');}},T+.8);""")

ART["dissonance"] = ("""
<g><rect x="100" y="230" width="230" height="170" rx="22" fill="#2a2a30" stroke="#888" stroke-width="6"/><text x="215" y="330" text-anchor="middle" font-size="40" font-weight="800" fill="#fff">"मैं फ़िट हूँ"</text></g>
<g class="b"><rect x="370" y="230" width="230" height="170" rx="22" fill="#2a2a30" stroke="#ff5a6e" stroke-width="6"/><text x="485" y="330" text-anchor="middle" font-size="40" font-weight="800" fill="#ff5a6e">पर जिम छोड़ा</text></g>
<text class="x" x="350" y="500" text-anchor="middle" font-size="110" opacity="0">🤯</text>
""" + _TX("दो उल्टी बातें, तो दिमाग बहाना बना देता है", 640, fs=38),
"""
tl.from(q('.b'),{opacity:0,x:40,duration:.4},T+1.2);tl.to(q('.x'),{opacity:1,duration:.3},T+2.2);tl.to(q('.x'),{rotation:10,svgOrigin:'350px 470px',duration:.1,yoyo:true,repeat:5},T+2.3);""")

ART["negbias"] = ("""
<line x1="130" y1="400" x2="570" y2="400" stroke="#c99a5b" stroke-width="10"/><rect x="342" y="400" width="16" height="140" fill="#c99a5b"/>
<g class="bd"><circle cx="190" cy="340" r="50" fill="#ff5a6e"/><text x="190" y="355" text-anchor="middle" font-size="46">😡</text></g>
<g class="gd"><circle cx="510" cy="360" r="20" fill="#5ad07a"/><circle cx="470" cy="360" r="20" fill="#5ad07a"/><circle cx="550" cy="360" r="20" fill="#5ad07a"/><text x="510" y="300" text-anchor="middle" font-size="46">😊</text></g>
""" + _TX("एक बुरी बात, कई अच्छी बातों पर भारी 😞", 640, fs=38),
"""
tl.to(q('.bd'),{y:55,duration:.6,ease:'bounce.out'},T+1.2);tl.to(q('.gd'),{y:-55,duration:.6},T+1.2);""")

ART["ostrich"] = ("""
<ellipse cx="350" cy="440" rx="80" ry="55" fill="#b78a5a"/><rect x="330" y="300" width="24" height="130" fill="#b78a5a"/><circle class="hdd" cx="342" cy="290" r="28" fill="#b78a5a"/>
<path d="M0 560 H700" stroke="#8a6a45" stroke-width="10"/><rect x="0" y="560" width="700" height="50" fill="#6b4a2a"/>
<text class="bills" x="350" y="170" text-anchor="middle" font-size="100">📩</text>
""" + _TX("परेशानी देखने से बचो, तो वो और बढ़ती है 🙈", 665, fs=36),
"""
tl.to(q('.hdd'),{y:230,x:-5,duration:.8,ease:'power2.in'},T+1.4);tl.to(q('.bills'),{scale:1.5,svgOrigin:'350px 140px',duration:2,yoyo:true,repeat:1},T+2.2);""")

ART["overjust"] = ("""
<g><rect x="120" y="230" width="190" height="200" rx="22" fill="#2a2a30" stroke="#888" stroke-width="6"/><text x="215" y="305" text-anchor="middle" font-size="64">🎨</text><text x="215" y="380" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">शौक से</text></g>
<g class="b" ><rect x="390" y="230" width="190" height="200" rx="22" fill="#2a2a30" stroke="#ffd34d" stroke-width="6"/><text x="485" y="305" text-anchor="middle" font-size="64">💰</text><text x="485" y="380" text-anchor="middle" font-size="34" font-weight="800" fill="#ffd34d">इनाम से</text></g>
<text class="x" x="485" y="520" text-anchor="middle" font-size="90" opacity="0">😐</text>
""" + _TX("इनाम मिलने लगे, तो शौक का मज़ा कम हो सकता है", 650, fs=34),
"""
tl.from(q('.b'),{scale:.5,opacity:0,svgOrigin:'485px 330px',duration:.5},T+1.2);tl.to(q('.x'),{opacity:1,y:-20,duration:.4},T+2.4);""")

ART["freshstart"] = ("""
<rect x="150" y="190" width="400" height="360" rx="22" fill="#f4f1e8"/><rect x="150" y="190" width="400" height="70" rx="22" fill="#e84b6a"/>
<text class="dd" x="350" y="400" text-anchor="middle" font-size="150" font-weight="800" fill="#222">1</text><text x="350" y="245" text-anchor="middle" font-size="40" font-weight="800" fill="#fff">नई शुरुआत</text>
<text class="st" x="350" y="130" text-anchor="middle" font-size="80" opacity="0">✨</text>
""" + _TX("नई तारीख़ से नया शुरू करना आसान लगता है 📅", 650, fs=36),
"""
tl.from(q('.dd'),{scale:0,svgOrigin:'350px 380px',duration:.5,ease:'back.out(3)'},T+1);tl.to(q('.st'),{opacity:1,y:20,duration:.5},T+1.8);""")
