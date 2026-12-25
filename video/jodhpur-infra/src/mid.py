# ---------- 0 HOOK: Jodhpur neon outline ----------
FDX = float(open("rec/face_dur.txt").read()) if os.path.exists("rec/face_dur.txt") else 0
ta = round(max(S(1) - .2, FDX + 1.0), 2)
J.append(f'tl.set("#dimal", {{opacity:0}}, 0); tl.to("#dimal", {{opacity:1, duration:.5}}, {ta - .5:.2f}); tl.set("#rajl", {{opacity:0}}, 0);')
J.append(f'tl.fromTo("#alw", {{opacity:0}}, {{opacity:1, duration:.4, immediateRender:false}}, {ta - .2:.2f});')
H.append('<div id="title"><span>JODHPUR</span><b>REAL ESTATE</b></div><div id="grit"></div>')
J.append('tl.set("#teh", {opacity:0}, 0); tl.to("#teh", {opacity:1, duration:.4}, %s);' % (ta - .2))
J.append('tl.set("#cred", {opacity:0}, 0); tl.to("#cred", {opacity:1, duration:.3}, %s);' % ta)
J.append('tl.set("#dk", {opacity:.86}, 0); tl.set("#grit", {opacity:1}, 0); tl.fromTo("#rdb", {strokeDashoffset:1}, {strokeDashoffset:0, duration:1.2, ease:"power2.inOut"}, %.2f); tl.fromTo("#rdf", {fillOpacity:0}, {fillOpacity:.14, duration:.5}, %.2f); tl.fromTo("#rdg", {opacity:0}, {opacity:1, duration:.4}, %.2f);' % (max(0, FDX - .15), FDX + .8, FDX + .8))
J.append(f'tl.fromTo("#title span", {{opacity:0, scale:2}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {FDX + .02:.2f}); tl.fromTo("#title b", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3}}, {FDX + .25:.2f});')
J.append(f'tl.to("#title", {{opacity:0, duration:.25}}, {ta - .25:.2f}); tl.to(["#dk", "#grit"], {{opacity:0, duration:.4}}, {ta - .2:.2f}); tl.to(["#rdb", "#rdg", "#rdf"], {{opacity:0, duration:.4}}, {ta:.2f});')
sfx("impact-bass-1", FDX + .02, .45); sfx("whoosh", max(0, FDX - .05), .3)
J.append(f'tl.set("#tnames", {{opacity:1}}, {ta - .3:.2f});')
J.append(f'document.querySelectorAll(".tnm").forEach((e,i)=>{{ tl.fromTo(e, {{opacity:0}}, {{opacity:1, duration:.25, immediateRender:false}}, {ta - .3:.2f} + i*.1); }});')
J.append(f'tl.fromTo(".th", {{fillOpacity:0}}, {{fillOpacity:.18, duration:.2, yoyo:true, repeat:1, stagger:.1, immediateRender:false}}, {ta - .3:.2f});')
tr_ = ta + .3
J.append(f'tl.set("#rail", {{opacity:1}}, {tr_:.2f}); tl.fromTo("#rail .rw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.9, ease:"power1.inOut", immediateRender:false}}, {tr_:.2f}); tl.to("#rail .rw", {{strokeWidth:3, opacity:.6, duration:.4}}, {wt(1, "Nagaur") - .2:.2f});')
J.append(f'tl.to(".tnm", {{opacity:.55, duration:.3}}, {wt(1, "Nagaur") - .2:.2f});')
def shade(nm, t, until, op=.42):
    if nm not in TEH: return
    k = list(TEH).index(nm) + 1
    J.append(f'tl.fromTo("#th_{nm.replace(" ", "_")}", {{fillOpacity:0}}, {{fillOpacity:{op}, duration:.3, immediateRender:false}}, {t:.2f}); tl.to("#th_{nm.replace(" ", "_")}", {{fillOpacity:0, duration:.3}}, {until - .3:.2f});')
    J.append(f'tl.fromTo("#tnames text:nth-child({k})", {{fill:"#fff"}}, {{fill:"#FFD400", duration:.2, immediateRender:false}}, {t:.2f}); tl.to("#tnames text:nth-child({k})", {{fill:"#fff", duration:.2}}, {until - .2:.2f});')
def names(on, t): J.append(f'tl.to("#tnames", {{opacity:{1 if on else 0}, duration:.3}}, {t:.2f});')

# ---------- 1 ROADS ----------
tc = zoom(S(1) - .1, (wp(26.25, 72.95), 20500), 1.2)
DEST = {"e": ("AJMER / JAIPUR", (26.45, 74.64)), "n": ("NAGAUR / BIKANER", (26.987, 73.739)), "w": ("JAISALMER", (26.915, 70.908)),
        "sw": ("BARMER", (25.746, 71.392)), "s": ("PALI", (25.771, 73.323))}
GROUPS = [("e", "NH25", lambda b: 45 < b < 130, wt(1, "Ajmer"), True),
          ("n", "NH62", lambda b: b > 330 or b < 50, wt(1, "Nagaur"), True),
          ("w", "NH125", lambda b: 250 < b < 320, wt(1, "Jaisalmer"), False),
          ("sw", "NH25", lambda b: 195 < b < 260, wt(1, "Barmer"), False),
          ("s", "NH62", lambda b: 130 < b < 200, wt(1, "Pali"), False)]
for g, ref, sec, t0, nk in GROUPS:
    dn, dp = DEST[g]; rmax = min(km(dp, ALW) + 4, 100)
    segs = ways(ref, sec, rmax, nk)
    kept = []
    for dk, pts in sorted(segs, key=lambda x: -len(x[1])):
        m_ = pts[len(pts) // 2]
        if all(min(km(m_, q) for q in kp[::3]) > .6 for _, kp in kept): kept.append((dk, pts))
    segs = kept
    SVG.append(f'<g id="rd_{g}" style="opacity:0">' + "".join(f'<path class="rd" pathLength="1" d="{pd([wp(*q) for q in pts])}" style="fill:none;stroke:{GOLD};stroke-width:9;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 6px {GOLD})" data-d="{dk:.1f}"/>' for dk, pts in segs) + '</g>')
    t0 = max(t0 - .15, tc)
    J.append(f'tl.set("#rd_{g}", {{opacity:1}}, {t0:.2f}); document.querySelectorAll("#rd_{g} .rd").forEach(e=>{{ const d=+e.dataset.d; tl.fromTo(e, {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.3, ease:"none", immediateRender:false}}, {t0:.2f} + d/{rmax:.0f}*.9); }});')
    J.append(f'tl.to("#rd_{g} .rd", {{strokeWidth:5, opacity:.75, duration:.4}}, {S(2) + .3:.2f}); tl.to("#rd_{g}", {{opacity:0, duration:.4}}, {S(3) - .2:.2f});')
    if km(dp, ALW) > 96 and segs:
        far = max((q for _, pts in segs for q in pts if km(q, ALW) < 96), key=lambda q: km(q, ALW))
        bb = (math.degrees(math.atan2((dp[1] - ALW[1]) * KX, (dp[0] - ALW[0]) * 111)) + 360) % 360
        dn = dn + " " + ["&uarr;", "&nearr;", "&rarr;", "&searr;", "&darr;", "&swarr;", "&larr;", "&nwarr;"][int((bb + 22.5) // 45) % 8]; dp = far
    circ(wp(*dp), t0 + .1, S(2) + .2, 9 * PXKM)
    lab(dn, wp(*dp), t0 + .3, S(2) + .2, tc, dy=-88, cls="big")
    sfx("click-soft", t0, .18); sfx("pop", t0 + .5, .2)
shade("Bilara", wt(1, "Ajmer") - .1, wt(1, "Nagaur")); shade("Luni", wt(1, "Pali") - .1, S(2) - .1)
J.append(f'tl.to("#alw", {{opacity:.5, duration:.3}}, {S(1):.2f});')

# ---------- 2 AMRITSAR-JAMNAGAR EXPRESSWAY ----------
te = zoom(S(2) - .1, (wp(26.35, 72.75), 15000), 1.0)
J.append(f'tl.to("#alw", {{opacity:1, duration:.3}}, {te - .3:.2f});')
DME = [w for w in RD if "NH754K" in w["tags"].get("ref", "")]
SVG.append('<g id="dme" style="opacity:0">' + "".join(f'<path class="dm" pathLength="1" d="{pd([wp(p["lat"], p["lon"]) for p in w["geometry"]])}" style="fill:none;stroke:{BLUE};stroke-width:9;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px {BLUE})" data-l="{w["geometry"][0]["lat"]:.4f}"/>' for w in DME) + '</g>')
td = max(te - .2, wt(2, "Expressway") - .2)
J.append(f'tl.set("#dme", {{opacity:1}}, {td:.2f}); document.querySelectorAll("#dme .dm").forEach(e=>{{ const l=+e.dataset.l; tl.fromTo(e, {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.25, ease:"none", immediateRender:false}}, {td:.2f} + Math.max(0,(27.3-l))/1.6*1.1); }});')
J.append(f'tl.to("#dme .dm", {{strokeWidth:5, duration:.3}}, {S(3) - .2:.2f}); tl.to("#dme", {{opacity:0, duration:.3}}, {S(3) + .3:.2f});')
lab("AMRITSAR&ndash;JAMNAGAR EXPRESSWAY", wp(26.95, 72.55), td + .4, S(3) + .2, te, dy=0, cls="rl blue")
for nm_, pp_, kw_, dy_ in (("BALESAR", (26.39, 72.49), "Balesar", -94), ("AGOLAI EXIT", (26.29, 72.585), "Agolai", 94)):
    tq = wt(2, kw_); circ(wp(*pp_), tq, S(3) + .1, 6 * PXKM)
    lab(nm_, wp(*pp_), tq + .15, S(3) + .1, te, dy=dy_, cls="big"); sfx("pop", tq, .25)
shade("Balesar", wt(2, "Balesar") - .1, S(3))
names(False, S(3) - .2)

# ---------- 3 AIRPORT + STATION ----------
AP = (26.2628, 73.0524); JN = (26.2840, 73.0236)
tap = zoom(S(3) - .1, (wp(26.268, 73.035), 1500), 1.1)
mark(wp(*AP), wt(3, "airport"), S(4) - .1, "mk_ap"); lab("&#9992; JODHPUR AIRPORT", wp(*AP), wt(3, "airport"), S(4) - .1, tap, dy=70, cls="big")
mark(wp(*JN), wt(3, "station"), S(4) - .1, "mk_jn"); lab("&#128646; JODHPUR JN", wp(*JN), wt(3, "station"), S(4) - .1, tap, dy=-70, cls="big")
H.append('<div class="stat" id="aps"><div><b>&#8377;<em id="apc">0</em> CR</b><span>NAYA TERMINAL</span></div><div><b>&#8377;<em id="stc">0</em> CR</b><span>STATION MAKEOVER</span></div></div>')
show("#aps", wt(3, "480") - .2, S(4) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("apc", 0, 480, wt(3, "480"), .8); count("stc", 0, 474, wt(3, "474"), .8)
H.append('<div class="ind" id="ind4">Terminal: operational July 2026 &middot; station: Amrit Bharat scheme</div>'); show("#ind4", tap, S(4) - .1, "{opacity:0}", "opacity:1, duration:.3")
sfx("whoosh", tap, .25); sfx("ping", wt(3, "480"), .25)

# ---------- 4 INDUSTRY ----------
BO = (26.160, 72.950)
tin = zoom(S(4) - .1, (wp(26.20, 72.99), 3200), 1.0)
mark(wp(*BO), wt(4, "Boranada"), S(5) - .1, "mk_bo"); lab("BORANADA", wp(*BO), wt(4, "Boranada"), S(5) - .1, tin, dy=-60, cls="big")
lab("MEDICAL DEVICE PARK &middot; RIICO", wp(*BO), wt(4, "Medical") + .1, S(5) - .1, tin, dy=56, cls="hot")
H.append('<div class="mp" id="dmic">JODHPUR&ndash;PALI&ndash;MARWAR &middot; DMIC</div>'); show("#dmic", wt(4, "Marwar") - .2, S(5) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
card("c_ind", "ind.jpg", "RIICO INDUSTRIAL AREAS", "JODHPUR", wt(4, "industrial") - .2, S(5) - .05, top=880, h=320)
shade("Luni", wt(4, "Boranada") - .1, S(5), .3)
sfx("pop", wt(4, "Boranada"), .3)

# ---------- 5 EDUCATION + MEDICAL ----------
AI = (26.2399, 73.0068); IIT = (26.4746, 73.1140)
ted = zoom(S(5) - .1, (wp(26.36, 73.06), 5200), 1.0)
mark(wp(*AI), wt(5, "AIIMS"), S(6) - .1, "mk_ai"); lab("AIIMS JODHPUR", wp(*AI), wt(5, "AIIMS"), S(6) - .1, ted, dy=60, cls="big")
mark(wp(*IIT), wt(5, "IIT"), S(6) - .1, "mk_iit"); lab("IIT JODHPUR", wp(*IIT), wt(5, "IIT"), S(6) - .1, ted, dy=-60, cls="big")
H.append('<div class="mp" id="edu">MEDICAL + EDUCATION HUB</div>'); show("#edu", wt(5, "hub") - .3, S(6) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
sfx("pop", wt(5, "AIIMS"), .3); sfx("pop", wt(5, "IIT"), .3)

# ---------- 6 TOURISM ----------
MG = (26.2980, 73.0184); UB = (26.2813, 73.0471)
ttr = zoom(S(6) - .1, (wp(26.288, 73.032), 1400), 1.0)
mark(wp(*MG), wt(6, "Mehrangarh"), S(7) - .1, "mk_mg"); lab("MEHRANGARH FORT", wp(*MG), wt(6, "Mehrangarh"), S(7) - .1, ttr, dy=-64, cls="big")
mark(wp(*UB), wt(6, "Umaid"), S(7) - .1, "mk_ub"); lab("UMAID BHAWAN PALACE", wp(*UB), wt(6, "Umaid"), S(7) - .1, ttr, dy=64, cls="big")
sfx("pop", wt(6, "Mehrangarh"), .3); sfx("pop", wt(6, "Umaid"), .3)

# ---------- 7 MASTER PLAN 395 GAON ----------
t9 = zoom(S(7) - .1, (wp(26.26, 73.03), 4600), 1.1)
J.append(f'tl.to("#night", {{opacity:.72, duration:.6}}, {S(7) - .1:.2f}); tl.to("#alw", {{opacity:0, duration:.3}}, {S(7):.2f}); tl.to("#rail", {{opacity:0, duration:.3}}, {S(7):.2f});')
VIL = json.load(open("vil.json"))["elements"]
cand = sorted([(e["lat"], e["lon"]) for e in VIL if km((e["lat"], e["lon"]), ALW) > 5], key=lambda q: km(q, ALW))[:395]
SVG.append('<defs><radialGradient id="cgl"><stop offset="0" stop-color="#FFD36B" stop-opacity=".75"/><stop offset=".6" stop-color="#FF9A3C" stop-opacity=".35"/><stop offset="1" stop-color="#FF9A3C" stop-opacity="0"/></radialGradient></defs>')
SVG.append(f'<circle id="cg" cx="{CW[0]:.0f}" cy="{CW[1]:.0f}" r="{5 * PXKM:.0f}" style="fill:url(#cgl);opacity:0"/>')
SVG.append('<g id="vg">' + "".join(f'<path class="vl" pathLength="1" d="M{wp(*q)[0]:.0f} {wp(*q)[1]:.0f} L{CW[0]:.0f} {CW[1]:.0f}" style="fill:none;stroke:#FFD36B;stroke-width:2;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;opacity:0"/><circle class="vd" cx="{wp(*q)[0]:.0f}" cy="{wp(*q)[1]:.0f}" r="8" style="fill:#FFE9A8;opacity:0;filter:drop-shadow(0 0 10px #FFC42E) drop-shadow(0 0 3px #fff)"/>' for q in cand) + '</g>')
RMX = max(km(q, ALW) for q in cand)
SVG.append(f'<circle id="mpb" cx="{CW[0]:.0f}" cy="{CW[1]:.0f}" r="{4 * PXKM:.0f}" style="fill:none;stroke:{CYAN};stroke-width:5;stroke-dasharray:14 10;vector-effect:non-scaling-stroke;opacity:0;filter:drop-shadow(0 0 8px {CYAN})"/>')
t86 = wt(7, "395") - .3
J.append(f'tl.fromTo("#cg", {{opacity:0}}, {{opacity:1, duration:.5, immediateRender:false}}, {t9 - .3:.2f});')
J.append(f'document.querySelectorAll("#vg .vd").forEach((e,i)=>{{ tl.fromTo(e, {{opacity:0}}, {{opacity:1, duration:.12, immediateRender:false}}, {t86:.2f} + i*.005); }});')
J.append(f'document.querySelectorAll("#vg .vl").forEach((e,i)=>{{ if(i%14) return; tl.fromTo(e, {{strokeDashoffset:1, opacity:0}}, {{strokeDashoffset:0, opacity:.55, duration:.6, ease:"power2.inOut", immediateRender:false}}, {t86 + .5:.2f} + i*.004); }});')
J.append(f'tl.fromTo("#vg .vd", {{opacity:1}}, {{opacity:.45, duration:.35, yoyo:true, repeat:5, stagger:{{each:.002, from:"random"}}, ease:"sine.inOut", immediateRender:false}}, {t86 + 1.9:.2f});')
J.append(f'tl.to("#cg", {{attr:{{r:{RMX * PXKM:.0f}}}, duration:2.2, ease:"power2.out"}}, {t86 + .6:.2f});')
J.append(f'tl.fromTo("#mpb", {{opacity:0, attr:{{r:{4 * PXKM:.0f}}}}}, {{opacity:1, attr:{{r:{(RMX + .8) * PXKM:.0f}}}, duration:2.0, ease:"power2.out", immediateRender:false}}, {t86 + .9:.2f});')
H.append('<div class="stat one" id="g86"><div><b id="gn">0</b><span>GAON &middot; MASTER PLAN 2031</span></div></div>'); show("#g86", t86, S(8) + .3, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("gn", 0, 395, t86 + .05, 1.6)
H.append('<div class="ind" id="ind9">Illustrative &middot; gaon ki list official nahi</div>'); show("#ind9", t86, S(8) + .3, "{opacity:0}", "opacity:1, duration:.3")
sfx("riser", t86 - .2, .25); sfx("sparkle", wt(7, "gaon"), .3)

# ---------- 8 RATES + WHERE + INVESTMENT ----------
th = zoom(S(8) - .1, (wp(26.25, 73.01), 2600), 1.0)
CHC = wp(26.270, 73.020)
SVG.append(f'<ellipse id="cityhl" cx="{CHC[0]:.0f}" cy="{CHC[1]:.0f}" rx="{6.5*PXKM:.0f}" ry="{6.0*PXKM:.0f}" style="fill:#FFD400;fill-opacity:.22;stroke:#FFD400;stroke-width:6;stroke-dasharray:14 9;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 12px #FFD400);opacity:0"/>')
show("#cityhl", wt(8, "shehar") - .2, wt(8, "Log") + .2, "{opacity:0}", "opacity:1, duration:.35")
J.append(f'tl.fromTo("#cityhl", {{fillOpacity:.1}}, {{fillOpacity:.32, duration:.4, repeat:3, yoyo:true, immediateRender:false}}, {wt(8, "shehar"):.2f});')
lab("JODHPUR SHEHAR", (CHC[0], CHC[1] - 7.2 * PXKM), wt(8, "shehar"), wt(8, "Log") + .2, th, dy=0, cls="big")
H.append('<div class="rate" id="rate"><small>JODHPUR SHEHAR &middot; AVERAGE RATE</small><b>&#8377;<em id="rv">0</em></b><span>PER GAJ (SQ YARD) &middot; LAGBHAG</span></div>')
show("#rate", S(8) + .1, wt(8, "Log") + .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35, ease:"power3.out"'); count("rv", 0, 23000, wt(8, "23,000") - .7, .9); sfx("ping", wt(8, "23,000"), .25)
def hot(gid, ws, t0, until, col="#FF5FD2"):
    SVG.append(f'<g id="{gid}" style="opacity:0">' + "".join(f'<path class="hw" pathLength="1" d="{pd([wp(*q) for q in pts])}" style="fill:none;stroke:{col};stroke-width:18;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 14px {col})"/>' for pts in ws) + '</g>')
    J.append(f'tl.set("#{gid}", {{opacity:1}}, {t0:.2f}); tl.fromTo("#{gid} .hw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.7, ease:"power2.out", immediateRender:false}}, {t0:.2f}); tl.to("#{gid}", {{opacity:0, duration:.3}}, {until - .3:.2f});')
PR = (26.2641, 72.9921); CB = (26.2630, 72.9747)
tinv = wt(8, "Investment") - .1
mark(wp(*PR), wt(8, "Pal Road"), tinv, "mk_pr"); lab("PAL ROAD", wp(*PR), wt(8, "Pal Road"), tinv, th, dy=-58, cls="big pink")
mark(wp(*CB), wt(8, "Chopasni"), tinv, "mk_cb"); lab("CHOPASNI HOUSING BOARD", wp(*CB), wt(8, "Chopasni"), tinv, th, dy=58, cls="big pink")
hot("hot_pl", [p for _, p in ways("NH62", lambda b: 120 < b < 200, 16, False)], wt(8, "Pali Road") - .1, tinv + .3, "#3FE0FF")
lab("PALI ROAD", wp(26.16, 73.08), wt(8, "Pali Road"), tinv, th, dy=0, cls="big")
H.append('<div class="hl" id="hlist"><small>LOG YAHAN JA RAHE HAIN</small>'
         '<div class="r" id="h1"><b>PAL ROAD</b><i id="y1">&rarr; RENTAL DEMAND</i></div>'
         '<div class="r" id="h2"><b>CHOPASNI HOUSING BOARD</b><i id="y2">&rarr; RENTAL DEMAND</i></div>'
         '<div class="r" id="h3"><b>PALI ROAD</b><i id="y3">&rarr; ABHI AFFORDABLE</i></div></div>')
show("#hlist", wt(8, "Log") - .1, tinv, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.3')
for k_, w_ in (("h1", "Pal Road"), ("h2", "Chopasni"), ("h3", "Pali Road")):
    show("#" + k_, wt(8, w_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3, ease:"power3.out"'); sfx("click-soft", wt(8, w_), .2)
for y_, w_ in (("y1", "rental"), ("y2", "rental"), ("y3", "affordable")): show("#" + y_, wt(8, w_) - .1, None, "{opacity:0, x:20}", 'opacity:1, x:0, duration:.3')
H.append('<div class="why inv" id="inv"><b>INVESTMENT OPPORTUNITY</b><div class="r" id="iv0">&#10003; PAL ROAD &middot; PALI ROAD</div><div class="r" id="iv1">&#10003; BORANADA INDUSTRIAL SIDE</div><div class="r" id="iv2">&#10003; EXPRESSWAY EXITS</div><div class="warn">&#9888; KAGAZ JAANCH KE HI</div></div>')
show("#inv", tinv, S(9) - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("impact-bass-1", wt(8, "Investment"), .25)
for n_, kw_, nn_ in ((0, "Pal Road", 2), (1, "Boranada", 1), (2, "exits", 1)): show(f"#iv{n_}", wt(8, kw_, nn_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3')
INV = [('PAL ROAD', PR, ("Pal Road", 2), -62, -60), ('PALI ROAD', (26.17, 73.07), ("Pali Road", 2), 62, 60), ('BORANADA', BO, ("Boranada", 1), 62, -80), ('EXIT &middot; AGOLAI', (26.29, 72.585), ("exits", 1), -62, 0), ('EXIT &middot; TINWARI SIDE', (26.54, 72.71), ("exits", 1), -62, 40)]
tiv = zoom(tinv, (wp(26.33, 72.86), 9000), 1.0)
for n_, (nm_, pp_, kw_, dy_, dx_) in enumerate(INV):
    tt_ = max(tiv, wt(8, *kw_)) + (n_ == 4) * .3
    circ(wp(*pp_), tt_, S(9) - .1, None, "#3CE65A")
    q_ = wp(*pp_); w_ = cam_at(tiv + .1)[1]
    lab(nm_, (q_[0] + dx_ * w_ / 1080, q_[1]), tt_ + .15, S(9) - .1, tiv, dy=dy_, cls="gl"); sfx("pop", tt_, .2)
show("#inv .warn", wt(8, "kagaz") - .1, None, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3')
H.append('<div class="ind" id="ind3">Broker / portal estimates (2026) &middot; registry rate alag ho sakta hai</div>'); show("#ind3", S(8) + .1, S(9) - .1, "{opacity:0}", "opacity:1, duration:.3")

J.append(f'tl.to(["#cg", "#vg", "#mpb"], {{opacity:0, duration:.35}}, {S(8) - .2:.2f}); tl.set(["#cg", "#vg", "#mpb"], {{visibility:"hidden"}}, {S(8) + .2:.2f});')
J.append(f'tl.to("#night", {{opacity:0, duration:.4}}, {S(8) - .2:.2f});')
H.append('<div id="teaser">&#9889; END MEIN: KAHAN INVEST KAREIN?</div>')
J.append(f'tl.set("#teaser", {{top:300, scale:.82}}, 0); tl.fromTo("#teaser", {{opacity:0, y:-12}}, {{opacity:1, y:0, duration:.4, immediateRender:false}}, {ta - .1:.2f}); tl.fromTo("#teaser", {{boxShadow:"0 0 0px rgba(60,230,90,0)"}}, {{boxShadow:"0 0 26px rgba(60,230,90,.9)", duration:.4, yoyo:true, repeat:3, ease:"sine.inOut", immediateRender:false}}, {ta + .2:.2f});')
J.append(f'tl.to("#teaser", {{opacity:0, duration:.35}}, {wt(1, "Nagaur") - .45:.2f});')
# ---------- hook: INVEST neon + preview of the investment spots ----------
tE = max(FDX + .3, wt(0, "end") - .05)
H.append('<div id="neon">INVEST</div>')
J.append(f'tl.to("#title", {{opacity:0, scale:.9, duration:.3}}, {tE - .05:.2f});')
J.append(f'tl.fromTo("#neon", {{opacity:0}}, {{opacity:1, duration:.06, yoyo:true, repeat:5, immediateRender:false}}, {tE:.2f}); tl.set("#neon", {{opacity:1}}, {tE + .4:.2f}); tl.fromTo("#neon", {{textShadow:"0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246"}}, {{textShadow:"0 0 18px #FF5A6A,0 0 50px #FF3246,0 0 110px #FF3246", duration:.45, yoyo:true, repeat:5, ease:"sine.inOut", immediateRender:false}}, {tE + .4:.2f}); tl.to("#neon", {{opacity:0, duration:.35}}, {ta - .3:.2f});')
sfx("impact-bass-1", tE, .4)
HV = (wp(26.33, 72.86), 9000); CAMS.insert(1, (round(tE + .1, 2), .7, HV[0], HV[1]))
for n_, (nm_, pp_, _, dy_, dx_) in enumerate(INV):
    tq = tE + .5 + n_ * .16
    circ(wp(*pp_), tq, ta - .1, HV[1] / 13, "#3CE65A")
    q_ = wp(*pp_); lab(nm_.replace(" &middot; ", " "), (q_[0] + dx_ * HV[1] / 1080, q_[1]), tq + .1, ta, tE + 1.0, dy=dy_, cls="gl"); sfx("pop", tq, .15)
