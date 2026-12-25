# ---------- 1 ROADS ----------
tc = zoom(S(1) - .1, (wp(24.55, 73.72), 17000), 1.2)
DEST = {"ne": ("JAIPUR / CHITTORGARH", TOWN["Chittorgarh"]), "s": ("AHMEDABAD", TOWN["Ahmedabad"]), "w": ("PINDWARA / MOUNT ABU", TOWN["Pindwara"]),
        "n": ("NATHDWARA", TOWN["Nathdwara"]), "se": ("SALUMBER", TOWN["Salumber"])}
GROUPS = [("ne", "NH48", lambda b: 40 < b < 110, wt(1, "Jaipur"), True),
          ("s", "NH48", lambda b: 160 < b < 225, wt(1, "Ahmedabad"), False),
          ("w", "NH27", lambda b: 245 < b < 340, wt(1, "Mount Abu"), False),
          ("n", "NH58", lambda b: b < 40 or b > 345, wt(1, "Nathdwara"), True),
          ("se", "SH32", lambda b: 125 < b < 195, wt(1, "Salumber"), False)]
for g, ref, sec, t0, nk in GROUPS:
    dn, dp = DEST[g]; rmax = min(km(dp, ALW) + 4, 96)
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
    if km(dp, ALW) > 92 and segs:
        far = max((q for _, pts in segs for q in pts if km(q, ALW) < 92), key=lambda q: km(q, ALW))
        bb = (math.degrees(math.atan2((dp[1] - ALW[1]) * KX, (dp[0] - ALW[0]) * 111)) + 360) % 360
        dn = dn + " " + ["&uarr;", "&nearr;", "&rarr;", "&searr;", "&darr;", "&swarr;", "&larr;", "&nwarr;"][int((bb + 22.5) // 45) % 8]; dp = far
    circ(wp(*dp), t0 + .1, S(2) + .2, 7 * PXKM)
    lab(dn, wp(*dp), t0 + .3, S(2) + .2, tc, dy=-80, cls="big")
    sfx("click-soft", t0, .18); sfx("pop", t0 + .5, .2)
shade("Mavli", wt(1, "Jaipur") - .1, wt(1, "Ahmedabad")); shade("Kherwara", wt(1, "Ahmedabad") - .1, wt(1, "Mount Abu")); shade("Gogunda", wt(1, "Mount Abu") - .1, wt(1, "Nathdwara"))
J.append(f'tl.to("#alw", {{opacity:.5, duration:.3}}, {S(1):.2f});')

# ---------- 2 RAIL ----------
US = TOWN["Udaipur City railway station"]
trl = zoom(S(2) - .1, (wp(24.45, 73.70), 15000), 1.0)
J.append(f'tl.to("#alw", {{opacity:1, duration:.3}}, {trl - .3:.2f});')
J.append(f'tl.set("#rail", {{opacity:1}}, {S(2):.2f}); tl.set("#rail .rw", {{strokeDashoffset:0}}, {S(2):.2f}); tl.fromTo("#rail .rw", {{stroke:"#fff", strokeWidth:3, opacity:.6}}, {{stroke:"#FF4D6D", strokeWidth:9, opacity:1, duration:.4, repeat:3, yoyo:true, immediateRender:false}}, {wt(2, "broad"):.2f}); tl.to("#rail", {{opacity:.5, duration:.3}}, {S(3) - .2:.2f});')
mark(wp(*US), S(2) + .1, S(3) - .1, "mk_us"); lab("&#128646; UDAIPUR CITY", wp(*US), S(2) + .2, S(3) - .1, trl, dy=-64, cls="big")
lab("BROAD GAUGE &darr; AHMEDABAD", wp(23.95, 73.62), wt(2, "Ahmedabad") - .1, S(3) - .1, trl, dy=0, cls="rl white")
H.append('<div class="mp" id="vbj">VANDE BHARAT &middot; UDAIPUR &harr; JAIPUR</div>'); show("#vbj", wt(2, "Vande") - .2, S(3) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
sfx("whoosh", wt(2, "broad"), .25)

# ---------- 3 AIRPORT + RING ROAD ----------
AP = TOWN["Maharana Pratap Airport"]
tap = zoom(S(3) - .1, (wp(24.60, 73.80), 2600), 1.1)
names(False, S(3) - .2)
mark(wp(*AP), wt(3, "airport"), S(4) - .1, "mk_ap"); lab("&#9992; DABOK AIRPORT", wp(*AP), wt(3, "airport"), S(4) - .1, tap, dy=-64, cls="big")
lab("NAYA BADA TERMINAL", wp(*AP), wt(3, "terminal") - .1, S(4) - .1, tap, dy=60, cls="hot")
H.append('<div class="mp" id="rrp">NAYA RING ROAD &middot; PRASTAVIT</div>'); show("#rrp", wt(3, "ring") - .2, S(4) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
H.append('<div class="ind" id="indap">Terminal: AAI, target Sept 2026 &middot; ring road: DPR stage</div>'); show("#indap", tap, S(4) - .1, "{opacity:0}", "opacity:1, duration:.3")
sfx("whoosh", tap, .25)

# ---------- 4 TOURISM ----------
CP = TOWN["City Palace, Udaipur"]; LP = TOWN["Lake Pichola"]; FS = TOWN["Fateh Sagar Lake"]
ttr = zoom(S(4) - .1, (wp(24.585, 73.68), 1100), 1.0)
mark(wp(*LP), S(4) + .2, S(6) - .1, "mk_lp"); lab("LAKE PICHOLA", wp(*LP), S(4) + .3, S(6) - .1, ttr, dy=64, cls="big")
mark(wp(*CP), S(4) + .5, S(6) - .1, "mk_cp"); lab("CITY PALACE", wp(*CP), S(4) + .6, S(6) - .1, ttr, dy=-64, cls="big")
mark(wp(*FS), S(4) + .8, S(6) - .1, "mk_fs"); lab("FATEH SAGAR", wp(*FS), S(4) + .9, S(6) - .1, ttr, dy=-64, cls="big")
H.append('<div class="stat" id="tus"><div><b>~20 LAKH</b><span>DESI TOURIST &middot; 2025</span></div><div><b>1.6 LAKH</b><span>VIDESHI</span></div></div>')
show("#tus", wt(4, "20") - .3, S(5) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); sfx("ping", wt(4, "20"), .25)
H.append('<div class="ind" id="indtu">Rajasthan Tourism Dept data via Udaipur Times</div>'); show("#indtu", S(4) + .1, S(5) - .1, "{opacity:0}", "opacity:1, duration:.3")

# ---------- 5 WEDDINGS ----------
H.append('<div class="mp" id="dwd">DESTINATION WEDDINGS</div>'); show("#dwd", wt(5, "weddings") - .5, S(6) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
H.append('<div class="stat one" id="hrd"><div><b>HOTEL + RESORT</b><span>DEMAND LAGATAR BADH RAHI</span></div></div>'); show("#hrd", wt(5, "hotel") - .2, S(6) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35")
sfx("sparkle", wt(5, "weddings"), .25)

# ---------- 6 INDUSTRY ----------
KD = TOWN["Kaladwas"]; MD = TOWN["Madri, Udaipur"]; DB = TOWN["Debari"]
tin = zoom(S(6) - .1, (wp(24.57, 73.76), 1500), 1.0)
mark(wp(*DB), wt(6, "Zinc"), S(7) - .1, "mk_db"); lab("HINDUSTAN ZINC &middot; DEBARI", wp(*DB), wt(6, "Zinc"), S(7) - .1, tin, dy=-64, cls="big")
mark(wp(*MD), wt(6, "Madri"), S(7) - .1, "mk_md"); lab("MADRI &middot; RIICO", wp(*MD), wt(6, "Madri"), S(7) - .1, tin, dy=64, cls="big")
mark(wp(*KD), wt(6, "Kaladwas"), S(7) - .1, "mk_kd"); lab("KALADWAS &middot; RIICO", wp(*KD), wt(6, "Kaladwas"), S(7) - .1, tin, dy=-64, cls="big")
sfx("pop", wt(6, "Zinc"), .3); sfx("pop", wt(6, "Madri"), .3)

# ---------- 7 UDA 206 GAON ----------
t9 = zoom(S(7) - .1, (wp(24.59, 73.72), 3600), 1.1)
J.append(f'tl.to("#night", {{opacity:.72, duration:.6}}, {S(7) - .1:.2f}); tl.to("#alw", {{opacity:0, duration:.3}}, {S(7):.2f}); tl.to("#rail", {{opacity:0, duration:.3}}, {S(7):.2f});')
VIL = json.load(open("vil.json"))["elements"]
cand = sorted([(e["lat"], e["lon"]) for e in VIL if km((e["lat"], e["lon"]), ALW) > 4], key=lambda q: km(q, ALW))[:206]
SVG.append('<defs><radialGradient id="cgl"><stop offset="0" stop-color="#FFD36B" stop-opacity=".75"/><stop offset=".6" stop-color="#FF9A3C" stop-opacity=".35"/><stop offset="1" stop-color="#FF9A3C" stop-opacity="0"/></radialGradient></defs>')
SVG.append(f'<circle id="cg" cx="{CW[0]:.0f}" cy="{CW[1]:.0f}" r="{5 * PXKM:.0f}" style="fill:url(#cgl);opacity:0"/>')
SVG.append('<g id="vg">' + "".join(f'<path class="vl" pathLength="1" d="M{wp(*q)[0]:.0f} {wp(*q)[1]:.0f} L{CW[0]:.0f} {CW[1]:.0f}" style="fill:none;stroke:#FFD36B;stroke-width:2;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;opacity:0"/><circle class="vd" cx="{wp(*q)[0]:.0f}" cy="{wp(*q)[1]:.0f}" r="8" style="fill:#FFE9A8;opacity:0;filter:drop-shadow(0 0 10px #FFC42E) drop-shadow(0 0 3px #fff)"/>' for q in cand) + '</g>')
RMX = max(km(q, ALW) for q in cand)
SVG.append(f'<circle id="mpb" cx="{CW[0]:.0f}" cy="{CW[1]:.0f}" r="{4 * PXKM:.0f}" style="fill:none;stroke:{CYAN};stroke-width:5;stroke-dasharray:14 10;vector-effect:non-scaling-stroke;opacity:0;filter:drop-shadow(0 0 8px {CYAN})"/>')
t86 = wt(7, "206") - .3
J.append(f'tl.fromTo("#cg", {{opacity:0}}, {{opacity:1, duration:.5, immediateRender:false}}, {t9 - .3:.2f});')
J.append(f'document.querySelectorAll("#vg .vd").forEach((e,i)=>{{ tl.fromTo(e, {{opacity:0}}, {{opacity:1, duration:.12, immediateRender:false}}, {t86:.2f} + i*.008); }});')
J.append(f'document.querySelectorAll("#vg .vl").forEach((e,i)=>{{ if(i%12) return; tl.fromTo(e, {{strokeDashoffset:1, opacity:0}}, {{strokeDashoffset:0, opacity:.55, duration:.6, ease:"power2.inOut", immediateRender:false}}, {t86 + .5:.2f} + i*.006); }});')
J.append(f'tl.fromTo("#vg .vd", {{opacity:1}}, {{opacity:.45, duration:.35, yoyo:true, repeat:5, stagger:{{each:.003, from:"random"}}, ease:"sine.inOut", immediateRender:false}}, {t86 + 1.9:.2f});')
J.append(f'tl.to("#cg", {{attr:{{r:{RMX * PXKM:.0f}}}, duration:2.2, ease:"power2.out"}}, {t86 + .6:.2f});')
J.append(f'tl.fromTo("#mpb", {{opacity:0, attr:{{r:{4 * PXKM:.0f}}}}}, {{opacity:1, attr:{{r:{(RMX + .8) * PXKM:.0f}}}, duration:2.0, ease:"power2.out", immediateRender:false}}, {t86 + .9:.2f});')
H.append('<div class="stat one" id="g86"><div><b id="gn">0</b><span>GAON &middot; UDA KE DAAYRE MEIN</span></div></div>'); show("#g86", t86, S(8) + .3, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("gn", 0, 206, t86 + .05, 1.6)
H.append('<div class="ind" id="ind9">Illustrative &middot; gaon ki list official nahi</div>'); show("#ind9", t86, S(8) + .3, "{opacity:0}", "opacity:1, duration:.3")
sfx("riser", t86 - .2, .25); sfx("sparkle", wt(7, "gaon"), .3)

# ---------- 8 RATES + WHERE + INVESTMENT ----------
th = zoom(S(8) - .1, (wp(24.59, 73.71), 1500), 1.0)
CHC = wp(24.588, 73.700)
SVG.append(f'<ellipse id="cityhl" cx="{CHC[0]:.0f}" cy="{CHC[1]:.0f}" rx="{4.6*PXKM:.0f}" ry="{5.0*PXKM:.0f}" style="fill:#FFD400;fill-opacity:.22;stroke:#FFD400;stroke-width:6;stroke-dasharray:14 9;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 12px #FFD400);opacity:0"/>')
show("#cityhl", wt(8, "shehar") - .2, wt(8, "Log") + .2, "{opacity:0}", "opacity:1, duration:.35")
J.append(f'tl.fromTo("#cityhl", {{fillOpacity:.1}}, {{fillOpacity:.32, duration:.4, repeat:3, yoyo:true, immediateRender:false}}, {wt(8, "shehar"):.2f});')
lab("UDAIPUR SHEHAR", (CHC[0], CHC[1] - 5.8 * PXKM), wt(8, "shehar"), wt(8, "Log") + .2, th, dy=0, cls="big")
H.append('<div class="rate" id="rate"><small>UDAIPUR SHEHAR &middot; AVERAGE RATE</small><b>&#8377;<em id="rv">0</em></b><span>PER GAJ (SQ YARD) &middot; LAGBHAG</span></div>')
show("#rate", S(8) + .1, wt(8, "Log") + .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35, ease:"power3.out"'); count("rv", 0, 36000, wt(8, "36,000") - .7, .9); sfx("ping", wt(8, "36,000"), .25)
BW = TOWN["Bhuwana, Udaipur"]; HM = TOWN["Hiran Magri, Udaipur"]; SP = TOWN["Sobhagpura, Udaipur"]
tinv = wt(8, "Investment") - .1
mark(wp(*BW), wt(8, "Bhuwana"), tinv, "mk_bw"); lab("BHUWANA", wp(*BW), wt(8, "Bhuwana"), tinv, th, dy=-58, cls="big pink")
mark(wp(*HM), wt(8, "Hiran"), tinv, "mk_hm"); lab("HIRAN MAGRI", wp(*HM), wt(8, "Hiran"), tinv, th, dy=58, cls="big pink")
mark(wp(*SP), wt(8, "Shobhagpura"), tinv, "mk_sp"); lab("SHOBHAGPURA", (wp(*SP)[0] + 160 * 1500 / 1080, wp(*SP)[1]), wt(8, "Shobhagpura"), tinv, th, dy=0, cls="big")
H.append('<div class="hl" id="hlist"><small>LOG YAHAN JA RAHE HAIN</small>'
         '<div class="r" id="h1"><b>BHUWANA</b><i id="y1">&uarr; ~28% / SAAL</i></div>'
         '<div class="r" id="h2"><b>HIRAN MAGRI</b><i id="y2">&uarr; ~23% / SAAL</i></div>'
         '<div class="r" id="h3"><b>SHOBHAGPURA</b><i id="y3">&rarr; PREMIUM</i></div></div>')
show("#hlist", wt(8, "Log") - .1, tinv, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.3')
for k_, w_ in (("h1", "Bhuwana"), ("h2", "Hiran"), ("h3", "Shobhagpura")):
    show("#" + k_, wt(8, w_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3, ease:"power3.out"'); sfx("click-soft", wt(8, w_), .2)
for y_, w_ in (("y1", "percent"), ("y2", "percent"), ("y3", "premium")): show("#" + y_, wt(8, w_) - .1, None, "{opacity:0, x:20}", 'opacity:1, x:0, duration:.3')
H.append('<div class="why inv" id="inv"><b>INVESTMENT OPPORTUNITY</b><div class="r" id="iv0">&#10003; BHUWANA &middot; HIRAN MAGRI</div><div class="r" id="iv1">&#10003; AIRPORT ROAD</div><div class="r" id="iv2">&#10003; INDUSTRIAL AREAS KE PAAS</div><div class="warn">&#9888; KAGAZ JAANCH KE HI</div></div>')
show("#inv", tinv, S(9) - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("impact-bass-1", wt(8, "Investment"), .25)
for n_, kw_, nn_ in ((0, "Bhuwana", 2), (1, "airport", 1), (2, "industrial", 1)): show(f"#iv{n_}", wt(8, kw_, nn_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3')
INV = [('BHUWANA', BW, ("Bhuwana", 2), -62, -40), ('HIRAN MAGRI', HM, ("Hiran", 2), 62, -40), ('AIRPORT ROAD', (24.605, 73.84), ("airport", 1), -62, 0), ('KALADWAS &middot; MADRI', KD, ("industrial", 1), 62, 60)]
tiv = zoom(tinv, (wp(24.60, 73.77), 3000), 1.0)
for n_, (nm_, pp_, kw_, dy_, dx_) in enumerate(INV):
    tt_ = max(tiv, wt(8, *kw_))
    circ(wp(*pp_), tt_, S(9) - .1, None, "#3CE65A")
    q_ = wp(*pp_); w_ = cam_at(tiv + .1)[1]
    lab(nm_, (q_[0] + dx_ * w_ / 1080, q_[1]), tt_ + .15, S(9) - .1, tiv, dy=dy_, cls="gl"); sfx("pop", tt_, .2)
show("#inv .warn", wt(8, "kagaz") - .1, None, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3')
H.append('<div class="ind" id="ind3">Portal estimates (99acres, 2026) &middot; registry rate alag ho sakta hai</div>'); show("#ind3", S(8) + .1, S(9) - .1, "{opacity:0}", "opacity:1, duration:.3")

J.append(f'tl.to(["#cg", "#vg", "#mpb"], {{opacity:0, duration:.35}}, {S(8) - .2:.2f}); tl.set(["#cg", "#vg", "#mpb"], {{visibility:"hidden"}}, {S(8) + .2:.2f});')
J.append(f'tl.to("#night", {{opacity:0, duration:.4}}, {S(8) - .2:.2f});')
H.append('<div id="teaser">&#9889; END MEIN: KAHAN INVEST KAREIN?</div>')
J.append(f'tl.set("#teaser", {{top:300, scale:.82}}, 0); tl.fromTo("#teaser", {{opacity:0, y:-12}}, {{opacity:1, y:0, duration:.4, immediateRender:false}}, {ta - .1:.2f}); tl.fromTo("#teaser", {{boxShadow:"0 0 0px rgba(60,230,90,0)"}}, {{boxShadow:"0 0 26px rgba(60,230,90,.9)", duration:.4, yoyo:true, repeat:3, ease:"sine.inOut", immediateRender:false}}, {ta + .2:.2f});')
J.append(f'tl.to("#teaser", {{opacity:0, duration:.35}}, {wt(1, "Ahmedabad") - .45:.2f});')
# ---------- hook: INVEST neon + preview of the investment spots ----------
tE = max(FDX + .3, wt(0, "end") - .05)
H.append('<div id="neon">INVEST</div>')
J.append(f'tl.to("#title", {{opacity:0, scale:.9, duration:.3}}, {tE - .05:.2f});')
J.append(f'tl.fromTo("#neon", {{opacity:0}}, {{opacity:1, duration:.06, yoyo:true, repeat:5, immediateRender:false}}, {tE:.2f}); tl.set("#neon", {{opacity:1}}, {tE + .4:.2f}); tl.fromTo("#neon", {{textShadow:"0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246"}}, {{textShadow:"0 0 18px #FF5A6A,0 0 50px #FF3246,0 0 110px #FF3246", duration:.45, yoyo:true, repeat:5, ease:"sine.inOut", immediateRender:false}}, {tE + .4:.2f}); tl.to("#neon", {{opacity:0, duration:.35}}, {ta - .3:.2f});')
sfx("impact-bass-1", tE, .4)
HV = (wp(24.60, 73.77), 3000); CAMS.insert(1, (round(tE + .1, 2), .7, HV[0], HV[1]))
for n_, (nm_, pp_, _, dy_, dx_) in enumerate(INV):
    tq = tE + .5 + n_ * .18
    circ(wp(*pp_), tq, ta - .1, HV[1] / 13, "#3CE65A")
    q_ = wp(*pp_); lab(nm_.replace(" &middot; ", " "), (q_[0] + dx_ * HV[1] / 1080, q_[1]), tq + .1, ta, tE + 1.0, dy=dy_, cls="gl"); sfx("pop", tq, .15)
