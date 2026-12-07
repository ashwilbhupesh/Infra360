"""Anuda Construction x Ashwillpower: 'Ghar banane ka asli kharcha' reel. 3D CSS house + cost cards."""
import json, os
P = "proj"
LINES = [
    "Ghar banana aaj bahut jhanjhat ka khel ho gaya hai.",
    "Contractor bada advance le ke gayab, beech mein rate badh jaata hai, ghatiya material lagta hai, aur kaam mahino ruk jaata hai.",
    "Toh pehle samjho, asli kharcha kitna hai.",
    "Jaipur ke normal area mein zameen kam se kam 50 hazaar rupaye gaj, toh 100 gaj ka plot 50 lakh.",
    "100 gaj yaani 900 square feet. Uspe ground plus ek floor, toh lagbhag 1,600 square feet ka ghar.",
    "Labour only 400 rupaye square feet, yaani 6.4 lakh. Material ke saath structure 1,250, yaani 20 lakh. Aur turnkey, chaabi tak, 2,000, yaani 32 lakh.",
    "Matlab zameen aur ghar milake 70 se 82 lakh, aur 6 se 8 mahine.",
    "Aur jhanjhat se bachna hai toh Jaipur ki Anuda Construction: fixed rate, brand-wise material list, kaam ke hisaab se payment, delay pe penalty, sab likh ke, aur structure pe 10 saal ki warranty.",
    "Ghar banane ka soch rahe ho toh Anuda Construction se baat karo, number caption mein hai. Aur apne plot ka size comment karo.",
]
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
END = round(E(8) + 3.2, 2)
H, J, SFX = [], [], []
def sfx(n, t, v=.3): SFX.append(f'<audio id="sx{len(SFX)}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.2f}" data-duration="2" data-track-index="{20 + len(SFX)}" data-volume="{v}"></audio>')
def show(sel, t, until=None, f="{opacity:0, y:30}", to='opacity:1, y:0, duration:.35, ease:"power3.out"'):
    if until is not None and until < t + .55: until = t + .55
    J.append(f'tl.fromTo("{sel}", {f}, {{{to}, immediateRender:false}}, {t:.2f});')
    if until is not None: J.append(f'tl.to("{sel}", {{opacity:0, duration:.3}}, {until - .3:.2f});')
def count(i, a, b, t, d=.8, pre="", suf=""):
    J.append(f'(function(){{ const e=document.getElementById("{i}"), o={{v:{a}}}; tl.fromTo(o, {{v:{a}}}, {{v:{b}, duration:{d}, ease:"power2.out", immediateRender:false, onUpdate:()=>{{ e.textContent = "{pre}" + Math.round(o.v).toLocaleString("en-IN") + "{suf}"; }}}}, {t:.2f}); }})();')
FD = float(open("rec/face_dur.txt").read()) if os.path.exists("rec/face_dur.txt") else 0
T0 = FD

# ---------- 3D BOX ----------
BX = [0]
def box(x, y, z, w, d, h, col, cls="", top=None, win=False):
    i = f"bx{BX[0]}"; BX[0] += 1
    tc = top or col
    wn = '<i class="win"></i><i class="win w2"></i>' if win else ''
    faces = (f'<s class="f top" style="width:{w}px;height:{d}px;transform:translateZ({h}px);background:{tc}"></s>'
             f'<s class="f fr" style="width:{w}px;height:{h}px;transform:translateY({d}px) rotateX(90deg);background:{col};filter:brightness(.82)">{wn}</s>'
             f'<s class="f bk" style="width:{w}px;height:{h}px;transform:rotateX(90deg);background:{col};filter:brightness(.7)"></s>'
             f'<s class="f lf" style="width:{d}px;height:{h}px;transform:rotateZ(90deg) rotateX(90deg);background:{col};filter:brightness(.6)">{wn}</s>'
             f'<s class="f rt" style="width:{d}px;height:{h}px;transform:translateX({w}px) rotateZ(90deg) rotateX(90deg);background:{col};filter:brightness(.95)">{wn}</s>')
    H.append(f'<b class="box {cls}" id="{i}" style="transform:translate3d({x}px,{y}px,{z}px)">{faces}</b>')
    return i

H.append('<div id="stage"><div id="world">')
H.append('<div id="plot"><i class="grid"></i><span class="pl">100 GAJ</span></div>')
FL = []
FL.append(box(40, 40, 0, 220, 300, 14, "#B9B2A6", top="#D8D2C6"))                       # plinth
FL.append(box(50, 50, 14, 200, 280, 95, "#F1E7D6", win=True))                          # ground floor
FL.append(box(44, 44, 109, 212, 292, 10, "#9E9A93", top="#BDB8AF"))                    # slab
FL.append(box(50, 50, 119, 200, 280, 95, "#EADBC2", win=True))                         # first floor
FL.append(box(44, 44, 214, 212, 292, 10, "#9E9A93", top="#C9C3B8"))                    # roof slab
FL.append(box(44, 44, 224, 212, 6, 22, "#E31E24"))                               # parapet front
FL.append(box(44, 330, 224, 212, 6, 22, "#E31E24"))
H.append('</div></div>')

# ---------- brand logo (rebuilt crisp: AN + emblem + DA) ----------
def LOGO(cls=""): return f'<div class="alogo {cls}"><div class="wm">AN<img src="assets/img/anuda_u.png"/>DA</div><div class="sub">CONSTRUCTION</div></div>'
RED = "#E31E24"

# ---------- 0 PAIN HOOK ----------
H.append('<div id="title"><b>GHAR BANANA</b><b class="yl">JHANJHAT KA</b><b>KHEL</b></div>')
show("#title", T0 + .05, S(1) - .1, "{opacity:0, scale:1.4}", 'opacity:1, scale:1, duration:.35, ease:"back.out(2)"'); sfx("impact-bass-1", T0 + .05, .45)
J.append(f'tl.to("#title", {{x:6, duration:.05, yoyo:true, repeat:7}}, {T0 + .5:.2f});')
J.append(f'tl.fromTo("#stage", {{opacity:0}}, {{opacity:1, duration:.5, immediateRender:false}}, {T0 + .2:.2f});')
J.append(f'tl.fromTo("#world", {{rotationZ:-60, rotationX:62, scale:.75}}, {{rotationZ:-30, rotationX:58, scale:1, duration:{S(5) - T0:.2f}, ease:"sine.inOut", immediateRender:false}}, {T0 + .2:.2f});')
J.append(f'tl.fromTo("#plot", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.5, ease:"back.out(1.6)", immediateRender:false}}, {T0 + .3:.2f});')
for b in FL: J.append(f'tl.set("#{b}", {{opacity:0}}, 0);')
# half-built broken house during pain
for n, b in enumerate(FL[:3]):
    J.append(f'tl.fromTo("#{b}", {{opacity:0}}, {{opacity:1, duration:.3, immediateRender:false}}, {T0 + .5 + n * .15:.2f});')
J.append(f'tl.to("#world .box .f", {{filter:"sepia(1) saturate(4) hue-rotate(-40deg) brightness(.7)", duration:.4}}, {S(1):.2f}); tl.to("#world .box .f", {{filter:"none", duration:.4}}, {S(2) + .2:.2f});')

# ---------- 1 PROBLEMS ----------
PR = [("&#127939;", "ADVANCE LE KE GAYAB", "advance"), ("&#128200;", "BEECH MEIN RATE BADHA", "rate"), ("&#129521;", "GHATIYA MATERIAL", "ghatiya"), ("&#9940;", "MAHINO KAAM RUKA", "ruk")]
H.append('<div id="probs">' + "".join(f'<div class="pb" id="p{n}"><i>{ic}</i><b>{tx}</b></div>' for n, (ic, tx, _) in enumerate(PR)) + '</div>')
show("#probs", S(1) - .05, S(2) - .1, "{opacity:0}", "opacity:1, duration:.2")
for n, (_, _, w) in enumerate(PR):
    tp = wt(1, w) - .15
    J.append(f'tl.fromTo("#p{n}", {{opacity:0, y:-80, rotation:-10}}, {{opacity:1, y:0, rotation:0, duration:.4, ease:"bounce.out", immediateRender:false}}, {tp:.2f}); tl.to("#p{n}", {{x:8, duration:.05, yoyo:true, repeat:5}}, {tp + .4:.2f});')
    sfx("pop", tp + .2, .25)
J.append(f'tl.to("#world", {{x:7, duration:.06, yoyo:true, repeat:9}}, {wt(1, "ruk"):.2f});')

# ---------- 2 TRANSITION ----------
H.append('<div class="mp" id="tr2">PEHLE SAMJHO: ASLI KHARCHA</div>')
show("#tr2", S(2), S(3) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("whoosh", S(2), .3)
J.append(f'tl.to("#world .box", {{opacity:0, duration:.3}}, {S(2) + .1:.2f});')

# ---------- 3 LAND (multiply) ----------
H.append(f'<div class="card" id="c1"><small>ZAMEEN &middot; JAIPUR NORMAL AREA</small><div class="row"><b>100 GAJ</b><i>&times;</i><b>&#8377;50,000</b></div><div class="big">= &#8377;<em id="c1n">0</em> LAKH</div></div>')
show("#c1", S(3) + .1, S(4) - .1); count("c1n", 0, 50, S(3) + .6, 1.4); sfx("ping", wt(3, "50 lakh"), .3)
J.append(f'tl.fromTo("#plot", {{boxShadow:"0 0 0 rgba(227,30,36,0)"}}, {{boxShadow:"0 0 60px rgba(227,30,36,.9)", duration:.5, yoyo:true, repeat:3, immediateRender:false}}, {S(3) + .3:.2f});')

# ---------- 4 AREA ----------
H.append('<div class="card" id="c2"><small>KITNA BADA GHAR?</small><div class="row"><b>100 GAJ</b><i>=</i><b>900 SQ FT</b></div><div class="row r2"><span>GROUND + 1 FLOOR</span><i>&rarr;</i><b class="rd">~1,600 SQ FT</b></div></div>')
show("#c2", S(4) + .05, S(5) - .1)
J.append(f'tl.fromTo("#c2 .r2", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3, immediateRender:false}}, {wt(4, "ground") - .1:.2f});')
for n, b in enumerate(FL):
    tb = wt(4, "ground") + n * .28
    J.append(f'tl.fromTo("#{b}", {{opacity:0, z:"+=260"}}, {{opacity:1, z:"-=260", duration:.45, ease:"bounce.out", immediateRender:false}}, {tb:.2f});')
    sfx("pop" if n % 2 else "click-soft", tb + .35, .2)

# ---------- 5 COST MULTIPLICATION ----------
J.append(f'tl.to("#stage", {{y:360, scale:.58, duration:.6, ease:"power2.inOut"}}, {S(5) - .2:.2f});')
TI = [("LABOUR ONLY", "400", "6.4", "Labour", "#94a3b8"),
      ("STRUCTURE + MATERIAL", "1,250", "20", "structure", "#FFFFFF"),
      ("TURNKEY &middot; CHAABI TAK", "2,000", "32", "turnkey", RED)]
H.append('<div id="tiers">' + "".join(f'<div class="tier" id="t{n}" style="border-color:{c}"><small style="color:{c}">{a}</small><div class="mul"><span>1,600</span><i>&times;</i><span>&#8377;{r}</span><i>=</i><b>&#8377;{tot} LAKH</b></div></div>' for n, (a, r, tot, w, c) in enumerate(TI)) + '</div>')
for n, (a, r, tot, w, c) in enumerate(TI):
    tt = wt(5, w) - .2
    J.append(f'tl.fromTo("#t{n}", {{opacity:0, rotationY:-90, transformPerspective:900}}, {{opacity:1, rotationY:0, duration:.55, ease:"back.out(1.4)", immediateRender:false}}, {tt:.2f}); tl.fromTo("#t{n} b", {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)", immediateRender:false}}, {tt + .9:.2f});')
    sfx("whoosh-short", tt, .25); sfx("ping", tt + .9, .2)
J.append(f'tl.to("#tiers", {{opacity:0, duration:.3}}, {S(6) - .3:.2f});')

# ---------- 6 TOTAL + TIME ----------
H.append('<div class="card tot" id="c4"><small>ZAMEEN + GHAR</small><div class="eq"><b>&#8377;50L</b><i>+</i><b>&#8377;20&ndash;32L</b></div><div class="big">&#8776; &#8377;70&ndash;82 LAKH</div><div class="tm">&#9201; 6&ndash;8 MAHINE</div></div>')
show("#c4", S(6) + .05, S(7) - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.4, ease:"back.out(2)"'); sfx("impact-bass-1", wt(6, "70"), .35)
J.append(f'tl.fromTo("#c4 .tm", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3, immediateRender:false}}, {wt(6, "mahine") - .4:.2f});')

# ---------- 7 ANUDA ----------
J.append(f'tl.to("#stage", {{opacity:0, duration:.4}}, {S(7) - .2:.2f});')
J.append(f'tl.fromTo("#redwipe", {{scaleY:0}}, {{scaleY:1, duration:.45, ease:"power3.inOut", immediateRender:false}}, {S(7) - .25:.2f});')
H.append('<div id="redwipe"></div>')
CK = [("FIXED RATE", "fixed"), ("BRAND-WISE MATERIAL LIST", "brand"), ("KAAM KE HISAAB SE PAYMENT", "payment"), ("DELAY PE PENALTY", "penalty")]
H.append(f'<div id="brand">{LOGO()}<div class="tagl">GHAR BANAO, BINA JHANJHAT</div><div class="cks">' + "".join(f'<div class="ck" id="k{n}"><i>&#10003;</i><b>{tx}</b></div>' for n, (tx, _) in enumerate(CK)) + '</div><div class="ws" id="ws"><b>10 SAAL</b><span>STRUCTURE<br>WARRANTY</span></div><div class="lk">&#9997; SAB LIKH KE</div></div>')
J.append(f'tl.fromTo("#brand", {{opacity:0, rotationX:70, transformPerspective:1000, y:40}}, {{opacity:1, rotationX:0, y:0, duration:.6, ease:"back.out(1.4)", immediateRender:false}}, {wt(7, "Anuda") - .25:.2f}); tl.to("#brand", {{opacity:0, duration:.3}}, {S(8) + .1:.2f});')
J.append(f'tl.fromTo("#brand .alogo img", {{rotation:-360, scale:0}}, {{rotation:0, scale:1, duration:.7, ease:"back.out(1.6)", immediateRender:false}}, {wt(7, "Anuda") - .1:.2f});')
sfx("sparkle", wt(7, "Anuda"), .35)
for n, (_, w) in enumerate(CK):
    tk = wt(7, w) - .1
    J.append(f'tl.fromTo("#k{n}", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.3, ease:"power3.out", immediateRender:false}}, {tk:.2f}); tl.fromTo("#k{n} i", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(3)", immediateRender:false}}, {tk + .15:.2f});')
    sfx("click-soft", tk, .25)
J.append(f'tl.fromTo("#ws", {{opacity:0, scale:0}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2.5)", immediateRender:false}}, {wt(7, "10 saal") - .1:.2f}); tl.fromTo("#brand .lk", {{opacity:0}}, {{opacity:1, duration:.3, immediateRender:false}}, {wt(7, "likh") - .1:.2f});')
sfx("impact-bass-1", wt(7, "10 saal"), .3)
PHOTOS = [f for f in ("h1.jpg", "h2.jpg", "h3.jpg") if os.path.exists(f"{P}/assets/img/{f}")]
if PHOTOS:
    H.append('<div id="gal">' + "".join(f'<div class="gp" id="g{n}" style="background-image:url(assets/img/{f})"></div>' for n, f in enumerate(PHOTOS)) + '<span>ANUDA KE BANAYE GHAR</span></div>')
    show("#gal", wt(7, "fixed") - .1, S(8) + .1)

# ---------- 8 CTA ----------
H.append(f'<div id="cta">{LOGO("sm")}<b>APNA PLOT SIZE COMMENT KARO</b><span class="c">&#128172; COMMENT</span><span class="s">&#128222; NUMBER CAPTION MEIN</span></div>')
show("#cta", S(8) + .2, None, "{opacity:0, y:40}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.to("#cta .c", {{scale:1.08, duration:.3, yoyo:true, repeat:3}}, {wt(8, "comment"):.2f});'); sfx("sparkle", wt(8, "comment"), .3)
J.append(f'tl.to("#redwipe", {{opacity:.0, duration:.4}}, {S(8) + .1:.2f});')
J.append(f'tl.to("#stage", {{opacity:1, y:330, scale:.75, duration:.5}}, {S(8) + .1:.2f}); tl.to("#world", {{rotationZ:-120, rotationX:58, duration:{END - S(8):.2f}, ease:"none"}}, {S(8) + .1:.2f});')

H.append('<div id="spon"><div class="l"><small>SPONSORED BY</small><div class="nm"><img src="assets/img/anuda_u.png"/><b>ANUDA<span>CONSTRUCTION</span></b></div></div><div class="r"><i>&#128222;</i><b>+91 74471 58001</b><span>JAIPUR &middot; GHAR BANAO, BINA JHANJHAT</span></div></div>')
show("#spon", T0 + .3, None, "{opacity:0, x:-30}", 'opacity:1, x:0, duration:.4, ease:"power3.out"')
H.append('<div id="note">Rates indicative &middot; Jaipur 2026 &middot; area, design aur material ke hisaab se badal sakte hain</div>')
show("#note", S(3) + .1, S(7) - .2, "{opacity:0}", "opacity:1, duration:.3")

# ---------- captions ----------
HI = ["jhanjhat", "advance", "gayab", "rate badh", "ghatiya material", "ruk", "asli kharcha", "50 hazaar", "50 lakh", "900 square feet", "1,600 square feet", "400", "6.4 lakh", "1,250", "20 lakh", "turnkey", "32 lakh", "70 se 82 lakh", "6 se 8 mahine", "Anuda Construction", "fixed rate", "brand-wise", "payment", "penalty", "likh ke", "10 saal", "warranty", "comment"]
def hl(t):
    for h in sorted(HI, key=len, reverse=True):
        i = t.lower().find(h.lower())
        if i >= 0 and "<span" not in t[max(0, i - 25):i]: t = t[:i] + '<span class="y">' + t[i:i + len(h)] + '</span>' + t[i + len(h):]
    return t
ci = 0
for n, ph in enumerate(PH):
    words = ph["t"].split(); chunks = []; cur = ""
    for w_ in words:
        if cur and len(cur) + 1 + len(w_) > 22: chunks.append(cur); cur = w_
        else: cur = (cur + " " + w_).strip()
    chunks.append(cur)
    nx = PH[n + 1]["s"] if n + 1 < len(PH) else END; pos = 0
    for j, c in enumerate(chunks):
        a_, b_ = tchar(n, pos), tchar(n, pos + len(c)); pos += len(c) + 1
        b_ = min(b_ + .2, nx - .05) if j == len(chunks) - 1 else b_
        H.append(f'<div class="cp" id="cp{ci}"><div>{hl(c)}</div></div>')
        J.append(f'tl.fromTo("#cp{ci}", {{opacity:0, scale:.88}}, {{opacity:1, scale:1, duration:.1, immediateRender:false}}, {max(.02, a_ - .04):.2f}); tl.to("#cp{ci}", {{opacity:0, duration:.04}}, {max(a_ + .1, b_ - .04):.2f});')
        ci += 1
if os.path.exists(f"{P}/assets/face.mp4"):
    H.append(f'<video id="face" class="clip" src="assets/face.mp4" data-start="0" data-duration="{FD + .3}" data-track-index="2" muted playsinline></video>')
    J.append(f'tl.set("#face", {{opacity:1}}, 0); tl.to("#face", {{opacity:0, scale:1.06, duration:.2}}, {FD:.2f});')

CSS = """@font-face{font-family:Anton;src:url(assets/fonts/anton.woff2)}@font-face{font-family:Mont;font-weight:700;src:url(assets/fonts/mont700.woff2)}@font-face{font-family:Mont;font-weight:800;src:url(assets/fonts/mont800.woff2)}@font-face{font-family:Mont;font-weight:900;src:url(assets/fonts/mont900.woff2)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#0b0f17}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif;background:radial-gradient(ellipse at 50% 45%,#1d2a3f 0%,#0b0f17 70%)}
#root:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(63,224,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(63,224,255,.06) 1px,transparent 1px);background-size:60px 60px}
#face{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:50}
#stage{position:absolute;left:0;top:620px;width:1080px;height:800px;perspective:2200px;opacity:0;z-index:5}
#world{position:absolute;left:390px;top:200px;width:300px;height:380px;transform-style:preserve-3d;transform:rotateX(58deg) rotateZ(-30deg)}
#plot{position:absolute;left:0;top:0;width:300px;height:380px;background:#6B8E3A;border:4px solid #FFC42E;border-radius:6px;opacity:0;transform-style:preserve-3d}
#plot .grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.18) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.18) 1px,transparent 1px);background-size:30px 30px}
#plot .pl{position:absolute;left:8px;bottom:6px;font:400 34px Anton;color:#FFC42E;text-shadow:0 2px 6px #000}
.box{position:absolute;left:0;top:0;transform-style:preserve-3d}.box .f{position:absolute;left:0;top:0;transform-origin:0 0;text-decoration:none;display:block;border:1px solid rgba(0,0,0,.18)}
.win{position:absolute;top:28%;left:18%;width:22%;height:40%;background:#7EC8F2;border:3px solid #fff;box-shadow:inset 0 0 12px rgba(0,0,0,.3)}.win.w2{left:60%}
#title{position:absolute;left:0;right:0;top:290px;text-align:center;z-index:30;opacity:0}#title small{display:inline-block;padding:6px 18px;border-radius:30px;background:#FF3246;color:#fff;font:900 26px Mont;letter-spacing:.2em}
#title b{display:block;font:400 120px/1 Anton;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.7)}#title b.yl{color:#FFC42E}
.card{position:absolute;left:60px;right:60px;top:300px;opacity:0;z-index:20;text-align:center;padding:22px 24px;border-radius:16px;background:rgba(10,14,24,.94);border:3px solid #FFC42E;box-shadow:0 20px 50px rgba(0,0,0,.6)}
.card small{display:block;font:900 26px Mont;letter-spacing:.16em;color:#3FE0FF}.card .row{display:flex;justify-content:center;align-items:baseline;gap:12px;margin-top:10px}.card .row b{font:400 76px/1 Anton;color:#fff}.card .row span{font:900 28px Mont;color:#ccc}.card .row i{font:900 50px Mont;color:#FFC42E;font-style:normal}
.card .big{margin-top:10px;font:400 110px/1 Anton;color:#FFC42E}.card .big em{font-style:normal}
.card.tot .eq{display:flex;justify-content:center;align-items:baseline;gap:16px;margin-top:8px}.card.tot .eq b{font:400 80px/1 Anton;color:#fff}.card.tot .eq i{font:900 60px Mont;color:#3CE65A;font-style:normal}.card.tot .big{color:#3CE65A}
#c4b{top:300px;border-color:#3FE0FF}.bar{height:22px;margin-top:16px;border-radius:11px;background:rgba(255,255,255,.12);overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,#3FE0FF,#3CE65A);transform-origin:0 50%}
.tag3{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:330px;opacity:0;z-index:20;text-align:center;padding:16px 40px;border-radius:14px;background:#FFC42E;box-shadow:0 0 40px rgba(255,196,46,.6)}.tag3 b{display:block;font:400 100px/1 Anton;color:#111}.tag3 span{display:block;font:900 34px Mont;color:#111}
#tiers{position:absolute;left:40px;right:40px;top:290px;z-index:20;display:flex;flex-direction:column;gap:18px}
.tier{position:relative;opacity:0;display:grid;grid-template-columns:70px 1fr auto;grid-template-rows:auto auto;align-items:center;column-gap:18px;padding:16px 22px;border-radius:14px;background:rgba(10,14,24,.95);border:3px solid}
.tier u{grid-row:1/3;display:flex;align-items:center;justify-content:center;width:64px;height:64px;border-radius:50%;color:#111;font:400 42px Anton;text-decoration:none}
.tier small{font:900 24px Mont;letter-spacing:.08em;color:#fff}.tier b{font:400 62px/1 Anton;color:#fff}.tier b span{font:900 22px Mont;color:#aaa;margin-left:8px}.tier em{grid-row:1/3;grid-column:3;font:400 56px/1 Anton;font-style:normal}
#probs{position:absolute;left:50px;right:50px;top:290px;opacity:0;z-index:20;display:grid;grid-template-columns:1fr 1fr;gap:18px}#probs small{grid-column:1/3;text-align:center;font:400 70px/1 Anton;color:#FF3246;text-shadow:0 0 24px rgba(255,50,70,.6)}
.pb{opacity:0;padding:20px 14px;border-radius:14px;background:rgba(60,10,16,.92);border:3px solid #FF3246;text-align:center}.pb i{display:block;font-size:70px;font-style:normal}.pb b{display:block;margin-top:6px;font:900 30px Mont;color:#fff}
#check{position:absolute;left:50px;right:50px;top:290px;opacity:0;z-index:20;padding:24px;border-radius:16px;background:rgba(8,24,14,.95);border:3px solid #3CE65A}#check small{display:block;text-align:center;font:400 52px/1.1 Anton;color:#3CE65A;margin-bottom:12px}
.ck{opacity:0;display:flex;align-items:center;gap:18px;padding:12px 6px;border-bottom:1px solid rgba(255,255,255,.12)}.ck i{display:inline-flex;align-items:center;justify-content:center;flex:0 0 56px;height:56px;border-radius:50%;background:#3CE65A;color:#06101c;font:900 34px Mont;font-style:normal}.ck b{font:900 36px Mont;color:#fff}
#brand{position:absolute;left:50px;right:50px;top:300px;opacity:0;z-index:22;text-align:center;padding:30px 24px;border-radius:20px;background:linear-gradient(135deg,#1a1408,#2c2210);border:3px solid #C9A24A;box-shadow:0 0 60px rgba(201,162,74,.35)}
#brand small{display:block;font:900 26px Mont;letter-spacing:.3em;color:#F3E6C8}#brand img{max-width:80%;max-height:200px;margin:14px auto;display:block}
#brand .lt{margin:10px 0;font:400 120px/1 Anton;background:linear-gradient(180deg,#F7E3A8,#C9A24A);-webkit-background-clip:text;color:transparent}#brand .lt span{font-size:56px;letter-spacing:.2em}
#brand .ws{display:inline-flex;align-items:center;gap:14px;margin-top:10px;padding:12px 28px;border-radius:14px;background:#3CE65A;color:#06101c}#brand .ws i{font-size:56px;font-style:normal}#brand .ws b{font:400 64px/1 Anton}#brand .ws span{font:900 24px Mont;text-align:left}
#brand .ok{margin-top:18px;font:900 22px Mont;color:#F3E6C8;letter-spacing:.04em}
#gal{position:absolute;left:40px;right:40px;top:1010px;opacity:0;z-index:21;display:flex;gap:14px;flex-wrap:wrap;justify-content:center}#gal .gp{flex:1;height:260px;border-radius:12px;background-size:cover;background-position:center;border:3px solid #fff;opacity:0}#gal span{flex-basis:100%;text-align:center;font:900 24px Mont;color:#F3E6C8;letter-spacing:.14em}
#cta{position:absolute;left:60px;right:60px;top:300px;opacity:0;text-align:center;z-index:24}#cta b{display:block;padding:24px;border-radius:12px;background:rgba(10,14,24,.95);border:3px solid #FFC42E;font:400 76px/1.05 Anton;color:#fff}
#cta span{display:inline-block;margin:18px 8px 0;padding:14px 28px;border-radius:8px;font:900 32px Mont;letter-spacing:.1em}#cta .c{background:#FFC42E;color:#111}#cta .s{background:#3FE0FF;color:#06101c}
#pp{position:absolute;left:40px;top:230px;opacity:0;z-index:40;padding:6px 14px;border-radius:6px;background:rgba(0,0,0,.65);font:700 22px Mont;color:#fff}
#note{position:absolute;left:40px;right:40px;top:1430px;opacity:0;z-index:30;text-align:center;font:700 18px Mont;color:rgba(255,255,255,.6)}

#root{background:radial-gradient(ellipse at 50% 45%,#2a3346 0%,#1a1f2c 70%)!important}#root:before{background-image:linear-gradient(rgba(227,30,36,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(227,30,36,.07) 1px,transparent 1px)!important}
#plot{border-color:#E31E24!important}#plot .pl{color:#fff!important}
#title{top:300px}#title b{font:400 150px/.95 Anton!important;color:#fff}#title b.yl{color:#fff;background:#E31E24;display:inline-block;padding:0 24px;border-radius:10px;transform:rotate(-2deg)}
.card{border-color:#E31E24!important;background:rgba(26,31,44,.96)!important}.card small{color:#E31E24!important}.card .big{color:#fff!important}.card .row i{color:#E31E24!important}.card .row.r2{margin-top:14px}.card .row b.rd{color:#E31E24}
.card.tot .big{color:#E31E24!important}.card .tm{margin-top:12px;font:400 60px/1 Anton;color:#fff}
.mp{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:330px;opacity:0;z-index:25;padding:16px 34px;border-radius:10px;background:#E31E24;color:#fff;font:400 64px/1 Anton;box-shadow:0 0 40px rgba(227,30,36,.5)}
#probs{grid-template-columns:1fr 1fr;top:300px!important}.pb{background:rgba(26,31,44,.95)!important;border-color:#E31E24!important}
#tiers{top:300px!important}.tier{display:block!important;padding:18px 22px!important;background:rgba(26,31,44,.96)!important}.tier small{display:block;font:900 26px Mont;letter-spacing:.1em}
.tier .mul{display:flex;align-items:baseline;gap:12px;margin-top:8px}.tier .mul span{font:400 52px/1 Anton;color:#cbd5e1}.tier .mul i{font:900 40px Mont;color:#E31E24;font-style:normal}.tier .mul b{margin-left:auto;font:400 66px/1 Anton;color:#fff}
#redwipe{position:absolute;inset:0;z-index:3;background:linear-gradient(180deg,#E31E24,#9b1015);transform-origin:50% 100%;transform:scaleY(0)}
#brand{background:#fff!important;border:none!important;box-shadow:0 30px 80px rgba(0,0,0,.5)!important;top:280px!important;padding:30px 30px 26px!important}
.alogo{text-align:center}.alogo .wm{display:flex;align-items:center;justify-content:center;font:900 150px/1 Mont;color:#111;letter-spacing:-.02em}.alogo .wm img{display:inline-block!important;width:150px;height:150px;max-width:none!important;max-height:none!important;margin:0 4px!important}.alogo .sub{font:900 48px Mont;color:#111;letter-spacing:.12em;margin-top:2px}
.alogo.sm .wm{font-size:90px}.alogo.sm .wm img{width:92px!important;height:92px!important}.alogo.sm .sub{font-size:30px}
#brand .tagl{margin-top:12px;font:400 44px Anton;color:#E31E24;letter-spacing:.03em}
#brand .cks{margin-top:10px;text-align:left}#brand .ck{opacity:0;display:flex;align-items:center;gap:16px;padding:9px 4px;border-bottom:1px solid #e2e8f0}#brand .ck i{display:inline-flex;align-items:center;justify-content:center;flex:0 0 48px;height:48px;border-radius:50%;background:#E31E24;color:#fff;font:900 28px Mont;font-style:normal}#brand .ck b{font:900 32px Mont;color:#1a1f2c}
#brand .ws{display:inline-flex;align-items:center;gap:16px;margin-top:16px;padding:12px 26px;border-radius:12px;background:#1a1f2c;color:#fff;opacity:0}#brand .ws b{font:400 70px/1 Anton;color:#fff}#brand .ws span{font:900 24px Mont;text-align:left;color:#fff}
#brand .lk{display:inline-block;margin:14px 0 0 14px;font:900 28px Mont;color:#E31E24;opacity:0}
#cta{top:300px!important}#cta .alogo{background:#fff;border-radius:16px;padding:18px;margin-bottom:16px}#cta b{border-color:#E31E24!important;background:rgba(26,31,44,.96)!important}#cta .c{background:#E31E24!important;color:#fff!important}#cta .s{background:#fff!important;color:#1a1f2c!important}
.y{color:#fff!important;background:#E31E24!important}
#gal{top:1160px!important}
#spon{position:absolute;left:30px;right:30px;top:1585px;z-index:45;opacity:0;display:flex;align-items:center;gap:14px;padding:10px 12px;border-radius:16px;background:#fff;box-shadow:0 10px 30px rgba(0,0,0,.5);border:3px solid #E31E24}#spon .l{flex:0 0 auto;padding-right:14px;border-right:2px solid #e2e8f0}#spon small{display:block;font:900 14px Mont;letter-spacing:.14em;color:#64748b}#spon .nm{display:flex;align-items:center;gap:8px;margin-top:4px}#spon img{width:58px;height:58px}#spon .nm b{font:900 34px/1 Mont;color:#1a1f2c}#spon .nm b span{display:block;font:900 13px Mont;letter-spacing:.18em;color:#E31E24}#spon .r{flex:1;display:grid;grid-template-columns:auto 1fr;align-items:center;column-gap:10px;padding:8px 14px;border-radius:12px;background:#E31E24}#spon .r i{grid-row:1/3;font-size:44px;font-style:normal}#spon .r b{font:400 50px/1 Anton;color:#fff;letter-spacing:.02em}#spon .r span{font:900 14px Mont;color:#fff;letter-spacing:.06em}
.cp{position:absolute;left:40px;right:40px;top:1470px;text-align:center;opacity:0;z-index:35}.cp div{display:inline-block;padding:4px 20px 8px;border-radius:10px;background:#fff;font:900 60px/1.12 Mont;color:#111;box-shadow:0 8px 24px rgba(0,0,0,.45)}.y{color:#111;background:#FFC42E;border-radius:6px;padding:0 6px}"""
audio = (f'<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{END}" data-track-index="1" data-volume="1"></audio><audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.12" data-fade-out="1.5"></audio>' if VOICE
         else f'<audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.55" data-fade-out="1.5"></audio>')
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
