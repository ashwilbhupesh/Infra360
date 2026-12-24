"""Rajasthan mein zameen mat lena jab tak... 10 checks. Talking-head format with #N title overlays."""
import json, os
P = "proj"
LINES = [
    "Zameen lene se pehle ye 10 cheezein check karo, warna cheating pakki.",
    "Ek-ek karke batata hoon, video save kar lo.",
    "Pehla: asli maalik. Bechne wale ki pehchaan aur purane maalikon ki poori chain dekho. Ek kadi gayab, toh chain kachchi.",
    "Doosra: jamabandi. Usme bechne wale ka naam hai, aur namantaran hua hai? Registry se maalik bante ho, namantaran se record mein.",
    "Teesra: hissedaar. Zameen mein waaris ya partner hain, toh sabke sign chahiye. Ek bhi sign missing, toh case pakka.",
    "Chautha: loan ya case. Koi bank loan, court case, stay ya purana agreement toh nahi? Girvi zameen li, toh paisa phasa.",
    "Paanchva: conversion. Kheti ki zameen pe ghar ya godaam banana hai, toh conversion zaroori. Warna seal ka khatra.",
    "Chhatha: patta aur layout. Plot hai toh patta, approved layout aur JDA se verify. Patta nahi, toh plot aapka nahi.",
    "Saatva: naap aur kabza. Mauke pe naap karwao, kabza kiska hai dekho. Kaagaz pe 200 gaj, zameen pe 170 bhi nikalta hai.",
    "Aathva: raasta. Jo raasta dikh raha hai, wo kaagzon mein darj hai? Darj nahi, toh kal band bhi ho sakta hai.",
    "Nauva: khatre. Adhigrahan, van bhoomi, naala ya high-tension line toh nahi? Ek bhi hai, toh door raho.",
    "Dasva: poora kharcha. Stamp duty, registry, brokerage, bakaya, sab jodo. Aur refund aur kabze ki shartein likhit mein lo.",
    "Poori checklist chahiye? Comment karo ZAMEEN, main DM kar dunga. Aur jo dost zameen dekh raha hai, use ye video bhejo.",
]
PUNCH = [("Ek kadi", 'EK KADI GAYAB =', '<r>CHAIN KACHCHI</r>'), ("Registry se", 'REGISTRY = <y>MAALIK</y>', 'NAMANTARAN = <y>RECORD</y>'),
         ("Ek bhi sign", 'EK SIGN MISSING =', '<r>CASE HO SAKTA HAI</r>'), ("Girvi", 'GIRVI ZAMEEN =', '<r>PAISA PHASA</r>'),
         ("Warna", 'BINA CONVERSION =', '<r>SEAL KA KHATRA</r>'), ("Patta nahi", 'PATTA NAHI =', '<r>PLOT AAPKA NAHI</r>'),
         ("Kaagaz mein", 'KAAGAZ MEIN <y>200 GAJ</y>', 'ZAMEEN PE <r>170?</r>'), ("Darj nahi", 'DARJ NAHI =', '<r>KAL RAASTA BAND</r>'),
         ("Ek bhi hai", 'EK BHI KHATRA =', '<r>DOOR RAHO</r>'), ("Aur refund", 'REFUND + KABZA =', '<y>LIKHIT MEIN</y>')]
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
END = round(E(12) + .25, 2) if VOICE else round(E(12) + 2.5, 2)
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
    H.append('<div id="talk" class="ph"><div class="img" style="background-image:url(assets/img/hawa.jpg)"></div><div class="you"><i>&#127909;</i><b>AAPKA VIDEO</b><span>talking head yahan aayega</span></div></div>')
H.append('<div class="pl" id="pl1"><div class="pc"><svg viewBox="0 0 24 24"><path d="M22 3 9.2 10.1M22 3l-7 18-3.8-7.9L3 10.2z"/></svg><b>SHARE</b><span>doston ko</span></div></div><div class="pl" id="pl2"><div class="pc"><svg viewBox="0 0 24 24"><path d="M22 3 9.2 10.1M22 3l-7 18-3.8-7.9L3 10.2z"/></svg><b>SHARE</b><span>doston ko</span></div></div>')
H.append('<div id="topg"><div class="im"></div><div class="sw"></div></div>')
J.append(f'tl.set("#topg", {{opacity:0}}, 0); tl.to("#topg", {{opacity:1, duration:.35}}, {S(2) - .35:.2f}); tl.fromTo("#topg .sw", {{x:0}}, {{x:2000, duration:3.5, repeat:{int(END / 3.5) + 1}, ease:"none", immediateRender:false}}, 0); tl.fromTo("#topg .im", {{scale:1}}, {{scale:1.25, duration:{END:.2f}, ease:"none", immediateRender:false}}, 0);')
H.append('<div id="case"><b>CASE 01</b> | ASHWILLPOWER FILES | <i>&#2344;&#2350;&#2370;&#2344;&#2366; documents &middot; naam/number kalpanik</i><em>@ASHWILLPOWER</em></div>')
show("#case", S(0), None, "{opacity:0}", "opacity:1, duration:.3")

# ---------- 0 HOOK ----------
H.append('<div id="hook"><b class="l1">ZAMEEN KHARIDNE SE PEHLE</b><b class="l2">YE 10 BAATEIN</b><b class="l3">achhe se jaan lo&hellip;</b></div>')
show("#hook", S(0) + .05, S(2) - .1, "{opacity:0}", "opacity:1, duration:.1")
J.append(f'tl.fromTo("#hook .l1", {{opacity:0, x:-80}}, {{opacity:1, x:0, duration:.3, ease:"expo.out", immediateRender:false}}, {S(0) + .05:.2f});')
J.append(f'tl.fromTo("#hook .l2", {{opacity:0, scaleX:0, transformOrigin:"0% 50%"}}, {{opacity:1, scaleX:1, duration:.35, ease:"expo.out", immediateRender:false}}, {wt(0, "das baatein") - .1:.2f});')
J.append(f'tl.fromTo("#hook .l3", {{opacity:0, x:60}}, {{opacity:1, x:0, duration:.3, immediateRender:false}}, {wt(0, "achhe") - .1:.2f});')
sfx("impact-bass-1", S(0) + .05, .4); sfx("impact-bass-1", wt(0, "das baatein"), .4)

# ---------- 1 LIST ----------
TT = [("ASLI MAALIK", "Pehchaan + maalikon ki chain"), ("JAMABANDI", "Naam + namantaran ki entry"), ("HISSEDAAR", "Waaris / partner, sabke sign"),
      ("LOAN YA CASE", "Bank &middot; court &middot; stay &middot; agreement"), ("CONVERSION", "Kheti se ghar / godaam"), ("PATTA + LAYOUT", "Approved layout &middot; JDA verify"),
      ("NAAP + KABZA", "Mauke pe naap, kabza kiska"), ("RAASTA", "Kaagzon mein darj hai?"), ("KHATRE", "Adhigrahan &middot; van &middot; naala &middot; HT line"),
      ("POORA KHARCHA", "Sab jodo, shartein likhit mein")]
MEAN = ["Pehchaan + maalikon ki chain", "Naam + namantaran ki entry", "Sab waaris / partner ke sign", "Bank loan, court case, stay nahi", "Kheti &#10142; ghar / godaam", "Approved layout, JDA verify",
        "Mauke pe naap, kabza kiska", "Kaagzon mein darj", "Adhigrahan, van, naala, HT line", "Sab jodo, shartein likhit mein"]
H.append('<div id="brd"><div class="bh">ZAMEEN LENE SE PEHLE: 10 CHECKS</div>' + "".join(f'<div class="row" id="rw{n}"><div class="no">{n + 1:02d}</div><div class="ti">{a}</div><div class="me"><span>{MEAN[n]}</span></div></div>' for n, (a, _) in enumerate(TT)) + '</div>')
J.append(f'tl.fromTo("#brd", {{opacity:0, y:80}}, {{opacity:1, y:0, duration:.4, ease:"expo.out", immediateRender:false}}, {S(1) - .1:.2f});')
J.append(f'tl.fromTo("#brd .row", {{opacity:0, x:-60}}, {{opacity:.5, x:0, duration:.25, stagger:{min(.25, (E(1) - S(1) - .6) / 10):.2f}, ease:"power3.out", immediateRender:false}}, {S(1) + .2:.2f});')
sfx("whoosh", S(1) - .1, .3)

# ---------- 2..11 POINTS ----------
ORD = ["Pehla", "Doosra", "Teesra", "Chautha", "Paanchva", "Chhatha", "Saatva", "Aathva", "Nauva", "Dasva"]
def head(n):
    k = n + 2; t = S(k); u = S(k + 1) - .05
    P = wt(k, PUNCH[n][0]); w = round(P - .1, 2)
    J.append(f'tl.fromTo("#pu{n} b", {{opacity:0, y:40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.3, stagger:.25, ease:"back.out(2)", immediateRender:false}}, {P - .05:.2f}); tl.to("#pu{n}", {{opacity:0, duration:.2}}, {u - .2:.2f}); tl.set("#pu{n}", {{opacity:1}}, 0);')
    sfx("impact-bass-1", P, .35)
    a, sub = TT[n]
    if n: H.append('</div>')
    H.append(f'<div class="pun" id="pu{n}"><b>{PUNCH[n][1]}</b><b>{PUNCH[n][2]}</b></div>')
    H.append(f'<div class="pt" id="pt{n}">')
    J.append(f'tl.set("#pt{n}", {{opacity:0}}, 0); tl.set("#pt{n}", {{opacity:1}}, {t - .1:.2f}); tl.to("#pt{n}", {{opacity:.55, duration:.3}}, {P - .15:.2f}); tl.to("#pt{n}", {{opacity:0, duration:.25}}, {u - .25:.2f});')
    J.append(f'tl.fromTo("#pt{n}", {{scale:1, y:0}}, {{scale:1.05, y:-14, duration:{u - t:.2f}, ease:"none", immediateRender:false}}, {t:.2f});')
    # board row states
    J.append(f'tl.to("#rw{n}", {{opacity:1, scale:1.04, duration:.3, ease:"back.out(2)"}}, {t - .05:.2f}); tl.to("#rw{n} .ti, #rw{n} .me", {{backgroundColor:"#ffffff", boxShadow:"0 0 0 4px #E31E24", duration:.2}}, {t - .05:.2f}); tl.to("#rw{n} .no", {{backgroundColor:"#E31E24", duration:.2}}, {t - .05:.2f});')
    J.append(f'tl.fromTo("#rw{n} .me span", {{opacity:0, x:30}}, {{opacity:1, x:0, duration:.3, immediateRender:false}}, {t + .35:.2f});')
    J.append(f'tl.to("#rw{n}", {{scale:1, duration:.2}}, {u:.2f}); tl.to("#rw{n} .ti, #rw{n} .me", {{backgroundColor:"#F5CE3E", boxShadow:"0 0 0 0px #E31E24", duration:.2}}, {u:.2f}); tl.to("#rw{n} .no", {{backgroundColor:"#16a34a", duration:.2}}, {u:.2f});')
    H.append(f'<div class="hd" id="hd{n}"><div class="num">#{n + 1}</div><div class="bar"><b>{a}</b></div><span>{sub}</span></div>')
    J.append(f'tl.fromTo("#hd{n} .num", {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:.45, ease:"expo.out", immediateRender:false}}, {t - .05:.2f});')
    J.append(f'tl.fromTo("#hd{n} .bar", {{opacity:0, scaleX:0, transformOrigin:"50% 50%"}}, {{opacity:1, scaleX:1, duration:.35, ease:"expo.out", immediateRender:false}}, {t + .05:.2f});')
    J.append(f'tl.fromTo("#hd{n} span", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3, immediateRender:false}}, {t + .3:.2f});')
    J.append(f'tl.set("#hd{n}", {{opacity:1}}, {t - .05:.2f}); tl.set("#hd{n}", {{opacity:0}}, 0);')
    sfx("whoosh-short", t - .1, .3); sfx("impact-bass-1", t + .05, .25)
    return k, t, u
def card(i, img, t, u, top=470, h=560, tag=None, rot=-3):
    tg = f'<em>{tag}</em>' if tag else ''
    H.append(f'<div class="card" id="{i}" style="top:{top}px;height:{h}px"><div class="im" style="background-image:url(assets/img/{img})"></div>{tg}</div>')
    J.append(f'tl.fromTo("#{i}", {{opacity:0, x:300, rotation:12, rotationY:-30, transformPerspective:1200}}, {{opacity:1, x:0, rotation:{rot}, rotationY:0, duration:.5, ease:"back.out(1.3)", immediateRender:false}}, {t:.2f}); tl.fromTo("#{i} .im", {{scale:1.15}}, {{scale:1, duration:{u - t:.2f}, ease:"none", immediateRender:false}}, {t:.2f}); tl.to("#{i}", {{opacity:0, x:-200, duration:.3}}, {u - .3:.2f});')
def pops(sel, t, gap=.25):
    J.append(f'tl.fromTo("{sel}", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.3, stagger:{gap}, ease:"back.out(2.5)", immediateRender:false}}, {t:.2f});')
NOTE = '<small class="ill">Illustrative</small>'

# 1 asli maalik: chain
k, t, u = head(0)
H.append('<div class="gfx" id="g0"><div class="slr"><svg class="av" viewBox="0 0 100 100"><circle cx="50" cy="36" r="20"/><path d="M14 96c0-22 16-36 36-36s36 14 36 36z"/></svg><div class="sd"><h6>BECHNE WALA &middot; SELLER</h6><p>Naam: <b>XYZ</b> <small>(kalpanik)</small></p><div class="sck"><i id="sk0">&#10004; Aadhaar match</i><i id="sk1">&#10004; PAN match</i><i id="sk2">&#10004; Registry mein naam</i></div></div><div class="stp">PEHCHAAN &#10004;</div></div><div class="chn">' + "".join(f'<div class="nd"><u>&#2357;&#2367;&#2325;&#2381;&#2352;&#2351; &#2346;&#2340;&#2381;&#2352;</u><b>{y}</b><span>{w}</span></div>' + ('<i>&#10142;</i>' if j < 3 else '') for j, (y, w) in enumerate([("1995", "Maalik A"), ("2008", "Maalik B"), ("2019", "Maalik C"), ("AAJ", "Seller")])) + '</div><small class="ill">Illustrative &middot; naam kalpanik</small></div>')
show("#g0", t + .3, None, "{opacity:0}", "opacity:1, duration:.2")
b0 = t + .45; J.append(f'tl.fromTo("#g0 .slr", {{opacity:0, x:-260, rotation:-6}}, {{opacity:1, x:0, rotation:-1.5, duration:.5, ease:"back.out(1.4)", immediateRender:false}}, {b0 - .15:.2f});'); sfx("whoosh-short", b0 - .2, .3)
p0 = wt(k, "pehchaan"); pops("#g0 .sck i", p0 - .1, .18); sfx("pop", p0, .3)
J.append(f'tl.fromTo("#g0 .stp", {{opacity:0, scale:2.4, rotation:-25}}, {{opacity:1, scale:1, rotation:-12, duration:.3, ease:"power4.in", immediateRender:false}}, {p0 + .6:.2f})'); sfx("impact-bass-1", p0 + .9, .3)
c0 = wt(k, "purane"); pops("#g0 .nd, #g0 .chn i", t + 1.2, .12)
J.append(f'tl.to("#g0 .nd", {{scale:1.12, boxShadow:"0 0 0 5px #E9B949", duration:.17, stagger:.34, yoyo:true, repeat:1}}, {c0 - .1:.2f});')
for q in range(4): sfx("click-soft", c0 + q * .34, .25)
# 2 jamabandi
k, t, u = head(1)
H.append('<div class="gfx" id="g1"><div class="doc"><h5>&#2332;&#2350;&#2366;&#2348;&#2306;&#2342;&#2368; (&#2344;&#2350;&#2370;&#2344;&#2366;)</h5><h4>JAMABANDI</h4><p>&#2326;&#2360;&#2352;&#2366; &#2344;&#2306;. &middot; &#2352;&#2325;&#2348;&#2366; &middot; &#2326;&#2366;&#2340;&#2375;&#2342;&#2366;&#2352;</p><div class="wm">&#2344;&#2350;&#2370;&#2344;&#2366; &middot; SAMPLE</div><div class="seal">&#2340;&#2361;&#2360;&#2368;&#2354;&#2342;&#2366;&#2352;</div><div class="rw" id="j1"><span>Naam</span><b>&#10004; SELLER</b></div><div class="rw" id="j2"><span>Namantaran</span><b>&#10004; ENTRY</b></div></div>' + NOTE + '</div>')
show("#g1", t + .4, u, "{opacity:0, y:60, rotation:4}", 'opacity:1, y:0, rotation:-2, duration:.45, ease:"back.out(1.5)"')
pops("#j1", wt(k, "naam") - .1); pops("#j2", wt(k, "namantaran") - .1)
sfx("click-soft", wt(k, "naam"), .3); sfx("click-soft", wt(k, "namantaran"), .3)
# 3 hissedaar: family tree with signs
k, t, u = head(2)
H.append('<div class="gfx" id="g2"><div class="tree"><div class="top">ZAMEEN</div><svg viewBox="0 0 900 120"><path d="M450 0 V50 M150 50 H750 M150 50 V120 M450 50 V120 M750 50 V120"/></svg><div class="kids">' + "".join(f'<div class="kd" id="kd{j}"><b>{n}</b><i class="{c}">{s}</i></div>' for j, (n, s, c) in enumerate([("WAARIS 1", "&#9997; SIGN", "ok"), ("WAARIS 2", "&#9997; SIGN", "ok"), ("PARTNER", "&#10008; NO SIGN", "no")])) + '</div><div class="warn">SABKE SIGN = DEAL PAKKI</div></div>' + NOTE + '</div>')
show("#g2", t + .4, u, "{opacity:0}", "opacity:1, duration:.25")
pops("#g2 .kd", wt(k, "waaris") - .2, .2); J.append(f'tl.fromTo("#g2 .warn", {{opacity:0, scale:1.5}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)", immediateRender:false}}, {wt(k, "sign") - .2:.2f});')
# 4 loan / case
k, t, u = head(3)
card("c3", "b_statue.jpg", t + .3, u, top=420, h=400, tag="CASE?")
H.append('<div class="tags" id="g3">' + "".join(f'<b id="tg3{j}">{x}</b>' for j, x in enumerate(["&#127974; BANK LOAN", "&#9878; COURT CASE", "&#9995; STAY", "&#128221; PURANA AGREEMENT"])) + '</div>')
show("#g3", t + .3, u, "{opacity:0}", "opacity:1, duration:.2")
for j, (w, nn) in enumerate([("loan", 2), ("court case", 1), ("stay", 1), ("purana", 1)]): pops(f"#tg3{j}", wt(k, w, nn) - .15); sfx("pop", wt(k, w, nn), .25)
# 5 conversion
k, t, u = head(4)
H.append('<div class="gfx" id="g4"><div class="cv"><div class="pc" style="background-image:url(assets/img/b_field.jpg)"><b>KHETI</b></div><i>&#10142;</i><div class="pc" style="background-image:url(assets/img/b_home.jpg)"><b>GHAR</b></div><div class="pc" style="background-image:url(assets/img/b_wh.jpg)"><b>GODAAM</b></div></div><div class="stamp">CONVERSION ZAROORI</div></div>')
show("#g4", t + .3, u, "{opacity:0}", "opacity:1, duration:.2"); pops("#g4 .pc, #g4 .cv i", t + .4, .25)
J.append(f'tl.fromTo("#g4 .stamp", {{opacity:0, scale:2.5, rotation:-15}}, {{opacity:1, scale:1, rotation:-5, duration:.35, ease:"back.out(2.5)", immediateRender:false}}, {wt(k, "zaroori") - .3:.2f});'); sfx("impact-bass-1", wt(k, "zaroori"), .35)
# 6 patta + layout
k, t, u = head(5)
plots = "".join(f'<rect x="{60 + c * 130}" y="{40 + r * 150 + (60 if r else 0)}" width="118" height="130" rx="4" class="{"me" if (r, c) == (1, 3) else ""}"/>' for r in range(2) for c in range(6))
H.append(f'<div class="gfx" id="g5"><svg class="lay" viewBox="0 0 900 420"><rect x="0" y="0" width="900" height="420" rx="16" class="bgp"/><rect x="30" y="180" width="840" height="60" class="rd"/><text x="450" y="220" text-anchor="middle" class="rt">30 FT ROAD</text>{plots}</svg>'
         '<div class="cks">' + "".join(f'<div class="ck" id="ck5{j}"><i>&#10004;</i>{x}</div>' for j, x in enumerate(["PATTA", "APPROVED LAYOUT", "JDA SE VERIFY"])) + '</div>' + '<small class="ill">Illustrative layout &middot; not an official document</small></div>')
show("#g5", t + .3, u, "{opacity:0, y:40}", 'opacity:1, y:0, duration:.35, ease:"power3.out"')
for j, w in enumerate(["patta,", "approved", "JDA"]): pops(f"#ck5{j}", wt(k, w) - .15); sfx("click-soft", wt(k, w), .3)
# 7 naap + kabza
k, t, u = head(6)
H.append('<div class="gfx" id="g6"><div class="site" style="background-image:url(assets/img/b_clear.jpg)"><svg viewBox="0 0 900 520"><polygon id="bnd" points="150,110 760,80 800,440 120,460" pathLength="1"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="16"/>' for x, y in [(150, 110), (760, 80), (800, 440), (120, 460)]) + '</svg><b class="m1">NAAP &#10004;</b><b class="m2">KABZA KISKA?</b></div></div>')
show("#g6", t + .3, u, "{opacity:0, scale:.9}", 'opacity:1, scale:1, duration:.4, ease:"power3.out"')
J.append(f'tl.fromTo("#bnd", {{strokeDasharray:1, strokeDashoffset:1}}, {{strokeDashoffset:0, duration:1, ease:"power2.inOut", immediateRender:false}}, {wt(k, "naap") - .2:.2f});')
pops("#g6 .m1", wt(k, "karwa") - .1); pops("#g6 .m2", wt(k, "kabza", 2) - .2)
# 8 raasta
k, t, u = head(7)
card("c7", "b_road.jpg", t + .3, u, top=420, h=460, tag="RAASTA")
H.append('<div class="stamp2" id="s7">KAAGZON MEIN DARJ?</div>')
show("#s7", wt(k, "kaagzon") - .2, u, "{opacity:0, scale:2.5, rotation:-15}", 'opacity:1, scale:1, rotation:-6, duration:.35, ease:"back.out(2.5)"'); sfx("impact-bass-1", wt(k, "kaagzon"), .35)
# 9 khatre
k, t, u = head(8)
H.append('<div class="gfx" id="g8"><div class="grid4">' + "".join(f'<div class="tl" id="t8{j}" style="background-image:url(assets/img/{im})"><b>{x}</b></div>' for j, (x, im) in enumerate([("ADHIGRAHAN", "b_road.jpg"), ("VAN BHOOMI", "b_field.jpg"), ("NAALA", "b_flood.jpg"), ("HIGH-TENSION", "b_ht.jpg")])) + '</div></div>')
show("#g8", t + .3, u, "{opacity:0}", "opacity:1, duration:.2")
for j, w in enumerate(["Adhigrahan", "van bhoomi", "naala", "high-tension"]): pops(f"#t8{j}", wt(k, w) - .15); sfx("pop", wt(k, w), .25)
# 10 poora kharcha
k, t, u = head(9)
H.append('<div class="gfx" id="g9"><div class="stack">' + "".join(f'<div class="sr" id="sr{j}"><span>{x}</span><b>+</b></div>' for j, x in enumerate(["ZAMEEN KA RATE", "STAMP DUTY", "REGISTRY", "BROKERAGE", "BAKAYA"])) + '<div class="tot">= ASLI KHARCHA</div></div><div class="lik">&#9997; REFUND + KABZA: LIKHIT MEIN</div></div>')
show("#g9", t + .3, u, "{opacity:0}", "opacity:1, duration:.2")
pops("#sr0", t + .4)
for j, w in enumerate(["stamp", "registry", "brokerage", "bakaya"]): pops(f"#sr{j + 1}", wt(k, w) - .15, 0); sfx("click-soft", wt(k, w), .25)
pops("#g9 .tot", wt(k, "jod ke") - .1); pops("#g9 .lik", wt(k, "likhit") - .3); sfx("impact-bass-1", wt(k, "likhit"), .35)

# ---------- 12 CTA ----------
H.append('</div>')

H.append('<div id="cta"><div class="ok">&#10004; 10/10 CHECKED</div><div class="cm">REEL <b>SAVE</b> KARO</div><span>poori checklist yahi hai</span><div class="sh">&#10150; Doston ko share karo</div><svg class="bk" viewBox="0 0 24 24"><path d="M6 2h12a1 1 0 0 1 1 1v19l-7-4.5L5 22V3a1 1 0 0 1 1-1z"/></svg></div>')
show("#cta", S(12) - .1, None, "{opacity:0, y:-40}", 'opacity:1, y:0, duration:.4, ease:"expo.out"')
J.append(f'tl.fromTo("#cta .bk", {{opacity:0, scale:.3, y:60}}, {{opacity:1, scale:1, y:0, duration:.5, ease:"back.out(2)", immediateRender:false}}, {S(12) + .3:.2f}); tl.to("#cta .bk", {{scale:1.15, rotation:-6, duration:.45, yoyo:true, repeat:3, ease:"sine.inOut"}}, {S(12) + .8:.2f});')
s1 = wt(1, "share"); J.append(f'tl.set("#pl1", {{opacity:1}}, {s1 - .45:.2f}); tl.fromTo("#pl1", {{x:-300, y:1250, rotation:-25, scale:.6}}, {{x:745, y:880, rotation:-8, scale:1, duration:.55, ease:"back.out(1.3)", immediateRender:false}}, {s1 - .45:.2f}); tl.to("#pl1", {{x:1250, y:180, rotation:18, scale:.5, duration:.6, ease:"power2.in"}}, {S(2) - .75:.2f}); tl.set("#pl1", {{opacity:0}}, {S(2) - .1:.2f}); tl.set("#pl1", {{opacity:0}}, 0);')
sfx("whoosh", s1 - .5, .3); sfx("whoosh-short", S(2) - .75, .3)
s2 = wt(12, "share"); J.append(f'tl.to("#cta .bk", {{opacity:0, scale:.4, duration:.2}}, {s2 - .45:.2f}); tl.set("#pl2", {{opacity:1}}, {s2 - .45:.2f}); tl.fromTo("#pl2", {{x:-300, y:1300, rotation:-30, scale:.6}}, {{x:415, y:640, rotation:-6, scale:1, duration:.55, ease:"back.out(1.3)", immediateRender:false}}, {s2 - .45:.2f}); tl.to("#pl2 .pc svg", {{x:16, y:-16, duration:.25, yoyo:true, repeat:5, ease:"sine.inOut"}}, {s2 + .15:.2f}); tl.set("#pl2", {{opacity:0}}, 0);')
sfx("whoosh", s2 - .5, .35)
J.append(f'tl.fromTo("#cta .sh", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.5)", immediateRender:false}}, {wt(12, "share") - .2:.2f});')
J.append(f'tl.to("#cta .cm b", {{scale:1.12, duration:.3, yoyo:true, repeat:5}}, {wt(12, "save"):.2f});'); sfx("sparkle", wt(12, "save"), .35)


# ---------- captions ----------
HI = ["10 cheezein", "cheating", "save", "asli maalik", "chain", "jamabandi", "namantaran", "hissedaar", "sabke sign", "bank loan", "court case", "stay", "agreement", "conversion", "patta", "approved layout", "JDA", "naap", "kabza", "raasta", "kaagzon mein darj", "Adhigrahan", "van bhoomi", "naala", "high-tension line", "Stamp duty", "registry", "brokerage", "bakaya", "likhit mein", "ZAMEEN", "bhejo"]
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
    nx = PH[n + 1]["s"] if n + 1 < len(PH) else END; pos = 0
    for j, c in enumerate(chunks):
        a_, b_ = tchar(n, pos), tchar(n, pos + len(c)); pos += len(c) + 1
        b_ = min(b_ + .2, nx - .05) if j == len(chunks) - 1 else b_
        H.append(f'<div class="cp" id="cp{ci}"><div>{hl(c)}</div></div>')
        J.append(f'tl.fromTo("#cp{ci}", {{opacity:0, scale:.88}}, {{opacity:1, scale:1, duration:.1, immediateRender:false}}, {max(.02, a_ - .04):.2f}); tl.to("#cp{ci}", {{opacity:0, duration:.04}}, {max(a_ + .1, b_ - .04):.2f});')
        ci += 1

CSS = """@font-face{font-family:Deva;font-weight:700;src:url(assets/fonts/deva.woff2)}@font-face{font-family:Anton;src:url(assets/fonts/anton.woff2)}@font-face{font-family:Mont;font-weight:700;src:url(assets/fonts/mont700.woff2)}@font-face{font-family:Mont;font-weight:800;src:url(assets/fonts/mont800.woff2)}@font-face{font-family:Mont;font-weight:900;src:url(assets/fonts/mont900.woff2)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif;background:#000}
#talk{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}#talk.ph .img{position:absolute;inset:0;background-size:cover;background-position:center;filter:blur(6px) brightness(.45)}
#talk .you{position:absolute;left:0;right:0;top:1040px;text-align:center;color:rgba(255,255,255,.55)}#talk .you i{font-size:90px;font-style:normal}#talk .you b{display:block;font:400 70px Anton}#talk .you span{font:800 26px Mont}
#topg{position:absolute;left:0;right:0;top:0;height:1920px;z-index:3;opacity:0;overflow:hidden}#topg .im{position:absolute;inset:-40px;background:url(assets/img/b_road.jpg) center/cover;filter:blur(2px) brightness(.32) saturate(.8)}#topg:after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,rgba(0,0,0,0) 30%,rgba(0,0,0,.6) 100%)}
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
#brd{position:absolute;left:56px;right:56px;top:1190px;z-index:25;opacity:0;padding:10px;border-radius:18px;background:rgba(0,0,0,.55);box-shadow:0 20px 60px rgba(0,0,0,.5)}
#brd .bh{margin-bottom:8px;padding:10px 0 12px;border-radius:12px;background:#F5CE3E;text-align:center;font:400 40px/1 Anton;color:#111;border:3px solid #111}
#brd .row{opacity:0;display:flex;gap:6px;height:52px;margin-top:5px;transform-origin:50% 50%}
#brd .no{width:74px;display:flex;align-items:center;justify-content:center;border-radius:10px;background:#111;border:2px solid #fff;font:400 32px Anton;color:#fff}
#brd .ti{width:330px;display:flex;align-items:center;justify-content:center;border-radius:10px;background:#F5CE3E;font:400 32px/1 Anton;color:#111;text-align:center}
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
.pun{position:absolute;left:30px;right:30px;top:1035px;z-index:24;text-align:center}.pun b{opacity:0;display:block;font:900 64px/1.12 Mont;color:#fff;text-shadow:0 4px 0 #000,0 0 30px rgba(0,0,0,.9),0 0 8px #000}.pun r{color:#FF3B3F}.pun y{color:#F5CE3E}
.doc{position:relative;overflow:hidden}.doc h5{text-align:center;font:700 26px Deva;color:#7a5c1e}.doc p{font-family:Deva,Mont!important}.wm{position:absolute;left:-40px;right:-40px;top:46%;text-align:center;transform:rotate(-18deg);font:700 70px Deva,Mont;color:rgba(200,40,40,.13);pointer-events:none}
.seal{position:absolute;right:40px;top:24px;width:110px;height:110px;border-radius:50%;border:4px double rgba(40,60,160,.6);display:flex;align-items:center;justify-content:center;font:700 20px Deva;color:rgba(40,60,160,.7);transform:rotate(-14deg)}
.chn .nd u{display:block;text-decoration:none;font:700 16px Deva;color:#7a5c1e;border-bottom:1px solid #ccc;margin-bottom:4px}
#cta .ok{display:inline-block;margin-bottom:22px;padding:10px 30px;border-radius:40px;background:#16a34a;color:#fff;font:900 38px Mont}
.cp{position:absolute;left:40px;right:40px;top:1560px;text-align:center;opacity:0;z-index:35}.cp div{display:inline-block;padding:4px 20px 8px;border-radius:10px;background:#fff;font:900 56px/1.12 Mont;color:#111;box-shadow:0 8px 24px rgba(0,0,0,.45)}.y{color:#111;background:#E9B949;border-radius:6px;padding:0 6px}"""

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
