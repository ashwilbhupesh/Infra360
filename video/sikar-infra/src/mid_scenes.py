# ---------- 1 ROADS ----------
tc = zoom(S(1) - .1, (wp(27.62, 75.15), 15000), 1.2)
DEST = {"se": ("JAIPUR", TOWN["Jaipur"]), "n": ("CHURU", TOWN["Churu"]), "ne": ("JHUNJHUNU", TOWN["Jhunjhunu"]),
        "e": ("KHANDELA", TOWN["Khandela"]), "sw": ("DIDWANA / NAGAUR", TOWN["Didwana"])}
GROUPS = [("se", "NH52", lambda b: 100 < b < 170, wt(1, "Jaipur"), True),
          ("n", "NH52", lambda b: b > 300 or b < 15, wt(1, "Churu"), True),
          ("ne", "SH8", lambda b: b < 60, wt(1, "Jhunjhunu"), True),
          ("e", "SH37B", lambda b: 50 < b < 120, wt(1, "Khandela"), True),
          ("sw", "SH37B", lambda b: 190 < b < 260, wt(1, "Didwana"), False)]
for g, ref, sec, t0, nk in GROUPS:
    dn, dp = DEST[g]; rmax = min(km(dp, ALW) + 4, 80)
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
    if km(dp, ALW) > 76 and segs:
        far = max((q for _, pts in segs for q in pts if km(q, ALW) < 76), key=lambda q: km(q, ALW))
        bb = (math.degrees(math.atan2((dp[1] - ALW[1]) * KX, (dp[0] - ALW[0]) * 111)) + 360) % 360
        dn = dn + " " + ["&uarr;", "&nearr;", "&rarr;", "&searr;", "&darr;", "&swarr;", "&larr;", "&nwarr;"][int((bb + 22.5) // 45) % 8]; dp = far
    circ(wp(*dp), t0 + .1, S(2) + .2, 7 * PXKM)
    lab(dn, wp(*dp), t0 + .3, S(2) + .2, tc, dy=-80, cls="big")
    sfx("click-soft", t0, .18); sfx("pop", t0 + .5, .2)
shade("Khandela", wt(1, "Khandela") - .1, wt(1, "Didwana")); shade("Dhod", wt(1, "Didwana") - .1, S(2) - .1)
J.append(f'tl.to("#alw", {{opacity:.5, duration:.3}}, {S(1):.2f});')

# ---------- 2 KOTPUTLI-KISHANGARH (indicative) + Kotputli-Bikaner (proposed) ----------
te = zoom(S(2) - .1, (wp(27.35, 75.35), 15500), 1.0)
J.append(f'tl.to("#alw", {{opacity:1, duration:.3}}, {te - .3:.2f});')
KK = [(27.70, 76.20), (27.66, 75.80), (27.605, 75.50), (27.486, 75.378), (27.366, 75.399), (27.10, 75.20), (26.85, 75.00), (26.59, 74.86)]
SVG.append(f'<path id="kk" pathLength="1" d="{pd([wp(*q) for q in KK])}" style="fill:none;stroke:{BLUE};stroke-width:10;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 12px {BLUE});opacity:0"/>')
SVG.append(f'<path id="kk2" d="{pd([wp(*q) for q in KK])}" style="fill:none;stroke:#fff;stroke-width:3;stroke-dasharray:10 12;vector-effect:non-scaling-stroke;opacity:0"/>')
td = max(te - .2, wt(2, "Kotputli") - .2)
draw("#kk", td, 1.5, "power1.inOut"); show("#kk2", td + 1.4, S(3) + .1, "{opacity:0}", "opacity:.9, duration:.3"); hide("#kk", S(3) + .1)
lab("KOTPUTLI &rarr;", wp(27.70, 76.05), td + .2, S(3) + .1, te, dy=0, cls="big")
lab("&darr; KISHANGARH", wp(26.75, 74.95), td + 1.2, S(3) + .1, te, dy=0, cls="big")
for nm_, pp_, kw_, dy_ in (("KHANDELA", (27.605, 75.50), "Khandela", -90), ("PALSANA", (27.486, 75.378), "Palsana", -90), ("KHATU SHYAM JI", (27.366, 75.399), "Khatu", 90)):
    tq = wt(2, kw_); circ(wp(*pp_), tq, S(3) + .1, 5 * PXKM)
    lab(nm_, wp(*pp_), tq + .15, S(3) + .1, te, dy=dy_, cls="big"); sfx("pop", tq, .25)
H.append('<div class="mp" id="kbx">KOTPUTLI&ndash;BIKANER EXPRESSWAY &middot; PRASTAVIT</div>'); show("#kbx", wt(2, "Bikaner") - .2, S(3) + .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
H.append('<div class="ind" id="indkk">Greenfield expressway &middot; alignment indicative</div>'); show("#indkk", td, S(3) + .1, "{opacity:0}", "opacity:1, duration:.3")
shade("Khandela", wt(2, "Khandela") - .1, S(3))
names(False, S(3) - .2)

# ---------- 3 RINGAS-KHATU RAIL ----------
RG = TOWN["Ringas"]; KH = TOWN["Khatu Shyam Ji"]
trl = zoom(S(3) - .1, (wp(27.37, 75.48), 2600), 1.1)
SVG.append(f'<path id="rkl" pathLength="1" d="{pd([wp(*RG), wp(27.37, 75.48), wp(*KH)])}" style="fill:none;stroke:#FF4D6D;stroke-width:10;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px #FF4D6D);opacity:0"/>')
draw("#rkl", wt(3, "Ringas"), 1.2, "power1.inOut"); hide("#rkl", S(4) - .1)
mark(wp(*RG), wt(3, "Ringas"), S(4) - .1, "mk_rg"); lab("&#128646; RINGAS JN", wp(*RG), wt(3, "Ringas"), S(4) - .1, trl, dy=-60, cls="big")
mark(wp(*KH), wt(3, "Khatu"), S(4) - .1, "mk_kh"); lab("KHATU SHYAM JI", wp(*KH), wt(3, "Khatu"), S(4) - .1, trl, dy=-60, cls="big")
H.append('<div class="stat" id="rks"><div><b>&#8377;<em id="rkc">0</em> CR</b><span>NAYI RAIL LINE</span></div><div><b><em id="rkk">0</em> KM</b><span>RINGAS &rarr; KHATU</span></div></div>')
show("#rks", wt(3, "254") - .2, S(4) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("rkc", 0, 254, wt(3, "254"), .8); count("rkk", 0, 17, wt(3, "254"), .8)
sfx("whoosh", wt(3, "Ringas"), .25)

# ---------- 4 KHATU SHYAM JI ----------
tkh = zoom(S(4) - .1, (wp(27.37, 75.40), 1500), 1.0)
mark(wp(*KH), S(4) + .1, S(5) - .1, "mk_kh2"); lab("KHATU SHYAM JI", wp(*KH), S(4) + .2, S(5) - .1, tkh, dy=-70, cls="big")
H.append('<div class="stat one" id="khs"><div><b>50 LAKH &ndash; 1 CR</b><span>SHRADDHALU HAR SAAL</span></div></div>'); show("#khs", wt(4, "50") - .2, S(5) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35")
H.append('<div class="mp" id="khc">&#8377;100 CR CORRIDOR</div>'); show("#khc", wt(4, "corridor") - .3, S(5) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
H.append('<div class="ind" id="indkh">Railway Minister: 50&ndash;60 lakh &middot; Patrika: ~1 crore</div>'); show("#indkh", S(4) + .1, S(5) - .1, "{opacity:0}", "opacity:1, duration:.3")
sfx("sparkle", wt(4, "50"), .25)

# ---------- 5 GANESHWAR RIICO ----------
GW = TOWN["Ganeshwar"]
tin = zoom(S(5) - .1, (wp(27.62, 75.70), 4200), 1.0)
mark(wp(*GW), wt(5, "Ganeshwar"), S(6) - .1, "mk_gw"); lab("GANESHWAR &middot; RIICO", wp(*GW), wt(5, "Ganeshwar"), S(6) - .1, tin, dy=-60, cls="big")
lab("#1 DEMAND &middot; 46 PLOT", wp(*GW), wt(5, "pehle") - .1, S(6) - .1, tin, dy=56, cls="hot")
card("c_ind", "ind.jpg", "RIICO INDUSTRIAL AREA", "NEEM KA THANA KE PAAS", wt(5, "industrial") + .2, S(6) - .05, top=900, h=300)
shade("Neem Ka Thana", wt(5, "Ganeshwar") - .1, S(6), .25)
sfx("pop", wt(5, "Ganeshwar"), .3)

# ---------- 6 COACHING ----------
PP = TOWN["Piprali Road, Sikar"]; NR = TOWN["Nawalgarh Road, Sikar"]
tco = zoom(S(6) - .1, (wp(27.62, 75.15), 1300), 1.0)
J.append(f'tl.to("#night", {{opacity:.45, duration:.4}}, {S(6):.2f}); tl.to("#night", {{opacity:0, duration:.4}}, {S(7) - .2:.2f});')
mark(wp(*PP), S(6) + .3, S(7) - .1, "mk_pp"); lab("PIPRALI ROAD", wp(*PP), S(6) + .4, S(7) - .1, tco, dy=60, cls="tg hi")
mark(wp(*NR), S(6) + .6, S(7) - .1, "mk_nr"); lab("NAWALGARH ROAD", wp(*NR), S(6) + .7, S(7) - .1, tco, dy=-60, cls="tg hi")
H.append('<div class="stat one" id="cos"><div><b>~1 LAKH</b><span>COACHING STUDENTS</span></div></div>'); show("#cos", wt(6, "lakh") - .3, S(7) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35")
H.append('<div class="mp" id="edc">SIKAR = EDUCATION CITY</div>'); show("#edc", wt(6, "education") - .3, S(7) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
sfx("riser", S(6), .2)

# ---------- 7 STATE PROJECTS ----------
tpj = zoom(S(7) - .1, V_DIST, 1.0)
H.append('<div class="stat" id="pjs"><div><b>&#8377;<em id="pjc">0</em> CR</b><span>VIKAS PROJECTS</span></div><div><b id="pjn">0</b><span>PROJECTS</span></div></div>')
show("#pjs", wt(7, "1,277") - .3, S(8) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("pjc", 0, 1277, wt(7, "1,277"), .9); count("pjn", 0, 83, wt(7, "83"), .7)
H.append('<div class="mp" id="pjd">SIKAR &middot; CHURU &middot; JHUNJHUNU</div>'); show("#pjd", wt(7, "Sikar") - .1, S(8) - .1, "{opacity:0, y:-20}", "opacity:1, y:0, duration:.3")
J.append(f'tl.fromTo("#alw", {{fillOpacity:0}}, {{fillOpacity:.25, duration:.4, yoyo:true, repeat:3, immediateRender:false}}, {S(7):.2f});')
sfx("ping", wt(7, "1,277"), .25)

# ---------- 8 RATES + WHERE + INVESTMENT ----------
th = zoom(S(8) - .1, (wp(27.60, 75.14), 1900), 1.0)
CHC = wp(27.612, 75.145)
SVG.append(f'<ellipse id="cityhl" cx="{CHC[0]:.0f}" cy="{CHC[1]:.0f}" rx="{4.0*PXKM:.0f}" ry="{4.0*PXKM:.0f}" style="fill:#FFD400;fill-opacity:.22;stroke:#FFD400;stroke-width:6;stroke-dasharray:14 9;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 12px #FFD400);opacity:0"/>')
show("#cityhl", wt(8, "shehar") - .2, wt(8, "Log") + .2, "{opacity:0}", "opacity:1, duration:.35")
J.append(f'tl.fromTo("#cityhl", {{fillOpacity:.1}}, {{fillOpacity:.32, duration:.4, repeat:3, yoyo:true, immediateRender:false}}, {wt(8, "shehar"):.2f});')
lab("SIKAR SHEHAR", (CHC[0], CHC[1] - 4.8 * PXKM), wt(8, "shehar"), wt(8, "Log") + .2, th, dy=0, cls="big")
H.append('<div class="rate" id="rate"><small>SIKAR SHEHAR &middot; AVERAGE RATE</small><b>&#8377;<em id="rv">0</em></b><span>PER GAJ (SQ YARD) &middot; LAGBHAG</span></div>')
show("#rate", S(8) + .1, wt(8, "Log") + .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35, ease:"power3.out"'); count("rv", 0, 28000, wt(8, "28,000") - .7, .9); sfx("ping", wt(8, "28,000"), .25)
tinv = wt(8, "Investment") - .1
mark(wp(*PP), wt(8, "Piprali"), tinv, "mk_pp2"); lab("PIPRALI ROAD", wp(*PP), wt(8, "Piprali"), tinv, th, dy=58, cls="big pink")
mark(wp(*NR), wt(8, "Nawalgarh"), tinv, "mk_nr2"); lab("NAWALGARH ROAD", wp(*NR), wt(8, "Nawalgarh"), tinv, th, dy=-58, cls="big pink")
H.append('<div class="hl" id="hlist"><small>LOG YAHAN JA RAHE HAIN</small>'
         '<div class="r" id="h1"><b>PIPRALI ROAD</b><i id="y1">&rarr; HOSTEL &middot; KIRAYA</i></div>'
         '<div class="r" id="h2"><b>NAWALGARH ROAD</b><i id="y2">&rarr; HOSTEL &middot; KIRAYA</i></div>'
         '<div class="r" id="h3"><b>KHATU SHYAM JI</b><i id="y3">&rarr; HOTEL &middot; DHARAMSHALA</i></div></div>')
show("#hlist", wt(8, "Log") - .1, tinv, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.3')
for k_, w_ in (("h1", "Piprali"), ("h2", "Nawalgarh"), ("h3", "Khatu")):
    show("#" + k_, wt(8, w_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3, ease:"power3.out"'); sfx("click-soft", wt(8, w_), .2)
for y_, w_ in (("y1", "hostel"), ("y2", "hostel"), ("y3", "dharamshala")): show("#" + y_, wt(8, w_) - .1, None, "{opacity:0, x:20}", 'opacity:1, x:0, duration:.3')
H.append('<div class="why inv" id="inv"><b>INVESTMENT OPPORTUNITY</b><div class="r" id="iv0">&#10003; PIPRALI ROAD &middot; COACHING BELT</div><div class="r" id="iv1">&#10003; KHATU SHYAM JI &middot; RINGAS</div><div class="r" id="iv2">&#10003; EXPRESSWAY &middot; GANESHWAR</div><div class="warn">&#9888; KAGAZ JAANCH KE HI</div></div>')
show("#inv", tinv, S(9) - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("impact-bass-1", wt(8, "Investment"), .25)
for n_, kw_, nn_ in ((0, "Piprali", 2), (1, "Khatu", 2), (2, "expressway", 1)): show(f"#iv{n_}", wt(8, kw_, nn_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3')
INV = [('PIPRALI ROAD', PP, ("Piprali", 2), -62, -60), ('KHATU SHYAM JI', KH, ("Khatu", 2), 62, -40), ('RINGAS', RG, ("Ringas", 1), 62, 40), ('PALSANA &middot; EXPRESSWAY', (27.486, 75.378), ("expressway", 1), -62, 30), ('GANESHWAR', GW, ("Ganeshwar", 1), -62, 0)]
tiv = zoom(tinv, (wp(27.48, 75.45), 9500), 1.0)
for n_, (nm_, pp_, kw_, dy_, dx_) in enumerate(INV):
    tt_ = max(tiv, wt(8, *kw_))
    circ(wp(*pp_), tt_, S(9) - .1, None, "#3CE65A")
    q_ = wp(*pp_); w_ = cam_at(tiv + .1)[1]
    lab(nm_, (q_[0] + dx_ * w_ / 1080, q_[1]), tt_ + .15, S(9) - .1, tiv, dy=dy_, cls="gl"); sfx("pop", tt_, .2)
show("#inv .warn", wt(8, "kagaz") - .1, None, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3')
H.append('<div class="ind" id="ind3">Portal estimates (Housing.com, 2026) &middot; registry rate alag ho sakta hai</div>'); show("#ind3", S(8) + .1, S(9) - .1, "{opacity:0}", "opacity:1, duration:.3")

J.append(f'tl.to("#night", {{opacity:0, duration:.4}}, {S(8) - .2:.2f});')
H.append('<div id="teaser">&#9889; END MEIN: KAHAN INVEST KAREIN?</div>')
J.append(f'tl.set("#teaser", {{top:300, scale:.82}}, 0); tl.fromTo("#teaser", {{opacity:0, y:-12}}, {{opacity:1, y:0, duration:.4, immediateRender:false}}, {ta - .1:.2f}); tl.fromTo("#teaser", {{boxShadow:"0 0 0px rgba(60,230,90,0)"}}, {{boxShadow:"0 0 26px rgba(60,230,90,.9)", duration:.4, yoyo:true, repeat:3, ease:"sine.inOut", immediateRender:false}}, {ta + .2:.2f});')
J.append(f'tl.to("#teaser", {{opacity:0, duration:.35}}, {wt(1, "Churu") - .45:.2f});')
# ---------- hook: INVEST neon + preview of the investment spots ----------
tE = max(FDX + .3, wt(0, "end") - .05)
H.append('<div id="neon">INVEST</div>')
J.append(f'tl.to("#title", {{opacity:0, scale:.9, duration:.3}}, {tE - .05:.2f});')
J.append(f'tl.fromTo("#neon", {{opacity:0}}, {{opacity:1, duration:.06, yoyo:true, repeat:5, immediateRender:false}}, {tE:.2f}); tl.set("#neon", {{opacity:1}}, {tE + .4:.2f}); tl.fromTo("#neon", {{textShadow:"0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246"}}, {{textShadow:"0 0 18px #FF5A6A,0 0 50px #FF3246,0 0 110px #FF3246", duration:.45, yoyo:true, repeat:5, ease:"sine.inOut", immediateRender:false}}, {tE + .4:.2f}); tl.to("#neon", {{opacity:0, duration:.35}}, {ta - .3:.2f});')
sfx("impact-bass-1", tE, .4)
HV = (wp(27.48, 75.45), 9500); CAMS.insert(1, (round(tE + .1, 2), .7, HV[0], HV[1]))
for n_, (nm_, pp_, _, dy_, dx_) in enumerate(INV):
    tq = tE + .5 + n_ * .16
    circ(wp(*pp_), tq, ta - .1, HV[1] / 13, "#3CE65A")
    q_ = wp(*pp_); lab(nm_.replace(" &middot; ", " "), (q_[0] + dx_ * HV[1] / 1080, q_[1]), tq + .1, ta, tE + 1.0, dy=dy_, cls="gl"); sfx("pop", tq, .15)
