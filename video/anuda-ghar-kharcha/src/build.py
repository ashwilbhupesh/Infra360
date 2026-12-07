"""Anuda Construction x Ashwillpower: 'Ghar banane ka asli kharcha' reel. 3D CSS house + cost cards."""
import json, os
P = "proj"
LINES = [
    "Aaiye dekhte hain, Jaipur mein ghar banane mein asli kitna kharcha aata hai.",
    "Jaipur ke normal area mein bhi zameen kam se kam 50 hazaar rupaye gaj hai, yaani 100 gaj ka plot 50 lakh ka.",
    "Uspe ground plus ek floor, yaani lagbhag 1,600 square feet ka ghar banega.",
    "Sirf labour ka contract lagbhag 400 rupaye square feet, yaani 6 se 7 lakh. Material ke saath structure 1,200 se 1,300, yaani lagbhag 20 lakh. Aur poora turnkey, chaabi tak, 2,000 se upar, yaani 30 se 35 lakh.",
    "Matlab zameen aur ghar milake 70 se 85 lakh. Aur banne mein 6 se 8 mahine lagte hain.",
    "Lekin sabse badi dikkat? Beech mein rate badh jaana, ghatiya material, kaam ruk jaana, aur advance le ke contractor ka gayab ho jaana.",
    "Isliye contractor se ye 4 cheezein likhwa ke lo: fixed rate, brand-wise material list, kaam ke hisaab se payment, aur delay pe penalty.",
    "Jaise Jaipur ki Anuda Construction ye sab likh ke deti hai, aur structure pe 10 saal ki warranty bhi.",
    "Ghar banane ka soch rahe ho toh Anuda Construction se baat kar lo, number caption mein hai. Aur apne plot ka size comment karo.",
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
FL.append(box(44, 44, 224, 212, 6, 22, "#FF8A1E") + "")                               # parapet front
FL.append(box(44, 330, 224, 212, 6, 22, "#FF8A1E"))
H.append('</div></div>')

# ---------- 0 HOOK ----------
H.append('<div id="title"><small>JAIPUR 2026</small><b>GHAR BANANE KA</b><b class="yl">ASLI KHARCHA</b></div>')
show("#title", T0 + .05, S(1) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.4, ease:"back.out(2)"'); sfx("impact-bass-1", T0 + .05, .45)
J.append(f'tl.fromTo("#stage", {{opacity:0}}, {{opacity:1, duration:.5, immediateRender:false}}, {T0 + .2:.2f});')
J.append(f'tl.fromTo("#world", {{rotationZ:-60, rotationX:62, scale:.7}}, {{rotationZ:-30, rotationX:58, scale:1, duration:{S(3) - T0:.2f}, ease:"sine.inOut", immediateRender:false}}, {T0 + .2:.2f});')
J.append(f'tl.fromTo("#plot", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.5, ease:"back.out(1.6)", immediateRender:false}}, {T0 + .4:.2f});')
for b in FL: J.append(f'tl.set("#{b}", {{opacity:0}}, 0);')

# ---------- 1 LAND ----------
H.append('<div class="card" id="c1"><small>ZAMEEN &middot; JAIPUR NORMAL AREA</small><div class="row"><b>&#8377;50,000</b><span>/ GAJ</span><i>&times;</i><b>100</b><span>GAJ</span></div><div class="big">= &#8377;<em id="c1n">0</em> LAKH</div></div>')
show("#c1", S(1) + .1, S(2) - .1); count("c1n", 0, 50, S(1) + .5, 1.2); sfx("ping", wt(1, "50 lakh"), .3)
J.append(f'tl.fromTo("#plot", {{boxShadow:"0 0 0 rgba(255,196,46,0)"}}, {{boxShadow:"0 0 60px rgba(255,196,46,.9)", duration:.5, yoyo:true, repeat:3, immediateRender:false}}, {S(1) + .3:.2f});')

# ---------- 2 BUILD THE HOUSE ----------
for n, b in enumerate(FL):
    tb = S(2) + .1 + n * .32
    J.append(f'tl.fromTo("#{b}", {{opacity:0, z:"+=260"}}, {{opacity:1, z:"-=260", duration:.45, ease:"bounce.out", immediateRender:false}}, {tb:.2f});')
    sfx("pop" if n % 2 else "click-soft", tb + .35, .22)
H.append('<div class="tag3" id="c2"><b>G + 1</b><span>~1,600 SQ FT</span></div>')
show("#c2", wt(2, "1,600") - .2, S(3) - .1, "{opacity:0, scale:1.4}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')

# ---------- 3 THREE COST TIERS (3D flip) ----------
J.append(f'tl.to("#stage", {{y:330, scale:.6, duration:.6, ease:"power2.inOut"}}, {S(3) - .2:.2f});')
TI = [("1", "LABOUR ONLY", "&#8377;400", "/SQ FT", "6&ndash;7 LAKH", "labour", "#3FE0FF"),
      ("2", "STRUCTURE + MATERIAL", "&#8377;1,200&ndash;1,300", "/SQ FT", "~20 LAKH", "Material", "#FFC42E"),
      ("3", "TURNKEY &middot; CHAABI TAK", "&#8377;2,000+", "/SQ FT", "30&ndash;35 LAKH", "turnkey", "#3CE65A")]
H.append('<div id="tiers">' + "".join(f'<div class="tier" id="t{n}" style="border-color:{c}"><u style="background:{c}">{k}</u><small>{a}</small><b>{r}<span>{u}</span></b><em style="color:{c}">{tot}</em></div>' for n, (k, a, r, u, tot, w, c) in enumerate(TI)) + '</div>')
for n, (k, a, r, u, tot, w, c) in enumerate(TI):
    tt = wt(3, w) - .2
    J.append(f'tl.fromTo("#t{n}", {{opacity:0, rotationY:-90, transformPerspective:900}}, {{opacity:1, rotationY:0, duration:.55, ease:"back.out(1.4)", immediateRender:false}}, {tt:.2f});')
    sfx("whoosh-short", tt, .25)
J.append(f'tl.to("#tiers", {{opacity:0, duration:.3}}, {S(4) - .3:.2f});')

# ---------- 4 TOTAL + TIME ----------
H.append('<div class="card tot" id="c4"><small>ZAMEEN + GHAR</small><div class="eq"><b>&#8377;50L</b><i>+</i><b>&#8377;20&ndash;35L</b></div><div class="big">= &#8377;70&ndash;85 LAKH</div></div>')
show("#c4", S(4) + .05, wt(4, "banne") - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.4, ease:"back.out(2)"'); sfx("impact-bass-1", wt(4, "70"), .35)
H.append('<div class="card" id="c4b"><small>KITNA TIME?</small><div class="big">6&ndash;8 MAHINE</div><div class="bar"><i id="pbar"></i></div></div>')
show("#c4b", wt(4, "banne") - .1, S(5) - .1)
J.append(f'tl.fromTo("#pbar", {{scaleX:0}}, {{scaleX:1, duration:{max(1, S(5) - wt(4, "banne") - .5):.2f}, ease:"power1.inOut", immediateRender:false}}, {wt(4, "banne"):.2f});')

# ---------- 5 PROBLEMS ----------
PR = [("&#128200;", "RATE BADH GAYA", "rate"), ("&#129521;", "GHATIYA MATERIAL", "ghatiya"), ("&#9940;", "KAAM RUK GAYA", "ruk"), ("&#127939;", "ADVANCE LE KE GAYAB", "gayab")]
H.append('<div id="probs"><small>SABSE BADI DIKKAT</small>' + "".join(f'<div class="pb" id="p{n}"><i>{ic}</i><b>{tx}</b></div>' for n, (ic, tx, _) in enumerate(PR)) + '</div>')
show("#probs", S(5) + .05, S(6) - .1, "{opacity:0}", "opacity:1, duration:.25")
for n, (_, _, w) in enumerate(PR):
    tp = wt(5, w) - .15
    J.append(f'tl.fromTo("#p{n}", {{opacity:0, y:-60, rotation:-8}}, {{opacity:1, y:0, rotation:0, duration:.4, ease:"bounce.out", immediateRender:false}}, {tp:.2f}); tl.to("#p{n}", {{x:8, duration:.05, yoyo:true, repeat:5}}, {tp + .4:.2f});')
    sfx("pop", tp + .2, .22)
J.append(f'tl.to("#world .box .f", {{filter:"sepia(1) saturate(4) hue-rotate(-40deg) brightness(.75)", duration:.4}}, {S(5) + .3:.2f}); tl.to("#world .box .f", {{filter:"none", duration:.4}}, {S(6):.2f});')
J.append(f'tl.to("#world", {{x:6, duration:.06, yoyo:true, repeat:9}}, {wt(5, "gayab"):.2f});')

# ---------- 6 CHECKLIST ----------
CK = [("FIXED RATE", "fixed"), ("BRAND-WISE MATERIAL LIST (BOQ)", "brand"), ("KAAM KE HISAAB SE PAYMENT", "payment"), ("DELAY PE PENALTY", "penalty")]
H.append('<div id="check"><small>&#9997; YE 4 CHEEZEIN LIKHWA KE LO</small>' + "".join(f'<div class="ck" id="k{n}"><i>&#10003;</i><b>{tx}</b></div>' for n, (tx, _) in enumerate(CK)) + '</div>')
show("#check", S(6) + .05, S(7) - .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35')
for n, (_, w) in enumerate(CK):
    tk = wt(6, w) - .1
    J.append(f'tl.fromTo("#k{n}", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.3, ease:"power3.out", immediateRender:false}}, {tk:.2f}); tl.fromTo("#k{n} i", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(3)", immediateRender:false}}, {tk + .15:.2f});')
    sfx("click-soft", tk, .25)

# ---------- 7 BRAND ----------
LOGO = os.path.exists(f"{P}/assets/img/logo.png")
lg = '<img src="assets/img/logo.png"/>' if LOGO else '<div class="lt">ANUDA<br><span>CONSTRUCTION</span></div>'
PHOTOS = [f for f in ("h1.jpg", "h2.jpg", "h3.jpg") if os.path.exists(f"{P}/assets/img/{f}")]
H.append(f'<div id="brand"><small>JAIPUR</small>{lg}<div class="ws"><i>&#128737;</i><b>10 SAAL</b><span>STRUCTURE WARRANTY</span></div><div class="ok">&#10003; FIXED RATE &nbsp; &#10003; BOQ &nbsp; &#10003; MILESTONE PAYMENT &nbsp; &#10003; DELAY PENALTY</div></div>')
J.append(f'tl.fromTo("#brand", {{opacity:0, rotationX:70, transformPerspective:1000, y:40}}, {{opacity:1, rotationX:0, y:0, duration:.6, ease:"back.out(1.4)", immediateRender:false}}, {wt(7, "Anuda") - .2:.2f}); tl.to("#brand", {{opacity:0, duration:.3}}, {S(8) + .2:.2f});')
J.append(f'tl.fromTo("#brand .ws", {{scale:0}}, {{scale:1, duration:.4, ease:"back.out(2.5)", immediateRender:false}}, {wt(7, "10 saal") - .1:.2f});')
sfx("sparkle", wt(7, "Anuda"), .35); sfx("impact-bass-1", wt(7, "10 saal"), .3)
if PHOTOS:
    H.append('<div id="gal">' + "".join(f'<div class="gp" id="g{n}" style="background-image:url(assets/img/{f})"></div>' for n, f in enumerate(PHOTOS)) + '<span>ANUDA KE BANAYE GHAR</span></div>')
    show("#gal", wt(7, "likh") - .1, S(8) + .2)
    for n in range(len(PHOTOS)): J.append(f'tl.fromTo("#g{n}", {{opacity:0, rotationY:60, transformPerspective:800}}, {{opacity:1, rotationY:0, duration:.45, ease:"power3.out", immediateRender:false}}, {wt(7, "likh") + n * .25:.2f});')
J.append(f'tl.to("#stage", {{opacity:0, duration:.4}}, {S(7) - .2:.2f});')

# ---------- 8 CTA ----------
H.append('<div id="cta"><b>APNA PLOT SIZE COMMENT KARO</b><span class="c">&#128172; COMMENT</span><span class="s">&#128222; NUMBER CAPTION MEIN</span></div>')
show("#cta", S(8) + .3, None, "{opacity:0, y:40}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.to("#cta .c", {{scale:1.08, duration:.3, yoyo:true, repeat:3}}, {wt(8, "comment"):.2f});'); sfx("sparkle", wt(8, "comment"), .3)
J.append(f'tl.to("#stage", {{opacity:1, y:0, scale:.8, duration:.5}}, {S(8) + .2:.2f}); tl.to("#world", {{rotationZ:-120, rotationX:58, duration:{END - S(8):.2f}, ease:"none"}}, {S(8) + .2:.2f});')

H.append('<div id="pp">Paid partnership &middot; Anuda Construction</div>')
show("#pp", S(7) - .2, None, "{opacity:0}", "opacity:1, duration:.3")
H.append('<div id="note">Rates indicative &middot; Jaipur 2026 &middot; area, design aur material ke hisaab se badal sakte hain</div>')
show("#note", S(1) + .1, None, "{opacity:0}", "opacity:1, duration:.3")

# ---------- captions ----------
HI = ["asli kitna kharcha", "50 hazaar", "50 lakh", "1,600", "400", "6 se 7 lakh", "1,200 se 1,300", "20 lakh", "turnkey", "30 se 35 lakh", "70 se 85 lakh", "6 se 8 mahine", "sabse badi dikkat", "rate badh", "ghatiya material", "ruk", "gayab", "4 cheezein", "fixed rate", "brand-wise", "payment", "penalty", "Anuda Construction", "10 saal", "warranty", "comment"]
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
