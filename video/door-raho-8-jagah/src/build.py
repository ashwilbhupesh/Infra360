"""In 8 jagahon ke paas zameen mat lo. Checklist (danger-zone) format; drawn illustrations only."""
import json, os
P = "proj"
LINES = [
    "In 8 jagahon ke paas zameen bhool ke bhi mat lena. Paisa bhi phasega, ghar bhi toot sakta hai.",
    "Ek: high tension line. Line ke neeche naksha paas nahi hota, aur loan bhi mushkil.",
    "Do: nala ya bahav kshetra. Baarish mein ghar doobega, aur court ke aadesh pe bulldozer bhi chal sakta hai.",
    "Teen: gas pipeline. Pipeline ki patti pe kuch bhi banana mana hai. Neeche gas, upar ghar? Bilkul nahi.",
    "Chaar: shamshan ya kabristan. Kanoon mana nahi karta, par resale pe khareedar nahi milta.",
    "Paanch: railway line. 30 meter ke andar bina NOC banaya, toh illegal. Toda gaya, toh muavza bhi nahi.",
    "Chhe: jungle ka eco-sensitive zone. Nahargarh ke paas NGT ke sakht aadesh hain.",
    "Saat: highway ke bilkul kinaare. Sadak chaudi hui, toh aapka ghar bhi katega.",
    "Aath: purane smarak. ASI smarak ke 100 meter tak nirmaan mana, 300 meter tak permission chahiye.",
    "Bonus: master plan mein jahan sadak ya park hai, wahan bhi nahi. Reel save karo, aur plot dekhne wale dost ko bhejo.",
]
PUNCH = [("naksha", 'HT LINE KE NEECHE =', '<r>NAKSHA PAAS NAHI</r>'), ("Baarish", 'NALE PE GHAR =', '<r>BULLDOZER KA KHATRA</r>'),
         ("Neeche gas", 'NEECHE GAS, UPAR GHAR?', '<r>BILKUL NAHI</r>'), ("par resale", 'KANOON OK, PAR', '<r>RESALE MUSHKIL</r>'),
         ("Toda", 'BINA NOC =', '<r>MUAVZA BHI NAHI</r>'), ("Nahargarh", 'ESZ MEIN PLOT =', '<r>NGT KA KHATRA</r>'),
         ("Sadak chaudi", 'SADAK CHAUDI =', '<r>GHAR KATEGA</r>'), ("100 meter", '<r>100 M: NIRMAAN MANA</r>', '<y>300 M: PERMISSION</y>')]
VOICE = os.path.exists("rec/phrases.json")
if VOICE: PH = json.load(open("rec/phrases.json"))
else:
    PH = []; t = .2
    for l in LINES:
        d = len(l) / 15 + .2; PH.append({"s": round(t, 2), "e": round(t + d, 2), "t": l}); t += d + .3
def S(k): return PH[k]["s"]
def E(k): return PH[k]["e"]
def tchar(k, ci):
    ph = PH[k]; parts = ph.get("parts") or [ph]; pos = 0
    for p in parts:
        L = len(p["t"]) + 1
        if ci <= pos + L or p is parts[-1]:
            f = min(1, max(0, (ci - pos) / max(1, L - 1))); return p["s"] + (p["e"] - p["s"]) * f
        pos += L
    return E(k)
def wt(k, w, n=1):
    s = PH[k]["t"].lower(); i = -1
    for _ in range(n): i = s.find(w.lower(), i + 1)
    assert i >= 0, (k, w); return round(tchar(k, i), 2)
END = round(E(9) + .3, 2) if VOICE else round(E(9) + 2.2, 2)
H, J, SFX = [], [], []
def sfx(n, t, v=.3): SFX.append(f'<audio id="sx{len(SFX)}" class="clip" src="assets/sfx/{n}.mp3" data-start="{max(0, t):.2f}" data-duration="2" data-track-index="{20 + len(SFX)}" data-volume="{v}"></audio>')
def show(sel, t, until=None, f="{opacity:0, y:30}", to='opacity:1, y:0, duration:.35, ease:"power3.out"'):
    if until is not None and until < t + .55: until = t + .55
    J.append(f'tl.fromTo("{sel}", {f}, {{{to}, immediateRender:false}}, {t:.2f});')
    if until is not None: J.append(f'tl.to("{sel}", {{opacity:0, duration:.25}}, {until - .25:.2f});')
GOLD, RED = "#E9B949", "#E31E24"

# ---------- talking-head layer (placeholder until recording arrives) ----------
if os.path.exists(f"{P}/assets/talk.mp4"):
    H.append(f'<video id="talk" class="clip" src="assets/talk.mp4" data-start="0" data-duration="{END}" data-track-index="2" muted playsinline></video>')
else:
    H.append('<div id="talk" class="ph"><div class="img" ></div><div class="you"><i>&#127909;</i><b>AAPKA VIDEO</b><span>talking head yahan aayega</span></div></div>')
H.append('<div class="pl" id="pl2"><div class="pc"><svg viewBox="0 0 24 24"><path d="M22 3 9.2 10.1M22 3l-7 18-3.8-7.9L3 10.2z"/></svg><b>SHARE</b><span>doston ko</span></div></div>')
H.append('<div id="topg"><div class="im"></div><div class="sw"></div></div>')
J.append(f'tl.set("#topg", {{opacity:0}}, 0); tl.to("#topg", {{opacity:1, duration:.35}}, {S(1) - .35:.2f}); tl.fromTo("#topg .sw", {{x:0}}, {{x:2000, duration:3.5, repeat:{int(END / 3.5) + 1}, ease:"none", immediateRender:false}}, 0); tl.fromTo("#topg .im", {{scale:1}}, {{scale:1.25, duration:{END:.2f}, ease:"none", immediateRender:false}}, 0);')
H.append('<div id="case"><b>CASE 02</b> | ASHWILLPOWER FILES | <i>illustrative &middot; niyam jagah ke hisaab se alag</i><em>@ASHWILLPOWER</em></div>')
show("#case", S(0), None, "{opacity:0}", "opacity:1, duration:.3")

# ---------- 0 HOOK ----------
H.append('<div id="hook"><b class="l1">IN 8 JAGAHON KE PAAS</b><b class="l2">ZAMEEN MAT LO</b><b class="l3">paisa bhi phasega&hellip;</b></div>')
show("#hook", S(0) + .05, S(1) - .1, "{opacity:0}", "opacity:1, duration:.1")
J.append(f'tl.fromTo("#hook .l1", {{opacity:0, x:-80}}, {{opacity:1, x:0, duration:.3, ease:"expo.out", immediateRender:false}}, {S(0) + .05:.2f});')
J.append(f'tl.fromTo("#hook .l2", {{opacity:0, scaleX:0, transformOrigin:"0% 50%"}}, {{opacity:1, scaleX:1, duration:.35, ease:"expo.out", immediateRender:false}}, {wt(0, "zameen") - .1:.2f});')
J.append(f'tl.fromTo("#hook .l3", {{opacity:0, x:60}}, {{opacity:1, x:0, duration:.3, immediateRender:false}}, {wt(0, "Paisa") - .1:.2f});')
J.append(f'tl.fromTo("#hook .l2", {{x:-6}}, {{x:6, duration:.06, repeat:7, yoyo:true, immediateRender:false}}, {wt(0, "toot") - .05:.2f});')
sfx("impact-bass-1", S(0) + .05, .4); sfx("impact-bass-1", wt(0, "zameen"), .4); sfx("impact-bass-1", wt(0, "toot"), .3)

# ---------- BOARD ----------
TT = [("HIGH TENSION LINE", "Corridor mein naksha nahi"), ("NALA / BAHAV", "Baarish + bulldozer"), ("GAS PIPELINE", "Patti pe nirmaan mana"),
      ("SHAMSHAN", "Resale mushkil"), ("RAILWAY LINE", "30 m tak NOC"), ("JUNGLE / ESZ", "NGT ke aadesh"),
      ("HIGHWAY KINAARE", "Chaudikaran mein katega"), ("PURANA SMARAK", "ASI: 100 m mana")]
MEAN = ["Line ke neeche naksha paas nahi", "Baarish mein doobega, bulldozer", "Pipeline patti pe kuch nahi", "Kanoon ok, khareedar nahi",
        "30 m andar bina NOC = illegal", "Eco-sensitive zone, NGT", "Sadak chaudi = ghar katega", "100 m mana, 300 m permission"]
B0 = wt(0, "8 jagahon")
H.append('<div id="brd"><div class="bh">IN 8 JAGAHON SE DOOR RAHO</div>' + "".join(f'<div class="row" id="rw{n}"><div class="no">{n + 1:02d}</div><div class="ti">{a}</div><div class="me"><span>{MEAN[n]}</span></div></div>' for n, (a, _) in enumerate(TT)) + '</div>')
J.append(f'tl.fromTo("#brd", {{opacity:0, y:80}}, {{opacity:1, y:0, duration:.4, ease:"expo.out", immediateRender:false}}, {B0 - .1:.2f});')
J.append(f'tl.fromTo("#brd .row", {{opacity:0, x:-60}}, {{opacity:.5, x:0, duration:.25, stagger:.13, ease:"power3.out", immediateRender:false}}, {B0 + .2:.2f});')
sfx("whoosh", B0 - .1, .3)

# ---------- POINTS ----------
def head(n):
    k = n + 1; t = S(k); u = S(k + 1) - .05
    P = wt(k, PUNCH[n][0]); w = round(P - .1, 2)
    J.append(f'tl.fromTo("#pu{n} b", {{opacity:0, y:40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.3, stagger:.25, ease:"back.out(2)", immediateRender:false}}, {P - .05:.2f}); tl.to("#pu{n}", {{opacity:0, duration:.2}}, {u - .2:.2f}); tl.set("#pu{n}", {{opacity:1}}, 0);')
    sfx("impact-bass-1", P, .35)
    a, sub = TT[n]
    if n: H.append('</div>')
    H.append(f'<div class="pun" id="pu{n}"><b>{PUNCH[n][1]}</b><b>{PUNCH[n][2]}</b></div>')
    H.append(f'<div class="pt" id="pt{n}">')
    J.append(f'tl.set("#pt{n}", {{opacity:0}}, 0); tl.set("#pt{n}", {{opacity:1}}, {t - .1:.2f}); tl.to("#pt{n}", {{opacity:.55, duration:.3}}, {P - .15:.2f}); tl.to("#pt{n}", {{opacity:0, duration:.25}}, {u - .25:.2f});')
    J.append(f'tl.fromTo("#pt{n}", {{scale:1, y:0}}, {{scale:1.05, y:-14, duration:{u - t:.2f}, ease:"none", immediateRender:false}}, {t:.2f});')
    J.append(f'tl.to("#rw{n}", {{opacity:1, scale:1.04, duration:.3, ease:"back.out(2)"}}, {t - .05:.2f}); tl.to("#rw{n} .ti, #rw{n} .me", {{backgroundColor:"#ffffff", boxShadow:"0 0 0 4px #E31E24", duration:.2}}, {t - .05:.2f}); tl.to("#rw{n} .no", {{backgroundColor:"#E31E24", duration:.2}}, {t - .05:.2f});')
    J.append(f'tl.fromTo("#rw{n} .me span", {{opacity:0, x:30}}, {{opacity:1, x:0, duration:.3, immediateRender:false}}, {t + .35:.2f});')
    J.append(f'tl.to("#rw{n}", {{scale:1, duration:.2}}, {u:.2f}); tl.to("#rw{n} .ti, #rw{n} .me", {{backgroundColor:"#F5CE3E", boxShadow:"0 0 0 0px #E31E24", duration:.2}}, {u:.2f}); tl.to("#rw{n} .no", {{backgroundColor:"#E31E24", duration:.2}}, {u:.2f});')
    H.append(f'<div class="hd" id="hd{n}"><div class="num">#{n + 1}</div><div class="bar"><b>{a}</b></div><span>{sub}</span></div>')
    J.append(f'tl.fromTo("#hd{n} .num", {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:.45, ease:"expo.out", immediateRender:false}}, {t - .05:.2f});')
    J.append(f'tl.fromTo("#hd{n} .bar", {{opacity:0, scaleX:0, transformOrigin:"50% 50%"}}, {{opacity:1, scaleX:1, duration:.35, ease:"expo.out", immediateRender:false}}, {t + .05:.2f});')
    J.append(f'tl.fromTo("#hd{n} span", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3, immediateRender:false}}, {t + .3:.2f});')
    J.append(f'tl.set("#hd{n}", {{opacity:1}}, {t - .05:.2f}); tl.set("#hd{n}", {{opacity:0}}, 0);')
    sfx("whoosh-short", t - .1, .3); sfx("impact-bass-1", t + .05, .25)
    return k, t, u
def pops(sel, t, gap=.25):
    J.append(f'tl.fromTo("{sel}", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.3, stagger:{gap}, ease:"back.out(2.5)", immediateRender:false}}, {t:.2f});')
def draw(sel, t, d=.8):
    J.append(f'tl.fromTo("{sel}", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:{d}, stagger:.12, ease:"power2.inOut", immediateRender:false}}, {t:.2f});')
PHOTO_END = {}
def photo(n, imgs, t, u, hx, hy, tag, hr=110, lab="Asli tasveer"):
    """Real photo card: zoom/pan, light sweep, pulsing danger ring, KHATRA stamp; then hands over to the diagram."""
    e = round(t + max(2.4, .45 * (u - t)), 2); PHOTO_END[n] = e
    ims = "".join(f'<div class="im" id="pi{n}_{j}" style="background-image:url(assets/img/{im}.jpg)"></div>' for j, im in enumerate(imgs))
    H.append(f'<div class="ph" id="ph{n}">{ims}<div class="sw2"></div><div class="vg"></div>'
             f'<div class="hot" id="ho{n}" style="left:{hx}%;top:{hy}%;width:{2 * hr}px;height:{2 * hr}px;margin:-{hr}px 0 0 -{hr}px"><i></i><i></i></div>'
             f'<div class="tag" id="tg{n}">&#9888; {tag}</div><div class="kh" id="kh{n}">KHATRA</div><small class="ri">{lab}</small></div>')
    J.append(f'tl.fromTo("#ph{n}", {{opacity:0, y:60, rotation:-3, scale:.9}}, {{opacity:1, y:0, rotation:0, scale:1, duration:.45, ease:"back.out(1.6)", immediateRender:false}}, {t + .2:.2f}); tl.to("#ph{n}", {{opacity:0, scale:.92, y:-30, duration:.3}}, {e - .3:.2f});')
    d = e - t
    for j in range(len(imgs)):
        a = t + d * j / len(imgs); b = t + d * (j + 1) / len(imgs)
        J.append(f'tl.fromTo("#pi{n}_{j}", {{scale:1.02, xPercent:{-2 if j % 2 else 2}}}, {{scale:1.18, xPercent:{2 if j % 2 else -2}, duration:{b - a + .4:.2f}, ease:"none", immediateRender:false}}, {a:.2f});')
        if j: J.append(f'tl.fromTo("#pi{n}_{j}", {{opacity:0}}, {{opacity:1, duration:.3, immediateRender:false}}, {a:.2f});')
    J.append(f'tl.fromTo("#ph{n} .sw2", {{xPercent:-150}}, {{xPercent:250, duration:.9, ease:"power2.inOut", immediateRender:false}}, {t + .5:.2f});')
    J.append(f'tl.fromTo("#ho{n}", {{opacity:0, scale:2.2}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2)", immediateRender:false}}, {t + .8:.2f});')
    J.append(f'tl.fromTo("#ho{n} i", {{scale:1, opacity:.9}}, {{scale:1.7, opacity:0, duration:.9, stagger:.45, repeat:{int(d) + 1}, ease:"power1.out", immediateRender:false}}, {t + 1:.2f});')
    J.append(f'tl.fromTo("#tg{n}", {{opacity:0, x:-80}}, {{opacity:1, x:0, duration:.35, ease:"expo.out", immediateRender:false}}, {t + .6:.2f});')
    J.append(f'tl.fromTo("#kh{n}", {{opacity:0, scale:2.6, rotation:-20}}, {{opacity:1, scale:1, rotation:-10, duration:.3, ease:"back.out(2)", immediateRender:false}}, {t + 1.3:.2f});')
    sfx("pop", t + .8, .25); sfx("impact-bass-1", t + 1.3, .3)
def gfx(n, svg, t, u):
    if n in PHOTO_END: t = PHOTO_END[n] - .25
    H.append(f'<div class="gfx" id="g{n}"><svg class="dz" viewBox="0 0 980 580">{svg}</svg><small class="ill">Illustrative &middot; niyam jagah ke hisaab se alag, vibhag se confirm karein</small></div>')
    show(f"#g{n}", t + .25, None, "{opacity:0, y:40}", 'opacity:1, y:0, duration:.35, ease:"power3.out"')
def xmark(i, x, y, s=1):
    return f'<g id="{i}" class="xm" transform="translate({x} {y}) scale({s})"><circle r="62"/><path d="M-30 -30 L30 30 M30 -30 L-30 30"/></g>'
def stamp(i, x, y, txt, cls="st"):
    return f'<g id="{i}" class="{cls}" transform="translate({x} {y}) rotate(-8)"><rect x="-{len(txt) * 17 + 30}" y="-42" width="{len(txt) * 34 + 60}" height="84" rx="10"/><text y="18" text-anchor="middle">{txt}</text></g>'
HOUSE = lambda i, x, y, s=1: f'<g id="{i}" class="hs" transform="translate({x} {y}) scale({s})"><path d="M-70 0 V-80 L0 -140 L70 -80 V0 Z"/><rect x="-20" y="-55" width="40" height="55" class="dr"/><rect x="-55" y="-75" width="26" height="24" class="wn"/><rect x="29" y="-75" width="26" height="24" class="wn"/></g>'
def tower(x):
    return (f'<g class="tw" transform="translate({x} 0)"><path d="M-60 520 L-12 120 L12 120 L60 520 M-48 420 L48 420 M-36 320 L36 320 M-24 220 L24 220 M-48 420 L36 320 M48 420 L-36 320 M-36 320 L24 220 M36 320 L-24 220"/>'
            f'<path d="M-90 150 H90 M-70 190 H70"/></g>')

# 1 HT line
k, t, u = head(0)
photo(0, ['p_ht'], t, u, 45, 45, "HIGH TENSION TOWER")
wires = "".join(f'<path class="wr" pathLength="1" d="M{150} {150 + j * 40} Q490 {300 + j * 40} {830} {150 + j * 40}"/>' for j in range(2)) + "".join(f'<path class="wr" pathLength="1" d="M{150} {150 + j * 40} Q490 {300 + j * 40} {830} {150 + j * 40}"/>' for j in range(2))
gfx(0, '<rect class="cor" id="cor0" x="150" y="140" width="680" height="400"/><text class="lb" id="lb0" x="490" y="585" text-anchor="middle">SAFETY CORRIDOR</text>' + tower(150) + tower(830) + wires +
    '<path id="zap0" class="zap" d="M470 260 l20 30 l-14 6 l22 34"/>' + HOUSE("h0", 490, 520, .9) + xmark("x0", 490, 420), t, u)
pops("#g0 .tw", t + .35, .15); draw("#g0 .wr", t + .6)
J.append(f'tl.fromTo("#zap0", {{opacity:0}}, {{opacity:1, duration:.08, repeat:{int((u - t) / .5)}, yoyo:true, repeatDelay:.35, immediateRender:false}}, {t + 1.3:.2f});')
J.append(f'tl.fromTo("#cor0, #lb0", {{opacity:0}}, {{opacity:1, duration:.3, immediateRender:false}}, {wt(k, "neeche") - .1:.2f});')
pops("#h0", wt(k, "neeche")); pops("#x0", wt(k, "naksha") + .2); sfx("pop", wt(k, "neeche"), .3); sfx("impact-bass-1", wt(k, "naksha") + .2, .3)

# 2 Nala / bahav
k, t, u = head(1)
photo(1, ['p_nala'], t, u, 54, 60, "NALA / BAHAV KSHETRA")
gfx(1, '<path class="gr" d="M0 200 L300 210 L420 420 L560 420 L680 210 L980 200 V580 H0 Z"/>'
    '<g id="wv1"><path class="wa" d="M-400 400 q60 -22 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 V440 H-400 Z"/></g>'
    '<rect id="fl1" class="fld" x="300" y="210" width="380" height="210"/>' + HOUSE("h1", 490, 420, .8) +
    '<text class="lb" x="490" y="500" text-anchor="middle">BAHAV KSHETRA</text>' + stamp("s1", 760, 110, "BULLDOZER?"), t, u)
J.append(f'tl.fromTo("#wv1", {{x:0}}, {{x:240, duration:2, repeat:{int((u - t) / 2) + 1}, ease:"none", immediateRender:false}}, {t:.2f});')
pops("#h1", t + .5)
J.append(f'tl.fromTo("#fl1", {{scaleY:0, transformOrigin:"50% 100%"}}, {{scaleY:1, duration:1.2, ease:"power1.in", immediateRender:false}}, {wt(k, "Baarish") - .1:.2f});'); sfx("whoosh", wt(k, "Baarish"), .3)
pops("#s1", wt(k, "bulldozer") - .2); sfx("impact-bass-1", wt(k, "bulldozer"), .3)

# 3 Gas pipeline
k, t, u = head(2)
photo(2, ['p_gas', 'p_gas2'], t, u, 50, 62, "GAS PIPELINE", lab="Tasveer + 3D render")
gfx(2, '<rect class="gr2" x="0" y="300" width="980" height="280"/><line class="sf" x1="0" y1="300" x2="980" y2="300"/>'
    '<rect id="rou2" class="rou" x="330" y="40" width="320" height="540"/><text class="lb" id="lr2" x="490" y="70" text-anchor="middle">PIPELINE PATTI</text>'
    '<rect class="pipe" x="-20" y="440" width="1020" height="70" rx="35"/><path id="fl2" class="pfl" d="M0 475 H980"/><text class="pt2" x="170" y="488">GAS</text>'
    '<g class="mk" id="mk2"><rect x="760" y="140" width="16" height="160"/><rect x="680" y="96" width="176" height="78" rx="6"/><text x="768" y="132" text-anchor="middle">PIPELINE</text><text x="768" y="158" text-anchor="middle">KHUDAI MANA</text></g>'
    + HOUSE("h2", 490, 300, .85) + xmark("x2", 490, 220), t, u)
J.append(f'tl.fromTo("#fl2", {{strokeDashoffset:0}}, {{strokeDashoffset:-400, duration:2, repeat:{int((u - t) / 2) + 1}, ease:"none", immediateRender:false}}, {t:.2f});')
pops("#mk2", t + .5); J.append(f'tl.fromTo("#rou2, #lr2", {{opacity:0}}, {{opacity:1, duration:.3, immediateRender:false}}, {wt(k, "patti") - .1:.2f});')
pops("#h2", wt(k, "Neeche gas") + .4); pops("#x2", wt(k, "Bilkul") - .1); sfx("impact-bass-1", wt(k, "Bilkul"), .3)

# 4 Shamshan
k, t, u = head(3)
photo(3, ['p_shm'], t, u, 72, 66, "SHAMSHAN")
gfx(3, '<g id="ch3" class="chh"><path d="M60 330 H380 M90 330 V200 M350 330 V200 M70 200 H370 L220 110 Z"/><path class="fm" id="fm3" d="M220 300 q-30 -40 0 -80 q30 40 0 80"/></g><text class="lb" x="220" y="390" text-anchor="middle">SHAMSHAN</text>'
    '<g class="chart"><rect x="470" y="60" width="460" height="330" rx="16"/><text x="500" y="110" class="ct">RESALE VALUE</text><path id="ln3" pathLength="1" class="dn" d="M510 160 L620 190 L700 230 L780 300 L890 350"/></g>'
    '<g id="ok3" class="bd ok"><rect x="80" y="440" width="380" height="80" rx="14"/><text x="270" y="495" text-anchor="middle">KANOON: OK &#10004;</text></g>'
    '<g id="no3" class="bd no"><rect x="520" y="440" width="380" height="80" rx="14"/><text x="710" y="495" text-anchor="middle">KHAREEDAR: &#10008;</text></g>', t, u)
pops("#ch3", t + .4); J.append(f'tl.fromTo("#fm3", {{scale:.9, transformOrigin:"50% 100%"}}, {{scale:1.12, duration:.3, repeat:{int((u - t) / .3)}, yoyo:true, immediateRender:false}}, {t:.2f});')
pops("#g3 .chart", t + .9); draw("#ln3", wt(k, "resale") - .2, 1)
pops("#ok3", wt(k, "Kanoon") - .1); pops("#no3", wt(k, "khareedar") - .1); sfx("pop", wt(k, "Kanoon"), .3); sfx("impact-bass-1", wt(k, "khareedar"), .3)

# 5 Railway
k, t, u = head(4)
photo(4, ['p_rail'], t, u, 62, 50, "RAILWAY TRACK")
sl = "".join(f'<rect class="slp" x="{x}" y="60" width="16" height="90"/>' for x in range(10, 980, 50))
gfx(4, sl + '<line class="rl" x1="0" y1="80" x2="980" y2="80"/><line class="rl" x1="0" y1="130" x2="980" y2="130"/>'
    '<g id="tr4" class="trn"><rect x="0" y="40" width="420" height="120" rx="16"/><rect x="30" y="62" width="60" height="40" class="tw2"/><rect x="120" y="62" width="60" height="40" class="tw2"/><rect x="210" y="62" width="60" height="40" class="tw2"/><rect x="300" y="62" width="60" height="40" class="tw2"/></g>'
    '<rect id="z4" class="cor" x="0" y="170" width="980" height="270"/><line class="bl" x1="0" y1="440" x2="980" y2="440"/>'
    '<g id="ms4" class="ms"><path d="M120 180 V430 M100 200 L120 175 L140 200 M100 410 L120 435 L140 410"/><text x="150" y="330">30 METER</text></g>'
    + HOUSE("h4", 650, 420, .8) + stamp("s4", 650, 230, "NOC?"), t, u)
J.append(f'tl.fromTo("#tr4", {{x:1100}}, {{x:-1500, duration:2.6, repeat:{int((u - t) / 2.6) + 1}, ease:"none", immediateRender:false}}, {t + .2:.2f});'); sfx("whoosh", t + .6, .25)
J.append(f'tl.fromTo("#z4, #ms4", {{opacity:0}}, {{opacity:1, duration:.3, immediateRender:false}}, {wt(k, "30 meter") - .1:.2f});')
pops("#h4", wt(k, "bina NOC") - .2); pops("#s4", wt(k, "NOC") - .05); sfx("impact-bass-1", wt(k, "NOC"), .3)

# 6 ESZ
k, t, u = head(5)
photo(5, ['p_esz'], t, u, 28, 52, "ESZ KE ANDAR PLOT", lab="AI illustration")
trees = "".join(f'<path class="tr" d="M{x} {y} l-26 50 h52 Z M{x} {y + 20} l-30 56 h60 Z"/>' for x, y in [(430, 200), (490, 170), (550, 200), (460, 260), (520, 250), (490, 310)])
gfx(5, '<circle class="ring" id="rg5" cx="490" cy="290" r="270"/><circle class="snc" cx="490" cy="290" r="150"/>' + trees +
    '<text class="lb" x="490" y="470" text-anchor="middle">SANCTUARY</text><text class="lb2" x="490" y="30" text-anchor="middle">ECO-SENSITIVE ZONE</text>'
    + HOUSE("h5", 820, 470, .6) + stamp("s5", 790, 330, "NGT"), t, u)
J.append(f'tl.fromTo("#rg5", {{rotation:0, svgOrigin:"490 290"}}, {{rotation:90, duration:{u - t:.2f}, ease:"none", immediateRender:false}}, {t:.2f});')
pops("#g5 .tr", t + .4, .08); pops("#h5", wt(k, "eco") - .1); pops("#s5", wt(k, "NGT") - .1); sfx("impact-bass-1", wt(k, "NGT"), .3)

# 7 Highway
k, t, u = head(6)
photo(6, ['p_hwy'], t, u, 45, 62, "HIGHWAY CHAUDIKARAN")
gfx(6, '<rect id="rd6" class="road" x="0" y="80" width="980" height="200"/><line id="ln6" class="lane" x1="0" y1="180" x2="980" y2="180"/>'
    '<line class="bln" x1="0" y1="340" x2="980" y2="340"/><text class="lb" x="20" y="330">BUILDING LINE</text>'
    '<g id="car6" class="car"><rect x="0" y="110" width="150" height="60" rx="14"/></g>' + HOUSE("h6", 600, 470, .9) +
    '<rect id="cut6" class="cut" x="460" y="280" width="280" height="80"/>', t, u)
J.append(f'tl.fromTo("#ln6", {{strokeDashoffset:0}}, {{strokeDashoffset:-300, duration:1, repeat:{int(u - t) + 1}, ease:"none", immediateRender:false}}, {t:.2f});')
J.append(f'tl.fromTo("#car6", {{x:-200}}, {{x:1200, duration:1.6, repeat:{int((u - t) / 1.6) + 1}, ease:"none", immediateRender:false}}, {t + .2:.2f});')
pops("#h6", t + .6)
cw = wt(k, "chaudi")
J.append(f'tl.fromTo("#rd6", {{scaleY:1, transformOrigin:"50% 0%"}}, {{scaleY:1.4, duration:.6, ease:"power2.inOut", immediateRender:false}}, {cw - .1:.2f}); tl.fromTo("#cut6", {{opacity:0}}, {{opacity:1, duration:.2, immediateRender:false}}, {wt(k, "katega") - .15:.2f});')
sfx("whoosh", cw, .3); sfx("impact-bass-1", wt(k, "katega"), .3)

# 8 ASI smarak
k, t, u = head(7)
photo(7, ['p_asi'], t, u, 30, 42, "PROTECTED MONUMENT")
gfx(7, '<circle id="c300" class="c3" cx="490" cy="300" r="280"/><circle id="c100" class="c1" cx="490" cy="300" r="150"/>'
    '<g class="mon"><path d="M420 330 V260 H560 V330 Z M430 260 Q490 170 550 260 Z M486 190 V160 M470 330 V290 Q490 270 510 290 V330"/><rect x="400" y="330" width="180" height="20"/></g>'
    '<text class="lb" id="t100" x="490" y="420" text-anchor="middle">100 M: MANA</text><text class="lb2" id="t300" x="490" y="560" text-anchor="middle">300 M: PERMISSION</text>', t, u)
pops("#g7 .mon", t + .4)
J.append(f'tl.fromTo("#c100, #t100", {{scale:0, opacity:0, svgOrigin:"490 300"}}, {{scale:1, opacity:1, duration:.5, ease:"back.out(1.6)", immediateRender:false}}, {wt(k, "100") - .15:.2f});')
J.append(f'tl.fromTo("#c300, #t300", {{scale:0, opacity:0, svgOrigin:"490 300"}}, {{scale:1, opacity:1, duration:.5, ease:"back.out(1.6)", immediateRender:false}}, {wt(k, "300") - .15:.2f});')
sfx("pop", wt(k, "100"), .3); sfx("pop", wt(k, "300"), .3)
H.append('</div>')

# ---------- BONUS + CTA ----------
H.append('<div id="bon"><b>BONUS</b><span>MASTER PLAN MEIN<br/><y>SADAK</y> YA <y>PARK</y>?</span><em>WAHAN BHI NAHI</em></div>')
show("#bon", S(9) - .05, wt(9, "Reel") - .1, "{opacity:0, scale:.8}", 'opacity:1, scale:1, duration:.35, ease:"back.out(2)"'); sfx("impact-bass-1", wt(9, "nahi"), .3)
J.append(f'tl.fromTo("#bon em", {{opacity:0, scale:2}}, {{opacity:1, scale:1, duration:.3, immediateRender:false}}, {wt(9, "nahi") - .2:.2f});')
H.append('<div id="cta"><div class="ok">&#10004; 8 JAGAH YAAD RAKHO</div><div class="cm">REEL <b>SAVE</b> KARO</div><span>plot dekhne se pehle</span><div class="sh">&#10150; Dost ko bhejo</div><svg class="bk" viewBox="0 0 24 24"><path d="M6 2h12a1 1 0 0 1 1 1v19l-7-4.5L5 22V3a1 1 0 0 1 1-1z"/></svg></div>')
c0 = wt(9, "Reel")
show("#cta", c0 - .1, None, "{opacity:0, y:-40}", 'opacity:1, y:0, duration:.4, ease:"expo.out"')
J.append(f'tl.fromTo("#cta .bk", {{opacity:0, scale:.3, y:60}}, {{opacity:1, scale:1, y:0, duration:.5, ease:"back.out(2)", immediateRender:false}}, {c0 + .2:.2f}); tl.to("#cta .bk", {{scale:1.15, rotation:-6, duration:.45, yoyo:true, repeat:1, ease:"sine.inOut"}}, {c0 + .7:.2f});')
J.append(f'tl.to("#cta .cm b", {{scale:1.12, duration:.3, yoyo:true, repeat:3}}, {wt(9, "save"):.2f});'); sfx("sparkle", wt(9, "save"), .35)
s2 = wt(9, "bhejo") - .3
J.append(f'tl.to("#cta .bk", {{opacity:0, scale:.4, duration:.2}}, {s2 - .45:.2f}); tl.set("#pl2", {{opacity:1}}, {s2 - .45:.2f}); tl.fromTo("#pl2", {{x:-300, y:1300, rotation:-30, scale:.6}}, {{x:415, y:640, rotation:-6, scale:1, duration:.55, ease:"back.out(1.3)", immediateRender:false}}, {s2 - .45:.2f}); tl.to("#pl2 .pc svg", {{x:16, y:-16, duration:.25, yoyo:true, repeat:7, ease:"sine.inOut"}}, {s2 + .15:.2f}); tl.set("#pl2", {{opacity:0}}, 0);')
J.append(f'tl.fromTo("#cta .sh", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.5)", immediateRender:false}}, {s2 - .2:.2f});'); sfx("whoosh", s2 - .5, .35)

# ---------- hook captions ----------
HI = ["8 jagahon", "mat lena", "Paisa", "toot"]
def hl(t):
    for h in sorted(HI, key=len, reverse=True):
        i = t.lower().find(h.lower())
        if i >= 0 and "<span" not in t[max(0, i - 25):i]: t = t[:i] + '<span class="y">' + t[i:i + len(h)] + '</span>' + t[i + len(h):]
    return t
ci = 0
for n, ph in enumerate(PH[:1]):
    words = ph["t"].split(); chunks = []; cur = ""
    for w_ in words:
        if cur and len(cur) + 1 + len(w_) > 22: chunks.append(cur); cur = w_
        else: cur = (cur + " " + w_).strip()
    chunks.append(cur)
    nx = PH[n + 1]["s"]; pos = 0
    for j, c in enumerate(chunks):
        a_, b_ = tchar(n, pos), tchar(n, pos + len(c)); pos += len(c) + 1
        b_ = min(b_ + .2, nx - .05) if j == len(chunks) - 1 else b_
        H.append(f'<div class="cp" id="cp{ci}"><div>{hl(c)}</div></div>')
        J.append(f'tl.fromTo("#cp{ci}", {{opacity:0, scale:.88}}, {{opacity:1, scale:1, duration:.1, immediateRender:false}}, {max(.02, a_ - .04):.2f}); tl.to("#cp{ci}", {{opacity:0, duration:.04}}, {max(a_ + .1, b_ - .04):.2f});')
        ci += 1

CSS = """@font-face{font-family:Deva;font-weight:700;src:url(assets/fonts/deva.woff2)}@font-face{font-family:Anton;src:url(assets/fonts/anton.woff2)}@font-face{font-family:Mont;font-weight:700;src:url(assets/fonts/mont700.woff2)}@font-face{font-family:Mont;font-weight:800;src:url(assets/fonts/mont800.woff2)}@font-face{font-family:Mont;font-weight:900;src:url(assets/fonts/mont900.woff2)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif;background:#000}
#talk{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}#talk.ph .img{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#3a3a3a,#111)}
#talk .you{position:absolute;left:0;right:0;top:640px;text-align:center;color:rgba(255,255,255,.55)}#talk .you i{font-size:90px;font-style:normal}#talk .you b{display:block;font:400 70px Anton}#talk .you span{font:800 26px Mont}
#topg{position:absolute;left:0;right:0;top:0;height:1920px;z-index:3;opacity:0;overflow:hidden}#topg .im{position:absolute;inset:-40px;background:repeating-radial-gradient(circle at 30% 35%,rgba(233,185,73,.07) 0 2px,transparent 2px 46px),repeating-radial-gradient(circle at 75% 70%,rgba(255,255,255,.05) 0 2px,transparent 2px 60px),radial-gradient(ellipse at 50% 30%,#2a2416,#0b0a08 70%)}#topg:after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,rgba(0,0,0,0) 30%,rgba(0,0,0,.6) 100%)}
#hook{position:absolute;left:60px;right:60px;top:110px;z-index:20;opacity:0}#hook b{display:block;font:400 84px/1.02 Anton;color:#fff;transform:skewX(-6deg);text-shadow:0 6px 30px rgba(0,0,0,.7)}
#hook .l2{display:inline-block;margin-top:6px;padding:4px 20px;background:#E31E24;font-size:112px}#hook .l3{margin-top:8px;font-size:64px;text-align:right;font-weight:400;color:#fff;opacity:.95}
#cheat{position:absolute;right:80px;top:700px;z-index:21;opacity:0;padding:12px 26px;border:6px solid #E31E24;color:#E31E24;font:400 72px Anton;background:rgba(0,0,0,.6);border-radius:10px}
#lst{position:absolute;left:90px;right:90px;top:170px;z-index:20;opacity:0}#lst b{display:block;text-align:center;font:400 96px Anton;color:#fff;transform:skewX(-6deg);margin-bottom:16px}
#lst .li{font:900 40px/1.5 Mont;color:#fff;border-bottom:2px dashed rgba(255,255,255,.35);font-style:italic}#lst .li i{display:inline-block;width:70px;color:#E9B949;font-style:normal}
#prog{position:absolute;left:60px;right:60px;top:150px;z-index:22;opacity:0;display:flex;gap:8px}#prog i{flex:1;height:8px;border-radius:4px;background:rgba(255,255,255,.25)}
.pt{position:absolute;inset:0;z-index:15;transform-origin:50% 0}#topg .sw{position:absolute;top:-20%;bottom:-20%;left:-500px;width:320px;z-index:2;background:linear-gradient(90deg,transparent,rgba(233,185,73,.13),transparent);transform:skewX(-20deg)}.hd{position:absolute;left:0;right:0;top:100px;z-index:21;text-align:center;opacity:0}
.hd .num{font:400 220px/0.9 Anton;color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.55);transform:skewX(-6deg)}
.hd .bar{display:inline-block;margin-top:-90px;position:relative;padding:8px 34px 12px;border-radius:12px;background:#0b0b0b;border:3px solid #fff;box-shadow:0 10px 40px rgba(0,0,0,.6)}.hd .bar b{font:400 92px/1 Anton;color:#fff;transform:skewX(-6deg);display:inline-block}
.hd span{display:block;margin-top:12px;font:900 34px Mont;color:#E9B949}
.card{position:absolute;left:150px;right:150px;z-index:15;opacity:0;border-radius:16px;overflow:hidden;border:5px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.6)}.card .im{position:absolute;inset:0;background-size:cover;background-position:center}.card em{position:absolute;left:16px;bottom:16px;padding:6px 18px;border-radius:8px;background:#E31E24;color:#fff;font:400 48px Anton;font-style:normal}
.gfx{position:absolute;left:50px;right:50px;top:420px;z-index:16;opacity:0}.ill{display:block;margin-top:10px;text-align:right;font:700 18px Mont;color:rgba(255,255,255,.5)}
.chn{display:flex;align-items:center;justify-content:center;gap:8px}.chn .nd{opacity:0;width:178px;padding:14px 6px;border-radius:14px;background:#fff;text-align:center}.chn .nd b{display:block;font:400 46px Anton;color:#111}.chn .nd span{font:900 22px Mont;color:#475569}.chn .nd:last-child{background:#E9B949}.chn i{opacity:0;font-style:normal;font-size:44px;color:#E9B949}
.slr{position:relative;opacity:0;display:flex;align-items:center;gap:22px;margin:0 30px 34px;padding:22px 26px;border-radius:20px;background:#fff;border-left:14px solid #E9B949;box-shadow:0 16px 40px rgba(0,0,0,.55)}.slr .av{flex:none;width:150px;height:150px;border-radius:16px;background:#e2e8f0}.slr .av *{fill:#64748b}.slr h6{margin:0;font:400 34px/1 Anton;color:#111;letter-spacing:1px}.slr p{margin:6px 0 10px;font:800 26px Mont;color:#334155}.slr p small{font-size:18px;color:#94a3b8}.slr .sck{display:flex;flex-direction:column;gap:6px}.slr .sck i{opacity:0;font:900 24px Mont;font-style:normal;color:#15803d}.slr .stp{position:absolute;right:18px;top:16px;opacity:0;padding:8px 14px;border:5px solid #16a34a;border-radius:10px;font:400 34px Anton;color:#16a34a;background:rgba(255,255,255,.85)}
.idc{opacity:0;margin-top:26px;text-align:center;padding:14px;border-radius:12px;background:rgba(0,0,0,.7);border:2px solid #E9B949;color:#fff;font:900 30px Mont}
#brd{position:absolute;left:56px;right:56px;top:1262px;z-index:25;opacity:0;padding:10px;border-radius:18px;background:rgba(0,0,0,.55);box-shadow:0 20px 60px rgba(0,0,0,.5)}
#brd .bh{margin-bottom:8px;padding:10px 0 12px;border-radius:12px;background:#F5CE3E;text-align:center;font:400 40px/1 Anton;color:#111;border:3px solid #111}
#brd .row{opacity:0;display:flex;gap:6px;height:52px;margin-top:5px;transform-origin:50% 50%}
#brd .no{width:74px;display:flex;align-items:center;justify-content:center;border-radius:10px;background:#111;border:2px solid #fff;font:400 32px Anton;color:#fff}
#brd .ti{width:360px;display:flex;align-items:center;justify-content:center;border-radius:10px;background:#F5CE3E;font:400 30px/1 Anton;color:#111;text-align:center}
#brd .me{flex:1;display:flex;align-items:center;justify-content:center;padding:0 10px;border-radius:10px;background:#F5CE3E;font:900 22px/1.1 Mont;color:#111;text-align:center}#brd .me span{opacity:0}

.doc{margin:0 60px;padding:30px;border-radius:12px;background:#f7f3e8;box-shadow:0 30px 60px rgba(0,0,0,.6)}.doc h4{font:400 70px Anton;color:#111;text-align:center;border-bottom:3px double #111;padding-bottom:8px}.doc p{margin:14px 0 20px;text-align:center;font:800 26px Mont;color:#555}
.doc .rw{opacity:0;display:flex;justify-content:space-between;align-items:center;padding:16px 10px;border-top:1px dashed #999}.doc .rw span{font:900 34px Mont;color:#333}.doc .rw b{padding:6px 16px;border-radius:8px;background:#16a34a;color:#fff;font:900 30px Mont}
.tree .top{width:360px;margin:0 auto;padding:16px;border-radius:14px;background:#E9B949;text-align:center;font:400 60px Anton;color:#111}.tree svg{display:block;width:100%;height:120px}.tree svg path{fill:none;stroke:#fff;stroke-width:5}
.kids{display:flex;justify-content:space-between}.kd{opacity:0;width:290px;padding:16px;border-radius:14px;background:#fff;text-align:center}.kd b{display:block;font:400 48px Anton;color:#111}.kd i{display:inline-block;margin-top:8px;padding:4px 14px;border-radius:8px;font:900 26px Mont;font-style:normal;color:#fff}.kd i.ok{background:#16a34a}.kd i.no{background:#E31E24}
.warn{opacity:0;margin-top:26px;text-align:center;font:400 64px Anton;color:#E9B949}
.tags{position:absolute;left:60px;right:60px;top:850px;z-index:17;opacity:0;display:flex;flex-wrap:wrap;gap:14px;justify-content:center}.tags b{opacity:0;padding:12px 22px;border-radius:12px;background:#fff;color:#111;font:900 34px Mont;border-left:10px solid #E31E24}
.cv{display:flex;align-items:center;gap:14px}.cv .pc{opacity:0;flex:1;height:420px;border-radius:14px;border:4px solid #fff;background-size:cover;background-position:center;position:relative}.cv .pc b{position:absolute;left:10px;bottom:10px;padding:4px 12px;border-radius:6px;background:#111;color:#fff;font:400 40px Anton}.cv i{opacity:0;font-style:normal;font-size:60px;color:#E9B949}
.stamp,.stamp2{opacity:0;margin:28px auto 0;width:max-content;padding:10px 28px;border:7px solid #E31E24;border-radius:10px;color:#fff;background:rgba(227,30,36,.85);font:400 76px Anton}
.stamp2{position:absolute;left:0;right:0;top:840px;z-index:18}
.lay{display:block;width:100%}.lay .bgp{fill:#f1ede2}.lay .rd{fill:#9ca3af}.lay .rt{font:400 34px Anton;fill:#fff}.lay rect:not(.bgp):not(.rd){fill:#fff;stroke:#555;stroke-width:3}.lay rect.me{fill:#E9B949!important;stroke:#111!important;stroke-width:5!important}
.cks{display:flex;gap:12px;justify-content:center;margin-top:20px}.ck{opacity:0;padding:12px 18px;border-radius:12px;background:#fff;font:900 28px Mont;color:#111}.ck i{color:#16a34a;font-style:normal;margin-right:6px}
.site{position:relative;height:560px;border-radius:16px;border:5px solid #fff;background-size:cover;background-position:center;overflow:hidden}.site svg{position:absolute;inset:0;width:100%;height:100%}.site polygon{fill:rgba(233,185,73,.18);stroke:#E9B949;stroke-width:8;stroke-dasharray:1}.site circle{fill:#E31E24;stroke:#fff;stroke-width:4}
.site b{opacity:0;position:absolute;padding:8px 20px;border-radius:10px;font:400 54px Anton}.site .m1{left:30px;top:24px;background:#16a34a;color:#fff}.site .m2{right:30px;bottom:24px;background:#E31E24;color:#fff}
.grid4{display:grid;grid-template-columns:1fr 1fr;gap:16px}.grid4 .tl{opacity:0;height:270px;border-radius:14px;border:4px solid #fff;background-size:cover;background-position:center;position:relative}.grid4 .tl b{position:absolute;left:10px;bottom:10px;padding:4px 14px;border-radius:8px;background:#E31E24;color:#fff;font:400 44px Anton}
.stack{margin:-20px 80px 0}.sr{opacity:0;display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;padding:8px 24px;border-radius:12px;background:#fff}.sr span{font:900 34px Mont;color:#111}.sr b{font:900 40px Mont;color:#E31E24}
.tot{opacity:0;padding:16px;border-radius:12px;background:#E9B949;text-align:center;font:400 64px Anton;color:#111}.lik{opacity:0;margin:22px auto 0;width:max-content;padding:12px 24px;border-radius:12px;background:#111;border:3px solid #E9B949;color:#fff;font:900 32px Mont}
#cta{position:absolute;left:0;right:0;top:120px;z-index:20;opacity:0;text-align:center}#cta .cm{display:inline-block;padding:16px 40px;background:#0b0b0b;border-top:3px solid #fff;border-bottom:3px solid #fff;font:400 104px Anton;color:#fff;transform:skewX(-6deg)}#cta .cm b{display:inline-block;color:#E9B949;font-weight:400}
#cta span{display:block;margin-top:14px;font:900 40px Mont;color:#fff;font-style:italic;text-shadow:0 4px 20px #000}#cta .sh{display:inline-block;margin-top:24px;padding:14px 34px;border-radius:40px;background:#E9B949;color:#111;font:900 36px Mont}
#bug{position:absolute;right:40px;top:60px;z-index:30;font:900 22px Mont;letter-spacing:.1em;color:rgba(255,255,255,.75);text-shadow:0 2px 8px #000}
#case{position:absolute;left:40px;right:40px;top:44px;z-index:40;opacity:0;font:800 19px Mont;color:rgba(255,255,255,.8);white-space:nowrap}#case b{padding:2px 8px;border-radius:4px;background:#E9B949;color:#111}#case i{font-family:Deva,Mont;font-style:italic}#case em{float:right;font-style:normal;letter-spacing:.08em}
#cta .bk{display:block;margin:50px auto 0;width:230px;height:230px;opacity:0}#cta .bk path{fill:#F5CE3E;stroke:#111;stroke-width:.6}
.pl{position:absolute;left:0;top:0;z-index:60;opacity:0}.pc{width:250px;padding:26px 0 20px;border-radius:30px;background:#fff;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.6);border:5px solid #E9B949}.pc svg{width:120px;height:120px;fill:none;stroke:url(#igg);stroke-width:2.2;stroke-linejoin:round;stroke-linecap:round}.pc svg path{stroke:#d6249f}.pc b{display:block;font:400 54px/1 Anton;color:#111;margin-top:6px}.pc span{font:900 24px Mont;color:#475569}
.pun{position:absolute;left:30px;right:30px;top:1065px;z-index:24;text-align:center}.pun b{opacity:0;display:block;font:900 64px/1.12 Mont;color:#fff;text-shadow:0 4px 0 #000,0 0 30px rgba(0,0,0,.9),0 0 8px #000}.pun r{color:#FF3B3F}.pun y{color:#F5CE3E}
.doc{position:relative;overflow:hidden}.doc h5{text-align:center;font:700 26px Deva;color:#7a5c1e}.doc p{font-family:Deva,Mont!important}.wm{position:absolute;left:-40px;right:-40px;top:46%;text-align:center;transform:rotate(-18deg);font:700 70px Deva,Mont;color:rgba(200,40,40,.13);pointer-events:none}
.seal{position:absolute;right:40px;top:24px;width:110px;height:110px;border-radius:50%;border:4px double rgba(40,60,160,.6);display:flex;align-items:center;justify-content:center;font:700 20px Deva;color:rgba(40,60,160,.7);transform:rotate(-14deg)}
.chn .nd u{display:block;text-decoration:none;font:700 16px Deva;color:#7a5c1e;border-bottom:1px solid #ccc;margin-bottom:4px}
#cta .ok{display:inline-block;margin-bottom:22px;padding:10px 30px;border-radius:40px;background:#16a34a;color:#fff;font:900 38px Mont}
.cp{position:absolute;left:40px;right:40px;top:1060px;text-align:center;opacity:0;z-index:35}.cp div{display:inline-block;padding:4px 20px 8px;border-radius:10px;background:#fff;font:900 56px/1.12 Mont;color:#111;box-shadow:0 8px 24px rgba(0,0,0,.45)}.y{color:#111;background:#E9B949;border-radius:6px;padding:0 6px}
.dz{display:block;width:90%;margin:0 auto;height:auto;overflow:visible}.dz text{font-family:Anton}.dz .lb{font:400 40px Anton;fill:#fff;letter-spacing:2px}.dz .lb2{font:400 36px Anton;fill:#E9B949;letter-spacing:2px}
.dz .tw path{fill:none;stroke:#cbd5e1;stroke-width:7;stroke-linejoin:round}.dz .wr{fill:none;stroke:#E9B949;stroke-width:5;stroke-dasharray:1}.dz .zap{fill:none;stroke:#fde047;stroke-width:8;opacity:0;filter:drop-shadow(0 0 10px #fde047)}
.dz .cor{fill:rgba(227,30,36,.16);stroke:#E31E24;stroke-width:4;stroke-dasharray:18 12;opacity:0}#g0 #lb0{fill:#FF6B6E;opacity:0}
.dz .hs path{fill:#f8fafc;stroke:#111;stroke-width:5}.dz .hs .dr{fill:#92400e}.dz .hs .wn{fill:#7dd3fc}
.dz .xm circle{fill:rgba(227,30,36,.9);stroke:#fff;stroke-width:6}.dz .xm path{stroke:#fff;stroke-width:14;stroke-linecap:round}
.dz .st rect{fill:#E31E24;stroke:#fff;stroke-width:5}.dz .st text{font:400 54px Anton;fill:#fff}
.dz .gr{fill:#6b4f2a}.dz .wa{fill:#38bdf8;opacity:.85}.dz .fld{fill:rgba(56,189,248,.55)}
.dz .gr2{fill:#5b4426}.dz .sf{stroke:#a3e635;stroke-width:8}.dz .rou{fill:rgba(227,30,36,.14);stroke:#E31E24;stroke-width:4;stroke-dasharray:18 12;opacity:0}#lr2{font:400 34px Anton;fill:#FF6B6E;opacity:0}
.dz .pipe{fill:#facc15;stroke:#111;stroke-width:5}.dz .pfl{stroke:#111;stroke-width:6;stroke-dasharray:40 40;opacity:.5}.dz .pt2{font:400 44px Anton;fill:#111}
.dz .mk rect{fill:#facc15;stroke:#111;stroke-width:3}.dz .mk text{font:900 20px Mont;fill:#111}
.dz .chh path{fill:none;stroke:#e5e7eb;stroke-width:8;stroke-linejoin:round}.dz .chh .fm{fill:#fb923c;stroke:#fde047;stroke-width:3}
.dz .chart rect{fill:#fff}.dz .ct{font:900 30px Mont;fill:#111}.dz .dn{fill:none;stroke:#E31E24;stroke-width:12;stroke-linecap:round;stroke-dasharray:1}
.dz .bd text{font:900 36px Mont;fill:#fff}.dz .ok rect{fill:#16a34a}.dz .no rect{fill:#E31E24}
.dz .slp{fill:#78350f}.dz .rl{stroke:#cbd5e1;stroke-width:9}.dz .trn rect{fill:#1d4ed8;stroke:#fff;stroke-width:4}.dz .trn .tw2{fill:#bfdbfe}.dz .bl{stroke:#E31E24;stroke-width:5;stroke-dasharray:16 10}
.dz .ms path{fill:none;stroke:#fff;stroke-width:6}.dz .ms text{font:400 46px Anton;fill:#fff}#ms4,#z4{opacity:0}
.dz .ring{fill:rgba(22,163,74,.12);stroke:#22c55e;stroke-width:6;stroke-dasharray:24 16}.dz .snc{fill:#14532d}.dz .tr{fill:#22c55e}
.dz .road{fill:#374151}.dz .lane{stroke:#fff;stroke-width:8;stroke-dasharray:50 50}.dz .bln{stroke:#E31E24;stroke-width:5;stroke-dasharray:16 10}.dz .car rect{fill:#E9B949}.dz .cut{fill:rgba(227,30,36,.65);opacity:0}
.dz .c3{fill:rgba(233,185,73,.18);stroke:#E9B949;stroke-width:5}.dz .c1{fill:rgba(227,30,36,.35);stroke:#E31E24;stroke-width:6}.dz .mon path{fill:#e7d3a8;stroke:#111;stroke-width:4}.dz .mon rect{fill:#a8865a}
#g7 .lb{font-size:44px}
.ph{position:absolute;left:60px;right:60px;top:430px;height:560px;z-index:17;opacity:0;border-radius:28px;overflow:hidden;border:6px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.6)}
.ph .im{position:absolute;inset:0;background-size:cover;background-position:center}.ph .vg{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),transparent 30%,transparent 65%,rgba(0,0,0,.55))}
.ph .sw2{position:absolute;top:-20%;bottom:-20%;width:35%;z-index:2;background:linear-gradient(100deg,transparent,rgba(255,255,255,.35),transparent);transform:skewX(-15deg)}
.ph .hot{position:absolute;z-index:3;border:7px solid #E31E24;border-radius:50%;box-shadow:0 0 30px #E31E24,inset 0 0 30px rgba(227,30,36,.5)}.ph .hot i{position:absolute;inset:-7px;border:5px solid #FF6B6E;border-radius:50%}
.ph .tag{position:absolute;left:22px;top:22px;z-index:4;padding:8px 20px;border-radius:10px;background:#F5CE3E;color:#111;font:400 40px Anton;letter-spacing:1px}
.ph .kh{position:absolute;right:26px;bottom:30px;z-index:4;padding:6px 22px;border:6px solid #fff;border-radius:10px;background:#E31E24;color:#fff;font:400 62px Anton}
.ph .ri{position:absolute;left:22px;bottom:16px;z-index:4;font:700 18px Mont;color:rgba(255,255,255,.75)}
#bon{position:absolute;left:60px;right:60px;top:330px;z-index:22;opacity:0;text-align:center}#bon b{display:inline-block;padding:6px 26px;border-radius:10px;background:#E9B949;color:#111;font:400 60px Anton}
#bon span{display:block;margin-top:24px;font:400 92px/1.05 Anton;color:#fff}#bon y{color:#F5CE3E}#bon em{display:inline-block;margin-top:28px;padding:10px 30px;border:7px solid #E31E24;border-radius:12px;background:rgba(227,30,36,.85);color:#fff;font:400 80px Anton;font-style:normal;transform:rotate(-4deg)}"""

audio = (f'<audio id="voice" class="clip" src="assets/voice.mp3" data-start="0" data-duration="{END}" data-track-index="1" data-volume="1"></audio><audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.1" data-fade-out="1.5"></audio>' if VOICE
         else f'<audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.5" data-fade-out="1.5"></audio>')
open(f"{P}/index.html", "w").write(f"""<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-fps="30">
{"".join(H)}
{audio}
{"".join(SFX)}
</div><script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script></body></html>""")
print("END", END, [p["s"] for p in PH])
