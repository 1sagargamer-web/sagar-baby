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
<g class="foam"></g><text x="350" y="690" text-anchor="middle" font-size="40" fill="#ffd9a0" font-weight="700">बेकिंग सोडा + सिरका = CO₂ गैस</text>""",
"""
const f=q('.foam');const N=26;
for(let i=0;i<N;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');const r=18+rng()*26;c.setAttribute('r',r);c.setAttribute('cx',350+(rng()-.5)*60);c.setAttribute('cy',290);c.setAttribute('fill',i%3?'#ff6a2b':'#ffb347');f.appendChild(c);
const dx=(rng()-.5)*420,dy=-(80+rng()*170),fall=330+rng()*200;
tl.fromTo(c,{x:0,y:0,opacity:0,scale:.3},{x:dx*.55,y:dy,opacity:1,scale:1,duration:.7,ease:'power2.out'},T+.8+i*.12);
tl.to(c,{x:dx,y:fall,duration:1.6,ease:'power1.in'},T+1.5+i*.12);}
tl.fromTo(q('path'),{scale:.9,transformOrigin:'350px 640px'},{scale:1,duration:.5,ease:'back.out(2)'},T);""")

# ---------------------------------------------------------------- science 2: density tower
ART["density"] = ("""
<rect x="180" y="150" width="240" height="460" rx="26" fill="rgba(255,255,255,.08)"/>
<rect class="l1" x="192" y="610" width="216" height="0" fill="#e08a00"/><rect class="l2" x="192" y="610" width="216" height="0" fill="#37d67a"/>
<rect class="l3" x="192" y="610" width="216" height="0" fill="#3d8bff"/><rect class="l4" x="192" y="610" width="216" height="0" fill="#ffe14d"/>
<rect x="180" y="150" width="240" height="460" rx="26" fill="none" stroke="#fff" stroke-width="12"/>
<g font-size="44" font-weight="700" fill="#fff"><text class="t1" x="450" y="560" opacity="0">शहद (सबसे भारी)</text><text class="t2" x="450" y="470" opacity="0">साबुन</text>
<text class="t3" x="450" y="380" opacity="0">पानी</text><text class="t4" x="450" y="290" opacity="0">तेल (सबसे हल्का)</text></g>""",
"""
const hs=[[1,90,520],[2,90,430],[3,90,340],[4,90,250]];
let b=610;const col=[ '#e08a00','#37d67a','#3d8bff','#ffe14d'];
[[1,520],[2,430],[3,340],[4,250]].forEach(([k,top],i)=>{const h=90+(k==4?0:0);
tl.to(q('.l'+k),{attr:{y:top+(i==3?0:0),height:610-top-(i>0?0:0)},duration:.9,ease:'power2.out'},T+.4+i*1.1);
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
<g class="bal"><ellipse cx="0" cy="0" rx="96" ry="120" fill="#ff4d6d"/><path d="M-14 120 L14 120 L0 140Z" fill="#ff4d6d"/><ellipse cx="-34" cy="-44" rx="20" ry="34" fill="rgba(255,255,255,.4)"/></g>
<g class="plus" font-size="46" font-weight="800" fill="#fff"><text x="-40" y="10">− − −</text></g>""",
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
<g class="gl"><rect class="w" x="250" y="300" width="200" height="150" fill="#43b3ff"/><rect x="250" y="190" width="200" height="260" rx="14" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="10"/>
<rect class="card" x="236" y="448" width="228" height="12" rx="4" fill="#fff6d6"/></g>
<g class="ar" opacity="0" fill="#ffd34d"><path d="M350 600 L310 540 L340 540 L340 480 L360 480 L360 540 L390 540Z"/><path d="M200 600 L170 550 L192 550 L192 500 L208 500 L208 550 L230 550Z"/><path d="M500 600 L470 550 L492 550 L492 500 L508 500 L508 550 L530 550Z"/></g>
<text x="350" y="690" text-anchor="middle" font-size="40" fill="#ffd34d" font-weight="700">हवा का दबाव नीचे से ऊपर धक्का देता है</text>""",
"""
const gl=q('.gl');gsap.set(gl,{svgOrigin:'350px 320px'});
tl.to(gl,{rotation:180,duration:1.5,ease:'power2.inOut'},T+.9);
tl.to(q('.w'),{attr:{y:300},duration:1.5,ease:'power2.inOut'},T+.9);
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
