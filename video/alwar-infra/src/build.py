"""Alwar real estate / infra reel — satellite map tour. Text preview until rec/phrases.json exists."""
import json, math, os
P = "proj"
LINES = [
    "Chaliye, Alwar ka real estate samajhte hain, aur end mein bataunga kahan invest karna sahi rahega.",
    "Alwar se highways Delhi-Gurugram, Sariska hote hue Jaipur, Tijara-Bhiwadi, Rajgarh, Behror aur Bharatpur tak jaate hain.",
    "Delhi-Mumbai Expressway Alwar zile se guzarta hai, aur Pinan par iska interchange hai.",
    "Delhi se Alwar Namo Bharat rapid rail approved hai, 164 km, 22 station, lekin Alwar tak teesre phase mein.",
    "Sariska mein ab 58 tiger, aur 100 hectare ka naya biological park aa raha hai.",
    "RIICO ka Rundh Sonkhari demand mein doosre number par, aur Matsya Industrial Area 1,800 acre ka.",
    "Shehar mein 32 crore ka night tourism route, 10 crore ka planetarium aur 60 crore ka naya bus stand ban raha hai.",
    "Master Plan 2051 mein 86 gaon ko shehar mein jodne ka prastav hai.",
    "Alwar shehar mein average rate lagbhag 32,000 rupaye per gaj hai. Log Tijara Road aur Telco Circle ki taraf ja rahe hain, kyunki ye Delhi aur Bhiwadi wali side hai. Alwar Bypass ki taraf, kyunki wahan se highway seedha milta hai. Aur Shalimar Nagar mein UIT ke plots aa rahe hain. Investment ke liye Pinan aur Baroda Meo ke expressway exits, aur MIA aur Rundh Sonkhari jaise industrial areas ke paas dekhiye, lekin kagaz jaanch ke hi.",
    "Comment karke bataiye, aur share karo.",
]
VOICE = os.path.exists("rec/phrases.json")
if VOICE: PH = json.load(open("rec/phrases.json"))
else:
    PH = []; t = .2
    for n_, l in enumerate(LINES):
        d = len(l) / 15 + .2; PH.append({"s": round(t, 2), "e": round(t + d, 2), "t": l}); t += d + .25
def S(k): return PH[k]["s"]
def E(k): return PH[k]["e"]
def tchar(k, ci):
    ph = PH[k]; parts = ph.get("parts") or [ph]
    # map char index of the whole line onto parts (each part holds its own text)
    pos = 0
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
END = round(E(9) + 3.6, 2)

def wp(lat, lon):
    n = 2 ** 13
    return (((lon + 180) / 360 * n) - 5791) * 256, (((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n) - 3466) * 256
PXKM = 256 * 2 ** 13 / 40075 / math.cos(math.radians(27.5))
def km(a, b): return math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * 98.6)
SVG, H, J, SFX = [], [], [], []
def sfx(n, t, v=.3): SFX.append(f'<audio id="sx{len(SFX)}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.2f}" data-duration="2" data-track-index="{20 + len(SFX)}" data-volume="{v}"></audio>')
def pd(pts, close=False): return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + (" Z" if close else "")
BLUE, GOLD, CYAN = "#2F8CFF", "#FFC42E", "#3FE0FF"
TM = json.load(open("tiles_meta.json")); TOWN = json.load(open("towns.json"))
ALW = (27.553, 76.634); CW = wp(*ALW)

# ---------- base layers ----------
SVG.append('<rect x="-900000" y="-900000" width="2000000" height="2000000" fill="#05070b"/>')
SVG.append('<g id="base">')
SVG.append('<image href="assets/img/bm4.jpg" x="-302848" y="-363008" width="786432" height="786432" preserveAspectRatio="none"/>')
r = TM["raj"]
SVG.append(f'<image href="assets/img/raj8.jpg" x="{r["x"]}" y="{r["y"]}" width="{r["w"]}" height="{r["h"]}" preserveAspectRatio="none"/>')
SVG.append(f'<image href="assets/img/t_raj8.jpg" x="{r["x"]}" y="{r["y"]}" width="{r["w"]}" height="{r["h"]}" preserveAspectRatio="none" style="mix-blend-mode:multiply;opacity:.7"/>')
for k, f in (("ncr", "ncr9"), ("dist", "dist11"), ("city", "city13")):
    m = TM[k]; SVG.append(f'<image href="assets/img/{f}.jpg" x="{m["x"]}" y="{m["y"]}" width="{m["w"]}" height="{m["h"]}" preserveAspectRatio="none"/>')
SVG.append('</g>')
DG = {f["properties"]["district"]: f for f in json.load(open("data/rajasthan_districts.geojson"))["features"]}
def gpath(g):
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return " ".join(pd([wp(la, lo) for lo, la in poly[0]], True) for poly in polys)
AD = gpath(DG["Alwar"]["geometry"])
RAJ = " ".join(pd([wp(la, lo) for lo, la in rr], True) for rr in json.load(open("data/states.json"))["Rajasthan"])
SVG.append(f'<path id="dimraj" d="M-900000 -900000 H1100000 V1100000 H-900000 Z {RAJ}" fill="#000" fill-opacity=".5" fill-rule="evenodd"/>')
SVG.append(f'<path id="rajl" d="{RAJ}" style="fill:none;stroke:{GOLD};stroke-width:3;vector-effect:non-scaling-stroke;opacity:.8"/>')
SVG.append(f'<path id="dimal" d="M-900000 -900000 H1100000 V1100000 H-900000 Z {AD}" fill="#02040a" fill-opacity=".62" fill-rule="evenodd" style="opacity:0"/>')
SVG.append(f'<path id="night" d="M-900000 -900000 H1100000 V1100000 H-900000 Z" fill="#020615" style="opacity:0"/>')
SVG.append(f'<path id="alw" d="{AD}" style="fill:{BLUE};fill-opacity:0;stroke:{CYAN};stroke-width:5;stroke-linejoin:round;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 10px {CYAN});opacity:0"/>')
SVG.append('<rect id="dk" x="-900000" y="-900000" width="2000000" height="2000000" style="fill:#07080c;opacity:0"/>')
SVG.append(f'<path id="rdf" d="{AD}" style="fill:#FF3246;fill-opacity:0;stroke:none"/>')
SVG.append(f'<path id="rdg" d="{AD}" style="fill:none;stroke:#FF3246;stroke-width:14;stroke-opacity:.35;stroke-linejoin:round;vector-effect:non-scaling-stroke;opacity:0;filter:blur(4px)"/>')
SVG.append(f'<path id="rdb" d="{AD}" pathLength="1" style="fill:none;stroke:#FF3246;stroke-width:5;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px #FF3246)"/>')
TEH = json.load(open("tehsils.json")); TNAME = {"Lachhmangarh": "LAXMANGARH"}
SVG.append('<g id="teh">')
for nm, v in TEH.items():
    d_ = " ".join(pd([wp(*q) for q in rr], True) for rr in v["rings"])
    SVG.append(f'<path class="th" id="th_{nm}" d="{d_}" style="fill:#FFD400;fill-opacity:0;stroke:#fff;stroke-width:2;stroke-dasharray:6 5;stroke-opacity:.55;vector-effect:non-scaling-stroke"/>')
SVG.append('</g>')
RAIL = json.load(open("rail.json"))["elements"]
SVG.append('<g id="rail" style="opacity:0">' + "".join(f'<path class="rw" pathLength="1" d="{pd([wp(p_["lat"], p_["lon"]) for p_ in w["geometry"]])}" style="fill:none;stroke:#fff;stroke-width:5;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 5px #fff)"/>' for w in RAIL) + '</g>')
SVG.append('<g id="tnames" style="opacity:0">' + "".join(f'<text class="tnm" x="{wp(*v["c"])[0]:.0f}" y="{wp(*v["c"])[1]:.0f}" text-anchor="middle" style="font:900 190px Mont;fill:#fff;stroke:#06101c;stroke-width:46px;paint-order:stroke fill;letter-spacing:10px;opacity:0">{TNAME.get(nm, nm.upper())}</text>' for nm, v in TEH.items()) + '</g>')

# ---------- camera (van Wijk smooth zoom-pan) ----------
V_SPACE = (wp(24.5, 76.0), 420000); V_RAJ = (wp(26.4, 74.2), 62000)
V_DIST = (wp(27.45, 76.62), 9600); V_CITY = (wp(27.53, 76.63), 5200)
INIT = (wp(27.62, 76.66), 10500); CAMS = [(0, 0, INIT[0], INIT[1])]
def vwS(c0, w0, c1, w1, rho=1.3):
    d1 = math.hypot(c1[0] - c0[0], c1[1] - c0[1])
    if d1 < 1e-3: return abs(math.log(w1 / w0)) / rho
    b0 = (w1 * w1 - w0 * w0 + rho ** 4 * d1 * d1) / (2 * w0 * rho ** 2 * d1); b1 = (w1 * w1 - w0 * w0 - rho ** 4 * d1 * d1) / (2 * w1 * rho ** 2 * d1)
    r0 = math.log(math.sqrt(b0 * b0 + 1) - b0); r1 = math.log(math.sqrt(b1 * b1 + 1) - b1); return abs(r1 - r0) / rho
def zoom(t, v, d=None):
    t0p, dp, c0, w0 = CAMS[-1]; t = max(t, t0p + dp)
    if d is None: d = min(1.7, max(1.05, .7 + .25 * vwS(c0, w0, v[0], v[1])))
    CAMS.append((t, d, v[0], v[1])); return t + d
def cam_at(t):
    c, w = CAMS[0][2], CAMS[0][3]
    for t0, d, c1, w1 in CAMS:
        if t0 + d <= t + 1e-6: c, w = c1, w1
    return c, w
def scr(p, t):
    c, w = cam_at(t); h = w * 1920 / 1080
    return ((p[0] - (c[0] - w / 2)) / w * 1080, (p[1] - (c[1] - h / 2)) / h * 1920)
def cam_js():
    kf = ",".join(f"[{t:.3f},{d:.3f},{c[0]:.1f},{c[1]:.1f},{w:.1f}]" for t, d, c, w in CAMS[1:])
    return ('const VB = document.getElementById("world");'
     'function setW(w){ document.querySelectorAll(".dot").forEach(e=>e.setAttribute("r", w/130)); document.querySelectorAll(".vd").forEach(e=>e.setAttribute("r", w/260)); }'
     'function vw(p0,p1){ const rho=1.3, ux0=p0[0], uy0=p0[1], w0=p0[2], w1=p1[2], dx=p1[0]-ux0, dy=p1[1]-uy0, d2=dx*dx+dy*dy;'
     ' if(d2<1e-6){ const S=Math.log(w1/w0); return u=>[ux0, uy0, w0*Math.exp(u*S)]; }'
     ' const d1=Math.sqrt(d2), b0=(w1*w1-w0*w0+rho**4*d2)/(2*w0*rho*rho*d1), b1=(w1*w1-w0*w0-rho**4*d2)/(2*w1*rho*rho*d1), r0=Math.log(Math.sqrt(b0*b0+1)-b0), r1=Math.log(Math.sqrt(b1*b1+1)-b1), S=(r1-r0)/rho;'
     ' return u=>{ const s=u*S, c0=Math.cosh(r0), q=w0/(rho*rho*d1)*(c0*Math.tanh(rho*s+r0)-Math.sinh(r0)); return [ux0+q*dx, uy0+q*dy, w0*c0/Math.cosh(rho*s+r0)]; }; }'
     f'const INIT=[{INIT[0][0]:.1f},{INIT[0][1]:.1f},{INIT[1]:.1f}]; const KF=[{kf}]; const SEG=[]; {{ let cur=INIT; KF.forEach(k=>{{ const e=[k[2],k[3],k[4]]; SEG.push({{t0:k[0], d:k[1], f:vw(cur,e), e:e}}); cur=e; }}); }}'
     'function camAt(t){ let st=INIT; for(const s of SEG){ if(t<s.t0) break; if(t<s.t0+s.d){ const u=(t-s.t0)/s.d, e=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2; return s.f(e);} st=s.e; } return st; }'
     f'const CO={{t:0}}; tl.to(CO, {{t:{END}, duration:{END}, ease:"none", onUpdate:()=>{{ const c=camAt(CO.t), w=c[2], h=w*1920/1080; VB.setAttribute("viewBox", (c[0]-w/2)+" "+(c[1]-h/2)+" "+w+" "+h); setW(w); }}}}, 0);')

# ---------- helpers ----------
def show(sel, t, until=None, f="{opacity:0, scale:.7}", to="opacity:1, scale:1, duration:.3, ease:\"back.out(2)\""):
    J.append(f'tl.fromTo("{sel}", {f}, {{{to}, immediateRender:false}}, {t:.2f});')
    if until is not None: J.append(f'tl.to("{sel}", {{opacity:0, duration:.35, ease:"power1.inOut"}}, {until - .35:.2f});')
NL = [0]
def lab(text, p, t, until, at, dy=-44, cls="tg"):
    i = f"lb{NL[0]}"; NL[0] += 1
    x, y = scr(p, at); x = min(max(x, 30 + len(text) * 9), 1050 - len(text) * 9)
    H.append(f'<div class="ml {cls}" id="{i}" style="left:{x:.0f}px;top:{y + dy:.0f}px">{text}</div>'); show("#" + i, t, until); return i
def draw(sel, t, d=.8, ease="power2.inOut"):
    J.append(f'tl.fromTo("{sel}", {{strokeDashoffset:1, opacity:1}}, {{strokeDashoffset:0, opacity:1, duration:{d}, ease:"{ease}", immediateRender:false}}, {t:.2f});')
def hide(sel, t, d=.3): J.append(f'tl.to("{sel}", {{opacity:0, duration:{d}}}, {t:.2f});')
def count(i, a, b, t, d=.8, fmt=""):
    J.append(f'(function(){{ const e=document.getElementById("{i}"), o={{v:{a}}}; tl.fromTo(o, {{v:{a}}}, {{v:{b}, duration:{d}, ease:"power2.out", immediateRender:false, onUpdate:()=>{{ e.textContent = Math.round(o.v).toLocaleString("en-IN"){fmt}; }}}}, {t:.2f}); }})();')
def card(i, img, title, sub, t, until, top=1000, tag="Representative photo", h=420):
    H.append(f'<div class="pc" id="{i}" style="top:{top}px"><div class="im" style="height:{h}px;background-image:url(assets/img/{img})"></div><b>{title}</b><span>{sub}</span><i>{tag}</i></div>')
    show("#" + i, t, until, "{opacity:0, y:60, scale:.9}", 'opacity:1, y:0, scale:1, duration:.4, ease:"power3.out"'); sfx("whoosh", t, .2)
NC = [0]
def circ(p, t, until, r=None, col="#FFD400"):
    i = f"ci{NC[0]}"; NC[0] += 1
    c, w = cam_at(t + 1.2); r = r or w / 13
    x, y = p
    SVG.append(f'<circle id="{i}" pathLength="1" cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" transform="rotate(-90 {x:.0f} {y:.0f})" style="fill:none;stroke:{col};stroke-width:9;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 10px {col});opacity:0"/>')
    J.append(f'tl.fromTo("#{i}", {{strokeDashoffset:1, opacity:1}}, {{strokeDashoffset:0, opacity:1, duration:.55, ease:"power2.out", immediateRender:false}}, {t:.2f}); tl.to("#{i}", {{opacity:0, duration:.4}}, {until - .4:.2f});')
def mark(p, t, until, k):
    x, y = p
    circ(p, t, until)
    SVG.append(f'<g id="{k}" style="opacity:0"><circle class="dot" cx="{x:.0f}" cy="{y:.0f}" r="20" style="fill:#fff;stroke:{CYAN};stroke-width:4;vector-effect:non-scaling-stroke"/>'
               + "".join(f'<circle class="wv_{k}" cx="{x:.0f}" cy="{y:.0f}" r="1" style="fill:none;stroke:{CYAN};stroke-width:3;vector-effect:non-scaling-stroke;opacity:0"/>' for _ in range(3)) + '</g>')
    J.append(f'tl.fromTo("#{k}", {{opacity:0}}, {{opacity:1, duration:.2, immediateRender:false}}, {t:.2f}); tl.to("#{k}", {{opacity:0, duration:.2}}, {until - .2:.2f});')
    c, w = cam_at(t + 1.5)
    J.append(f'document.querySelectorAll(".wv_{k}").forEach((e,i)=>{{ tl.fromTo(e, {{attr:{{r:0}}, opacity:.9}}, {{attr:{{r:{w / 14:.0f}}}, opacity:0, duration:1.4, ease:"power1.out", repeat:{max(0, int((until - t) / 1.4) - 1)}, immediateRender:false}}, {t:.2f} + i*.45); }});')

# ---------- 0 HOOK: red neon outline ----------
FDX = float(open("rec/face_dur.txt").read()) if os.path.exists("rec/face_dur.txt") else 0
ta = round(max(S(1) - .2, FDX + 1.0), 2)
J.append(f'tl.set("#dimal", {{opacity:1}}, 0); tl.set("#rajl", {{opacity:0}}, 0); tl.set("#alw", {{opacity:0}}, 0); tl.to("#alw", {{opacity:1, duration:.4}}, {ta - .2:.2f});')
H.append('<div id="title"><span>ALWAR</span><b>REAL ESTATE</b></div><div id="grit"></div>')
J.append('tl.set("#teh", {opacity:0}, 0); tl.to("#teh", {opacity:1, duration:.4}, %s);' % (ta - .2))
J.append('tl.set("#cred", {opacity:0}, 0); tl.to("#cred", {opacity:1, duration:.3}, %s);' % ta)
J.append('tl.set("#dk", {opacity:.86}, 0); tl.set("#grit", {opacity:1}, 0); tl.fromTo("#rdb", {strokeDashoffset:1}, {strokeDashoffset:0, duration:1.2, ease:"power2.inOut"}, %.2f); tl.fromTo("#rdf", {fillOpacity:0}, {fillOpacity:.14, duration:.5}, %.2f); tl.fromTo("#rdg", {opacity:0}, {opacity:1, duration:.4}, %.2f);' % (max(0, FDX - .15), FDX + .8, FDX + .8))
J.append(f'tl.fromTo("#title span", {{opacity:0, scale:2}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {FDX + .02:.2f}); tl.fromTo("#title b", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3}}, {FDX + .25:.2f});')
J.append(f'tl.to("#title", {{opacity:0, duration:.25}}, {ta - .25:.2f}); tl.to(["#dk", "#grit"], {{opacity:0, duration:.4}}, {ta - .2:.2f}); tl.to(["#rdb", "#rdg", "#rdf"], {{opacity:0, duration:.4}}, {ta:.2f});')
sfx("impact-bass-1", FDX + .02, .45); sfx("whoosh", max(0, FDX - .05), .3)
J.append(f'tl.set("#tnames", {{opacity:1}}, {ta - .3:.2f});')
J.append(f'document.querySelectorAll(".tnm").forEach((e,i)=>{{ tl.fromTo(e, {{opacity:0}}, {{opacity:1, duration:.25, immediateRender:false}}, {ta - .3:.2f} + i*.12); }});')
J.append(f'tl.fromTo(".th", {{fillOpacity:0}}, {{fillOpacity:.18, duration:.2, yoyo:true, repeat:1, stagger:.12, immediateRender:false}}, {ta - .3:.2f});')
tr_ = ta + .3
J.append(f'tl.set("#rail", {{opacity:1}}, {tr_:.2f}); tl.fromTo("#rail .rw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.9, ease:"power1.inOut", immediateRender:false}}, {tr_:.2f}); tl.to("#rail .rw", {{strokeWidth:3, opacity:.6, duration:.4}}, {wt(1, "Delhi-Gurugram") - .2:.2f});')
J.append(f'tl.to(".tnm", {{opacity:.55, duration:.3}}, {wt(1, "Delhi-Gurugram") - .2:.2f});')
def shade(nm, t, until, op=.42):
    J.append(f'tl.fromTo("#th_{nm}", {{fillOpacity:0}}, {{fillOpacity:{op}, duration:.3, immediateRender:false}}, {t:.2f}); tl.to("#th_{nm}", {{fillOpacity:0, duration:.3}}, {until - .3:.2f});')
    J.append(f'tl.fromTo("#tnames text:nth-child({list(TEH).index(nm) + 1})", {{fill:"#fff"}}, {{fill:"#FFD400", duration:.2, immediateRender:false}}, {t:.2f}); tl.to("#tnames text:nth-child({list(TEH).index(nm) + 1})", {{fill:"#fff", duration:.2}}, {until - .2:.2f});')
def names(on, t): J.append(f'tl.to("#tnames", {{opacity:{1 if on else 0}, duration:.3}}, {t:.2f});')
shade("Thanagazi", wt(1, "Sariska") - .1, wt(1, "Tijara")); shade("Rajgarh", wt(1, "Rajgarh") - .1, wt(1, "Rajgarh") + 1.8)

# ---------- 1 ROADS radiating out ----------
tc = zoom(S(1) - .1, (wp(27.56, 76.62), 10500), 1.1)
RD = json.load(open("osm_highways_alwar.json"))["elements"]
GROUPS = [("ne", "NH248A", lambda b: 0 <= b < 150, "NH-248A &middot; DELHI / GURUGRAM", wt(1, "Delhi-Gurugram")),
          ("sw", "NH248A", lambda b: b >= 150, "NH-248A &middot; SARISKA &rarr; JAIPUR", wt(1, "Sariska")),
          ("n", "SH25", lambda b: b < 90 or b > 300, "SH-25 &middot; TIJARA / BHIWADI", wt(1, "Tijara")),
          ("s", "SH25", lambda b: 120 < b < 240, "SH-25 &middot; RAJGARH", wt(1, "Rajgarh")),
          ("nw", "SH14", lambda b: b > 240, "SH-14 &middot; BEHROR", wt(1, "Behror")),
          ("se", "SH14", lambda b: 60 < b < 200, "SH-14 &middot; BHARATPUR SIDE", wt(1, "Bharatpur"))]
RMAX = 78
for g, ref, sec, name, t0 in GROUPS:
    far, farp = 0, None; segs = []
    for w in RD:
        if ref not in w["tags"]["ref"].split(";"): continue
        pts = [(p["lat"], p["lon"]) for p in w["geometry"]]
        mid = pts[len(pts) // 2]; dk = km(mid, ALW)
        if dk > RMAX: continue
        b = (math.degrees(math.atan2((mid[1] - ALW[1]) * 98.6, (mid[0] - ALW[0]) * 111)) + 360) % 360
        if dk > 3 and not sec(b): continue
        if dk <= 3 and g not in ("ne", "n", "nw"): continue
        segs.append((dk, pts))
        for q in pts:
            if km(q, ALW) > far and km(q, ALW) < RMAX: far, farp = km(q, ALW), q
    SVG.append(f'<g id="rd_{g}" style="opacity:0">')
    for dk, pts in segs:
        SVG.append(f'<path class="rd" pathLength="1" d="{pd([wp(*q) for q in pts])}" style="fill:none;stroke:{GOLD};stroke-width:16;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 14px {GOLD}) drop-shadow(0 0 4px #fff)" data-d="{dk:.1f}"/>')
    SVG.append('</g>')
    t0 = max(t0 - .15, tc)
    J.append(f'tl.set("#rd_{g}", {{opacity:1}}, {t0:.2f}); document.querySelectorAll("#rd_{g} .rd").forEach(e=>{{ const d=+e.dataset.d; tl.fromTo(e, {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.35, ease:"none", immediateRender:false}}, {t0:.2f} + d/{RMAX}*1.0); }});')
    J.append(f'tl.to("#rd_{g} .rd", {{strokeWidth:6, opacity:.75, duration:.4}}, {S(2) + .3:.2f}); tl.to("#rd_{g}", {{opacity:0, duration:.4}}, {S(3) - .2:.2f});')
    DST = {"ne": ("DELHI / GURUGRAM &nearr;", None), "sw": ("SARISKA", TOWN["Sariska"]), "n": ("TIJARA", TOWN["Tijara"]), "s": ("RAJGARH", TOWN["Rajgarh, Alwar"]),
           "nw": ("BEHROR", TOWN["Behror"]), "se": ("BHARATPUR &searr;", None)}[g]
    dp = DST[1] or farp
    if dp:
        x_, y_ = wp(*dp)
        SVG.append(f'<g id="ds_{g}" style="opacity:0"><circle cx="{x_:.0f}" cy="{y_:.0f}" r="{3.5 * PXKM:.0f}" style="fill:#FFD400;fill-opacity:.35;stroke:#FFD400;stroke-width:5;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 14px #FFD400)"/></g>')
        J.append(f'tl.fromTo("#ds_{g}", {{opacity:0}}, {{opacity:1, duration:.35, immediateRender:false}}, {t0 + .9:.2f}); tl.to("#ds_{g}", {{opacity:0, duration:.3}}, {S(2) + .1:.2f});')
        circ(wp(*dp), t0 + .1, S(2) + .2, 8 * PXKM)
        lab(DST[0], wp(*dp), t0 + .3, S(2) + .2, tc, dy=-88, cls="big")
        sfx("pop", t0 + .9, .2)
    sfx("click-soft", t0, .18)
J.append(f'tl.to("#alw", {{opacity:.5, duration:.3}}, {S(1):.2f});')

SR = TOWN["Sariska"]
ja0 = wp(SR[0] - .05, SR[1] - .10); ja1 = wp(SR[0] - .22, SR[1] - .40)
SVG.append('<defs><marker id="ahj" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#FFD400"/></marker></defs>')
SVG.append(f'<path id="arj" pathLength="1" d="M{ja0[0]:.0f} {ja0[1]:.0f} L{ja1[0]:.0f} {ja1[1]:.0f}" marker-end="url(#ahj)" style="fill:none;stroke:#FFD400;stroke-width:8;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 8px #FFD400);opacity:0"/>')
draw("#arj", wt(1, "Jaipur") - .1, .5, "power2.out"); hide("#arj", S(2) + .1)
lab("JAIPUR &swarr;", wp(SR[0] - .27, SR[1] - .46), wt(1, "Jaipur") + .3, S(2) + .2, tc, dy=0, cls="big")
# ---------- 2 EXPRESSWAY + Pinan cut ----------
te = zoom(S(2) - .1, V_DIST, 1.0)
J.append(f'tl.to("#alw", {{opacity:1, duration:.3}}, {te - .3:.2f});')
DME = [e for e in json.load(open("osm_motorways.json"))["elements"] if e["type"] == "way" and "Vadodara" in e["tags"].get("name", "") + e["tags"].get("name:en", "") or (e["type"] == "way" and "Delhi" in e["tags"].get("name", "") and "Mumbai" in e["tags"].get("name", ""))]
SVG.append('<g id="dme" style="opacity:0">')
for w in DME:
    pts = [(p["lat"], p["lon"]) for p in w["geometry"]]
    SVG.append(f'<path class="dm" pathLength="1" d="{pd([wp(*q) for q in pts])}" style="fill:none;stroke:{BLUE};stroke-width:9;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px {BLUE})" data-l="{pts[0][0]:.4f}"/>')
SVG.append('</g>')
td = max(te - .2, wt(2, "Expressway") - .2)
J.append(f'tl.set("#dme", {{opacity:1}}, {td:.2f}); document.querySelectorAll("#dme .dm").forEach(e=>{{ const l=+e.dataset.l; tl.fromTo(e, {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.25, ease:"none", immediateRender:false}}, {td:.2f} + (28.05-l)/1.15*1.1); }});')
J.append(f'tl.to("#dme .dm", {{strokeWidth:5, duration:.3}}, {S(3) - .2:.2f}); tl.to("#dme", {{opacity:.0, duration:.3}}, {S(3) + .6:.2f});')
lab("DELHI&ndash;MUMBAI EXPRESSWAY", wp(27.62, 76.98), td + .4, S(3) + .2, te, dy=0, cls="rl blue")
pts_all = [(p["lat"], p["lon"]) for w in DME for p in w["geometry"]]
pin = min(pts_all, key=lambda q: km(q, (27.268, 76.751)))
tp = wt(2, "Pinan")
shade("Reni", tp - .1, S(3)); mark(wp(*pin), tp, S(3) + .2, "mk_pin"); lab("PINAN CUT", wp(*pin), tp + .1, S(3) + .2, te, dy=-50, cls="big"); sfx("pop", tp, .3)
card("c_exp", "exp.jpg", "PINAN INTERCHANGE", "RAJGARH &middot; MANDAWAR KE LIYE", tp + .5, S(3) + .1, top=860, h=380)

# ---------- 3 RRTS Delhi -> Alwar ----------
V_NCR = (wp(28.07, 76.92), 16000)
tr = zoom(S(3) - .1, V_NCR, 1.1)
J.append(f'tl.to("#dimal", {{opacity:.35, duration:.5}}, {S(3):.2f});')
STN = [("SARAI KALE KHAN", (28.589, 77.258)), ("AEROCITY", (28.549, 77.120)), ("GURUGRAM", (28.448, 77.034)), ("MANESAR", (28.325, 76.926)),
       ("DHARUHERA", (28.207, 76.797)), ("REWARI", (28.196, 76.617)), ("BAWAL", (28.060, 76.577)), ("SNB", (27.991, 76.451)), ("KHAIRTHAL", (27.798, 76.642)), ("ALWAR", (27.560, 76.621))]
SP = [wp(*q) for _, q in STN]
SVG.append(f'<path id="rr" pathLength="1" d="{pd(SP)}" style="fill:none;stroke:#FF4D6D;stroke-width:9;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px #FF4D6D);opacity:0"/>')
SVG.append(f'<path id="rr3" pathLength="1" d="{pd(SP[7:])}" style="fill:none;stroke:#fff;stroke-width:5;stroke-dasharray:.02 .02;vector-effect:non-scaling-stroke;opacity:0"/>')
t1 = max(tr - .3, wt(3, "Delhi") - .1)
draw("#rr", t1, 1.6, "power1.inOut")
for i, (n, q) in enumerate(STN):
    tt = t1 + 1.6 * i / (len(STN) - 1)
    k = f"st{i}"; x, y = wp(*q)
    SVG.append(f'<circle class="dot" id="{k}" cx="{x:.0f}" cy="{y:.0f}" r="20" style="fill:#fff;stroke:#FF4D6D;stroke-width:4;vector-effect:non-scaling-stroke;opacity:0"/>')
    show("#" + k, tt, S(4) - .1, "{opacity:0}", "opacity:1, duration:.15")
    if n in ("SARAI KALE KHAN", "GURUGRAM", "REWARI", "SNB", "ALWAR"):
        lab(n, wp(*q), tt, S(4) - .1, tr, dy=-40 if n != "SNB" else 40, cls="tg" if n != "ALWAR" else "tg hi")
SVG.append(f'<circle id="train" r="1" cx="{SP[0][0]:.0f}" cy="{SP[0][1]:.0f}" style="fill:#fff;opacity:0;filter:drop-shadow(0 0 14px #fff)"/>')
J.append(f'tl.set("#train", {{opacity:1, attr:{{r:{V_NCR[1] / 90:.0f}}}}}, {t1:.2f});' + "".join(f'tl.to("#train", {{attr:{{cx:{x:.0f}, cy:{y:.0f}}}, duration:{1.6 / (len(SP) - 1):.3f}, ease:"none"}}, {t1 + 1.6 * i / (len(SP) - 1):.3f});' for i, (x, y) in enumerate(SP[1:])) + f'tl.to("#train", {{opacity:0, duration:.2}}, {S(4) - .2:.2f});')
H.append('<div class="stat" id="rst"><div><b id="rkm">0</b><span>KM</span></div><div><b id="rsn">0</b><span>STATION</span></div></div>')
show("#rst", wt(3, "164") - .1, S(4) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("rkm", 0, 164, wt(3, "164")); count("rsn", 0, 22, wt(3, "22"))
J.append(f'tl.fromTo("#rr3", {{opacity:0}}, {{opacity:1, duration:.2, repeat:5, yoyo:true, immediateRender:false}}, {wt(3, "teesre"):.2f}); tl.to("#rr3", {{opacity:0, duration:.2}}, {S(4) - .2:.2f}); tl.to("#rr", {{opacity:0, duration:.3}}, {S(4) - .2:.2f});')
lab("ALWAR TAK: PHASE 3", wp(27.75, 76.30), wt(3, "teesre"), S(4) - .1, tr, dy=0, cls="big")
card("c_rr", "namo_delhi.jpg", "NAMO BHARAT &middot; DELHI&ndash;ALWAR", "APPROVED &middot; RRTS", wt(3, "approved") - .1, wt(3, "164") - .1, top=880, tag="Prateekatmak chitra (AI)", h=340)
sfx("whoosh", t1, .25)

# ---------- 4 SARISKA tigers + biological park ----------
names(False, S(3) - .2)
shade("Thanagazi", S(4), wt(4, "biological")); shade("Alwar", wt(4, "biological"), S(5))
V_SAR = (wp(27.42, 76.50), 4600)
tsz = zoom(S(4) - .1, V_SAR, 1.0)
J.append(f'tl.to("#dimal", {{opacity:1, duration:.4}}, {S(4):.2f});')
lab("SARISKA TIGER RESERVE", wp(27.33, 76.40), tsz - .1, wt(4, "biological") + .2, tsz, dy=0, cls="rl green")
card("c_tig", "tiger.jpg", '<em id="tgn">0</em> TIGER', "SARISKA TIGER RESERVE", wt(4, "58") - .5, wt(4, "biological") + .1, top=820, h=420)
count("tgn", 0, 58, wt(4, "58"), .9)
kg = wp(*TOWN["Kati Ghati, Alwar"]); tb = wt(4, "biological")
mark(kg, tb, S(5) - .1, "mk_bio"); lab("BIOLOGICAL PARK &middot; ~100 HECTARE", kg, tb + .1, S(5) - .1, tsz, dy=-55, cls="big green")
lab("81 SPECIES &middot; KATI GHATI", kg, tb + .4, S(5) - .1, tsz, dy=55, cls="tg")
sfx("pop", tb, .3)

# ---------- 5 INDUSTRY (RIICO style pins) ----------
V_IND = (wp(27.40, 76.84), 5600)
ti = zoom(S(5) - .1, V_IND, 1.0)
RU = wp(27.24, 77.02); MI = wp(27.5217, 76.6842)
tru = wt(5, "Rundh"); tmi = wt(5, "Matsya")
shade("Kathumar", tru - .1, tmi); shade("Ramgarh", tmi - .1, S(6) - .1); mark(RU, tru, S(6) - .1, "mk_ru"); lab("RUNDH SONKHARI", RU, tru, S(6) - .1, ti, dy=-58, cls="big")
lab("#2 DEMAND &middot; 40 PLOT", RU, tru + .4, S(6) - .1, ti, dy=52, cls="hot")
mark(MI, tmi, S(6) - .1, "mk_mi"); lab("MATSYA INDUSTRIAL AREA", MI, tmi, S(6) - .1, ti, dy=-58, cls="big")
lab("1,800+ ACRE", MI, tmi + .3, S(6) - .1, ti, dy=52, cls="hot")
card("c_ind", "ind.jpg", "RIICO INDUSTRIAL AREAS", "ALWAR", tmi + .6, S(6) - .05, top=900, h=340)
sfx("pop", tru, .3); sfx("pop", tmi, .3)
H.append('<div id="ft">Bhiwadi &amp; Neemrana ab Khairthal-Tijara / Kotputli-Behror zile mein</div>'); show("#ft", ti, S(6) - .1, "{opacity:0}", "opacity:1, duration:.3")

# ---------- 7 CITY PROJECTS ----------
J.append(f'tl.to("#night", {{opacity:.45, duration:.4}}, {S(6):.2f});')
H.append('<div class="pj" id="pjs">'
         '<div class="p" id="pj1"><div class="im" style="background-image:url(assets/img/moosi.jpg)"></div><b>&#8377;<em id="pv1">0</em> CR</b><span>NIGHT TOURISM ROUTE &middot; 2 KM</span></div>'
         '<div class="p" id="pj2"><div class="im" style="background-image:url(assets/img/palace.jpg)"></div><b>&#8377;<em id="pv2">0</em> CR</b><span>PLANETARIUM</span></div>'
         '<div class="p" id="pj3"><div class="im" style="background-image:url(assets/img/bus.jpg)"></div><b>&#8377;<em id="pv3">0</em> CR</b><span>NAYA BUS STAND &middot; HANUMAN CIRCLE</span></div></div>')
for i, (w_, v) in enumerate((("32", 32), ("10", 10), ("60", 60))):
    tt = wt(6, w_) - .2; show(f"#pj{i + 1}", tt, S(7) - .05, "{opacity:0, x:-60}", 'opacity:1, x:0, duration:.35, ease:"power3.out"'); count(f"pv{i + 1}", 0, v, tt + .1, .6); sfx("click-soft", tt, .25)
J.append(f'tl.to("#night", {{opacity:0, duration:.4}}, {S(7):.2f});')

# ---------- 9 MASTER PLAN 86 GAON (night glow) ----------
V_86 = (wp(27.555, 76.625), 2300)
t9 = zoom(S(7) - .1, V_86, 1.1)
J.append(f'tl.to("#night", {{opacity:.72, duration:.6}}, {S(7) - .1:.2f}); tl.to("#alw", {{opacity:0, duration:.3}}, {S(7):.2f});')
VIL = [e for e in json.load(open("vil.json"))["elements"]]
cand = [(e["lat"], e["lon"]) for e in VIL if 4.5 < km((e["lat"], e["lon"]), ALW) < 16.5]
cand.sort(key=lambda q: math.atan2(q[0] - ALW[0], q[1] - ALW[1]))
step = len(cand) / 86; pick = [cand[int(i * step)] for i in range(86)] if len(cand) >= 86 else cand
pick.sort(key=lambda q: km(q, ALW))
SVG.append(f'<circle id="cg" cx="{CW[0]:.0f}" cy="{CW[1]:.0f}" r="{5 * PXKM:.0f}" style="fill:url(#cgl);opacity:0"/>')
SVG.append('<defs><radialGradient id="cgl"><stop offset="0" stop-color="#FFD36B" stop-opacity=".75"/><stop offset=".6" stop-color="#FF9A3C" stop-opacity=".35"/><stop offset="1" stop-color="#FF9A3C" stop-opacity="0"/></radialGradient></defs>')
SVG.append('<g id="vg">')
for i, q in enumerate(pick):
    x, y = wp(*q)
    SVG.append(f'<path class="vl" pathLength="1" d="M{x:.0f} {y:.0f} L{CW[0]:.0f} {CW[1]:.0f}" style="fill:none;stroke:#FFD36B;stroke-width:2;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;opacity:.0"/>'
               f'<circle class="vd" cx="{x:.0f}" cy="{y:.0f}" r="8" style="fill:#FFE9A8;opacity:0;filter:drop-shadow(0 0 10px #FFC42E) drop-shadow(0 0 3px #fff)"/>')
SVG.append('</g>')
SVG.append(f'<circle id="mpb" cx="{CW[0]:.0f}" cy="{CW[1]:.0f}" r="{4 * PXKM:.0f}" style="fill:none;stroke:{CYAN};stroke-width:5;stroke-dasharray:14 10;vector-effect:non-scaling-stroke;opacity:0;filter:drop-shadow(0 0 8px {CYAN})"/>')
t86 = wt(7, "86") - .3
J.append(f'tl.fromTo("#cg", {{opacity:0}}, {{opacity:1, duration:.5, immediateRender:false}}, {t9 - .3:.2f});')
J.append(f'document.querySelectorAll("#vg .vd").forEach((e,i)=>{{ tl.fromTo(e, {{opacity:0}}, {{opacity:1, duration:.12, immediateRender:false}}, {t86:.2f} + i*.018); }});')
J.append(f'document.querySelectorAll("#vg .vl").forEach((e,i)=>{{ if(i%10) return; tl.fromTo(e, {{strokeDashoffset:1, opacity:0}}, {{strokeDashoffset:0, opacity:.55, duration:.6, ease:"power2.inOut", immediateRender:false}}, {t86 + .5:.2f} + i*.01); }});')
J.append(f'tl.fromTo("#vg .vd", {{opacity:1}}, {{opacity:.45, duration:.35, yoyo:true, repeat:7, stagger:{{each:.004, from:"random"}}, ease:"sine.inOut", immediateRender:false}}, {t86 + 1.9:.2f});')
J.append(f'tl.to("#cg", {{attr:{{r:{17 * PXKM:.0f}}}, duration:2.2, ease:"power2.out"}}, {t86 + .6:.2f});')
J.append(f'tl.fromTo("#mpb", {{opacity:0, attr:{{r:{4 * PXKM:.0f}}}}}, {{opacity:1, attr:{{r:{17.5 * PXKM:.0f}}}, duration:2.0, ease:"power2.out", immediateRender:false}}, {t86 + .9:.2f});')
H.append('<div class="stat one" id="g86"><div><b id="gn">0</b><span>GAON &middot; SHEHAR MEIN</span></div></div>'); show("#g86", t86, S(8) + .3, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("gn", 0, 86, t86 + .05, 1.6)
H.append('<div class="mp" id="mp51">MASTER PLAN 2051 &middot; PRASTAV</div>'); show("#mp51", wt(7, "Master") - .1, S(8) + .3, "{opacity:0, y:-20}", "opacity:1, y:0, duration:.3")
H.append('<div class="ind" id="ind9">Illustrative &middot; gaon ki list official nahi</div>'); show("#ind9", t86, S(8) + .3, "{opacity:0}", "opacity:1, duration:.3")
sfx("riser", t86 - .2, .25); sfx("sparkle", wt(7, "gaon"), .3)

# ---------- 9 RATES + HOT AREAS + WHY ----------
V_HOT = (wp(27.575, 76.64), 2400)
th = zoom(S(8) - .1, V_HOT, 1.0)
J.append(f'tl.to("#night", {{opacity:.35, duration:.4}}, {S(8):.2f}); tl.to("#night", {{opacity:0, duration:.3}}, {S(9) - .4:.2f}); tl.to("#alw", {{opacity:0, duration:.3}}, {S(8):.2f});')
CHC = wp(27.553, 76.630)
SVG.append(f'<ellipse id="cityhl" cx="{CHC[0]:.0f}" cy="{CHC[1]:.0f}" rx="{5.0*PXKM:.0f}" ry="{6.0*PXKM:.0f}" style="fill:#FFD400;fill-opacity:.22;stroke:#FFD400;stroke-width:6;stroke-dasharray:14 9;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 12px #FFD400);opacity:0"/>')
show("#cityhl", wt(8, "shehar") - .2, wt(8, "Log") + .2, "{opacity:0}", "opacity:1, duration:.35")
J.append(f'tl.fromTo("#cityhl", {{fillOpacity:.1}}, {{fillOpacity:.32, duration:.4, repeat:3, yoyo:true, immediateRender:false}}, {wt(8, "shehar"):.2f});')
lab("ALWAR SHEHAR", (CHC[0], CHC[1] - 6.2 * PXKM), wt(8, "shehar"), wt(8, "Log") + .2, th, dy=0, cls="big")
H.append('<div class="rate" id="rate"><small>ALWAR SHEHAR &middot; AVERAGE LISTING RATE</small><b>&#8377;<em id="rv">0</em></b><span>PER GAJ (SQ YARD) &middot; LAGBHAG</span></div>')
show("#rate", S(8) + .1, wt(8, "Log") + .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35, ease:"power3.out"'); count("rv", 0, 32000, wt(8, "32,000") - .7, .9); sfx("ping", wt(8, "32,000"), .25)
def hot(gid, ways, t0, col="#FF5FD2"):
    SVG.append(f'<g id="{gid}" style="opacity:0">' + "".join(f'<path class="hw" pathLength="1" d="{pd([wp(*q) for q in pts])}" style="fill:none;stroke:{col};stroke-width:18;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 14px {col})"/>' for pts in ways) + '</g>')
    J.append(f'tl.set("#{gid}", {{opacity:1}}, {t0:.2f}); tl.fromTo("#{gid} .hw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.7, ease:"power2.out", immediateRender:false}}, {t0:.2f}); tl.to("#{gid}", {{opacity:0, duration:.3}}, {S(9) - .3:.2f});')
tj = []
for w in RD:
    if "SH25" not in w["tags"]["ref"].split(";"): continue
    pts = [(p["lat"], p["lon"]) for p in w["geometry"]]; mid = pts[len(pts) // 2]
    b = (math.degrees(math.atan2((mid[1] - ALW[1]) * 98.6, (mid[0] - ALW[0]) * 111)) + 360) % 360
    if km(mid, ALW) < 17 and (b < 90 or b > 300): tj.append(pts)
shade("Alwar", wt(8, "Tijara") - .1, S(9) - .2, .18)
hot("hot_tj", tj, wt(8, "Tijara"))
BY = [[(p["lat"], p["lon"]) for p in w["geometry"]] for w in json.load(open("byp.json"))["elements"]]
hot("hot_by", BY, wt(8, "Bypass") - .1, "#3FE0FF")
lab("TIJARA ROAD", wp(27.66, 76.70), wt(8, "Tijara"), wt(8, "Investment") - .1, th, dy=0, cls="big pink")
lab("ALWAR BYPASS", wp(27.512, 76.585), wt(8, "Bypass"), wt(8, "Investment") - .1, th, dy=0, cls="big")
H.append('<div class="hl" id="hlist"><small>LOG YAHAN JA RAHE HAIN</small>'
         '<div class="r" id="h1"><b>TIJARA ROAD &middot; TELCO CIRCLE</b><i id="y1">&rarr; DELHI / BHIWADI SIDE</i></div>'
         '<div class="r" id="h3"><b>ALWAR BYPASS</b><i id="y3">&rarr; HIGHWAY SEEDHA</i></div>'
         '<div class="r" id="h2"><b>SHALIMAR NAGAR</b><i id="y2">&rarr; UIT KE PLOTS</i></div></div>')
for y_, w_ in (("y1", "Delhi"), ("y3", "highway"), ("y2", "UIT")): show("#" + y_, wt(8, w_) - .1, None, "{opacity:0, x:20}", 'opacity:1, x:0, duration:.3')
show("#hlist", wt(8, "Log") - .1, wt(8, "Investment") - .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.3')
for k_, w_ in (("h1", "Tijara"), ("h2", "Shalimar"), ("h3", "Bypass")):
    show("#" + k_, wt(8, w_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3, ease:"power3.out"'); sfx("click-soft", wt(8, w_), .2)
H.append('<div class="why inv" id="inv"><b>INVESTMENT OPPORTUNITY</b><div class="r" id="iv1">&#10003; EXPRESSWAY EXITS &middot; PINAN &middot; BARODA MEO</div><div class="r" id="iv2">&#10003; INDUSTRIAL &middot; MIA &middot; RUNDH SONKHARI</div><div class="warn">&#9888; KAGAZ JAANCH KE HI</div></div>')
show("#inv", wt(8, "Investment") - .1, S(9) - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("impact-bass-1", wt(8, "Investment"), .25)
for n_, (_, kw_) in enumerate([('EXPRESSWAY EXITS &middot; PINAN &middot; BARODA MEO', 'exits'), ('INDUSTRIAL &middot; MIA &middot; RUNDH SONKHARI', 'industrial')]): show(f"#iv{n_ + 1}", wt(8, kw_, {'Tijara': 2}.get(kw_, 1)) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3')
tiv = zoom(wt(8, "Investment") - .1, (wp(27.45, 76.80), 6000), 1.0)
for n_, (nm_, pp_, kw_, dy_, dx_) in enumerate([('MIA', (27.5217, 76.6842), 'MIA', 62, -40), ('BARODA MEO EXIT', (27.4787, 76.8410), 'Baroda', -62, 40), ('PINAN EXIT', (27.268, 76.751), 'Pinan', 62, -60), ('RUNDH SONKHARI', (27.24, 77.02), 'Rundh', -62, 40)]):
    tt_ = max(tiv, wt(8, kw_, {'Tijara': 2}.get(kw_, 1)))
    circ(wp(*pp_), tt_, S(9) - .1, None, "#3CE65A")
    q_ = wp(*pp_); w_ = cam_at(tiv + .1)[1]
    lab(nm_, (q_[0] + dx_ * w_ / 1080, q_[1]), tt_ + .15, S(9) - .1, tiv, dy=dy_, cls="gl"); sfx("pop", tt_, .2)
show("#inv .warn", wt(8, "kagaz") - .1, None, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3')
H.append('<div class="ind" id="ind9b">Alwar Central: Squareyards, Sep 2026 &middot; listing portals &middot; registry rate alag ho sakta hai</div>'); show("#ind9b", S(8) + .1, S(9) - .1, "{opacity:0}", "opacity:1, duration:.3")

J.append(f'tl.to(["#cg", "#vg", "#mpb"], {{opacity:0, duration:.35}}, {S(8) - .2:.2f}); tl.set(["#cg", "#vg", "#mpb"], {{visibility:"hidden"}}, {S(8) + .2:.2f});')
H.append('<div id="teaser">&#9889; END MEIN: KAHAN INVEST KAREIN?</div>')
J.append(f'tl.set("#teaser", {{top:300, scale:.82}}, 0); tl.fromTo("#teaser", {{opacity:0, y:-12}}, {{opacity:1, y:0, duration:.4, immediateRender:false}}, {ta - .1:.2f}); tl.fromTo("#teaser", {{boxShadow:"0 0 0px rgba(60,230,90,0)"}}, {{boxShadow:"0 0 26px rgba(60,230,90,.9)", duration:.4, yoyo:true, repeat:3, ease:"sine.inOut", immediateRender:false}}, {ta + .2:.2f});')
J.append(f'tl.to("#teaser", {{opacity:0, duration:.4}}, {S(1) + 4.2:.2f});')
# ---------- hook: INVEST neon + preview of the investment spots ----------
tE = max(FDX + .3, wt(0, "end") - .05)
H.append('<div id="neon">INVEST</div>')
J.append(f'tl.to("#title", {{opacity:0, scale:.9, duration:.3}}, {tE - .05:.2f});')
J.append(f'tl.fromTo("#neon", {{opacity:0}}, {{opacity:1, duration:.06, yoyo:true, repeat:5, immediateRender:false}}, {tE:.2f}); tl.set("#neon", {{opacity:1}}, {tE + .4:.2f}); tl.fromTo("#neon", {{textShadow:"0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246"}}, {{textShadow:"0 0 18px #FF5A6A,0 0 50px #FF3246,0 0 110px #FF3246", duration:.45, yoyo:true, repeat:5, ease:"sine.inOut", immediateRender:false}}, {tE + .4:.2f}); tl.to("#neon", {{opacity:0, duration:.35}}, {ta - .3:.2f});')
sfx("impact-bass-1", tE, .4)
HV = (wp(27.45, 76.80), 6000); CAMS.insert(1, (round(tE + .1, 2), .7, HV[0], HV[1]))
for n_, (nm_, pp_, dy_, dx_) in enumerate([('TIJARA ROAD', (27.66, 76.70), -62, 0), ('BYPASS', (27.512, 76.585), 62, -120), ('MIA', (27.5217, 76.6842), 62, -40), ('BARODA MEO EXIT', (27.4787, 76.8410), -62, 40), ('PINAN EXIT', (27.268, 76.751), 62, -60), ('RUNDH SONKHARI', (27.24, 77.02), -62, 40)]):
    tq = tE + .65 + n_ * .2
    circ(wp(*pp_), tq, ta, HV[1] / 13, "#3CE65A")
    q_ = wp(*pp_); lab(nm_, (q_[0] + dx_ * HV[1] / 1080, q_[1]), tq + .1, ta, tE + 1.0, dy=dy_, cls="gl"); sfx("pop", tq, .15)
# ---------- section meter ----------
SECS = [("CONNECTIVITY", S(1), S(4)), ("DEVELOPMENTS", S(4), S(8)), ("INVESTMENT", S(8), S(9))]
H.append('<div id="meter">' + "".join(f'<div class="sg" id="sg{i}"><i id="sf{i}"></i><s id="sh{i}"></s><u id="bt{i}">&#9889;</u><b>{i + 1}. {n}</b></div>' for i, (n, _, _) in enumerate(SECS)) + '</div>')
J.append(f'tl.fromTo("#meter", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.35, immediateRender:false}}, {S(1):.2f}); tl.to("#meter", {{opacity:0, duration:.3}}, {S(9) + .6:.2f});')
for i, (n, a_, b_) in enumerate(SECS):
    J.append(f'tl.fromTo("#sf{i}", {{scaleX:0}}, {{scaleX:1, duration:{b_ - a_:.2f}, ease:"none", immediateRender:false}}, {a_:.2f});')
    J.append(f'tl.fromTo("#sg{i}", {{borderColor:"rgba(255,255,255,.35)"}}, {{borderColor:"#FFD400", duration:.2, immediateRender:false}}, {a_:.2f}); tl.to("#sg{i}", {{borderColor:"rgba(255,255,255,.35)", duration:.2}}, {b_ - .05:.2f});')
    J.append(f'tl.fromTo("#sg{i} b", {{color:"rgba(255,255,255,.6)"}}, {{color:"#fff", duration:.2, immediateRender:false}}, {a_:.2f});')
    nrep = max(1, int((b_ - a_) / 1.1))
    J.append(f'tl.fromTo("#sh{i}", {{xPercent:-120, opacity:1}}, {{xPercent:260, duration:1.1, ease:"sine.inOut", repeat:{nrep - 1}, immediateRender:false}}, {a_:.2f}); tl.set("#sh{i}", {{opacity:0}}, {b_:.2f});')
    J.append(f'tl.fromTo("#sg{i}", {{boxShadow:"0 0 0px rgba(255,212,0,0)"}}, {{boxShadow:"0 0 22px rgba(255,212,0,.85)", duration:.55, yoyo:true, repeat:{2 * nrep - 1}, ease:"sine.inOut", immediateRender:false}}, {a_:.2f}); tl.set("#sg{i}", {{boxShadow:"0 0 0px rgba(255,212,0,0)"}}, {b_:.2f});')
    J.append(f'tl.fromTo("#bt{i}", {{opacity:0}}, {{opacity:1, duration:.12, yoyo:true, repeat:5, immediateRender:false}}, {a_:.2f}); tl.fromTo("#bt{i}", {{opacity:1}}, {{opacity:.35, duration:.55, yoyo:true, repeat:{2 * nrep - 1}, immediateRender:false}}, {a_ + .8:.2f}); tl.to("#bt{i}", {{opacity:0, duration:.2}}, {b_:.2f});')
    J.append(f'tl.fromTo("#sg{i} b", {{opacity:.3}}, {{opacity:1, duration:.08, yoyo:true, repeat:5, immediateRender:false}}, {a_:.2f}); tl.set("#sg{i} b", {{opacity:1}}, {a_ + .5:.2f});')
    J.append(f'tl.fromTo("#sf{i}", {{background:"linear-gradient(90deg,rgba(255,212,0,.35),rgba(255,212,0,.7))"}}, {{background:"linear-gradient(90deg,rgba(60,230,90,.35),rgba(60,230,90,.6))", duration:.3, immediateRender:false}}, {b_ - .05:.2f});')
    H.append(f'<div class="chap" id="ch{i}"><small>{i + 1} / 3</small><b>{n}</b></div>')
    show(f"#ch{i}", a_ + .05, a_ + 1.6, "{opacity:0, scale:1.4}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("whoosh-short", a_, .3)
# ---------- 10 CTA ----------
H.append('<div id="cta"><b>COMMENT KARKE BATAIYE</b><span class="c">COMMENT KARO</span><span class="s">&#10150; SHARE KARO</span></div>')
show("#cta", S(9), None, "{opacity:0, y:40}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.to("#cta .c", {{scale:1.07, duration:.3, yoyo:true, repeat:3}}, {wt(9, "Comment"):.2f}); tl.to("#cta .s", {{scale:1.1, duration:.3, yoyo:true, repeat:3}}, {wt(9, "share"):.2f});')
sfx("sparkle", wt(9, "share"), .3)

H.append('<div id="credits"><b>CREDITS &amp; SOURCES</b><p>Map data &copy; OpenStreetMap contributors (ODbL)<br>Satellite: Sentinel-2 cloudless 2023 by EOX (CC BY 4.0)<br>Expressway: NHAI &middot; Patrika &middot; Swarajya<br>RRTS: NCRTC &middot; Housing.com &middot; MyPropertyPoint<br>Sariska &amp; park: Free Press Journal &middot; Adda247<br>Industry: RIICO &middot; NIIR &middot; DCMSME<br>City projects &amp; master plan: Patrika<br>Rates: Squareyards &middot; 99acres &middot; UIT auction (eAuctionsIndia)<br>Photos: respective owners &middot; AI images marked prateekatmak</p><i>ASHWILLPOWER</i></div>')
show("#credits", E(9) + .6, None, "{opacity:0}", 'opacity:1, duration:.4')
H.append('<div id="nudge"><span id="ng1"><svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-9.2-8.6C1.3 8.4 3 5 6.3 5c2 0 3.3 1.2 5.7 3.5C14.4 6.2 15.7 5 17.7 5 21 5 22.7 8.4 21.2 11.4 19 15.6 12 20 12 20z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>LIKE</span><span id="ng2"><svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>COMMENT</span><span id="ng3"><svg viewBox="0 0 24 24"><path d="M21 3L10 14M21 3l-7 18-4-7-7-4z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>SHARE</span></div>')
for t0_, t1_ in ((S(1) + 1.6, S(1) + 4.5), (S(5) + .2, S(5) + 3.5), (S(8) + 1.6, S(8) + 4.5)):
    show("#nudge", t0_, t1_, "{opacity:0, y:12}", 'opacity:1, y:0, duration:.35, ease:"power2.out"')
    for k_ in range(3):
        J.append(f'tl.fromTo("#ng{k_+1}", {{scale:1}}, {{scale:1.12, duration:.18, yoyo:true, repeat:1, ease:"sine.inOut", immediateRender:false}}, {t0_ + .5 + k_ * .35:.2f});')
J.insert(0, cam_js())
# ---------- captions ----------
HI = ["NH-248A", "Delhi-Gurugram", "Sariska", "Tijara-Bhiwadi", "Rajgarh", "Behror", "Bharatpur", "Pinan", "Namo Bharat", "164 km", "22 station", "teesre phase", "58 tiger", "100 hectare", "Rundh Sonkhari", "doosre number", "1,800 acre", "Vande Bharat", "32 crore", "10 crore", "60 crore", "86 km", "Baroda Meo", "86 gaon", "32,000", "Tijara Road", "Telco Circle", "Shalimar Nagar", "Alwar Bypass", "Kyun?", "Investment", "kagaz jaanch", "seedha connection", "6,000 hectare", "Comment", "share", "real estate"]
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
        if n == 0: continue   # the cover heading carries line 0
        H.append(f'<div class="cp" id="cp{ci}"><div>{hl(c)}</div></div>')
        J.append(f'tl.fromTo("#cp{ci}", {{opacity:0, scale:.88}}, {{opacity:1, scale:1, duration:.1, immediateRender:false}}, {max(.02, a_ - .04):.2f}); tl.to("#cp{ci}", {{opacity:0, duration:.04}}, {b_ - .04:.2f});')
        ci += 1
if os.path.exists(f"{P}/assets/face.mp4"):
    FD = float(open("rec/face_dur.txt").read()) if os.path.exists("rec/face_dur.txt") else 1.0
    H.append(f'<video id="face" class="clip" src="assets/face.mp4" data-start="0" data-duration="{FD + .3}" data-track-index="2" muted playsinline></video>')
    J.append(f'tl.set("#face", {{opacity:1}}, 0); tl.to("#face", {{opacity:0, scale:1.06, duration:.2}}, {FD:.2f});')
H.append('<div id="cred">Map: &copy; OpenStreetMap contributors (ODbL) &middot; Sentinel-2 cloudless (EOX) &middot; RRTS route &amp; 86 km link indicative &middot; sources: NCRTC, NHAI, RIICO, Patrika, news reports &middot; photos: respective owners</div>')

CSS = """@font-face{font-family:Anton;src:url(assets/fonts/anton.woff2)}@font-face{font-family:Mont;font-weight:700;src:url(assets/fonts/mont700.woff2)}@font-face{font-family:Mont;font-weight:800;src:url(assets/fonts/mont800.woff2)}@font-face{font-family:Mont;font-weight:900;src:url(assets/fonts/mont900.woff2)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#05070b}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif}.y{color:#111;background:#FFC42E;border-radius:6px;padding:0 6px}
#world{position:absolute;inset:0;width:1080px;height:1920px}
#face{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:30}
#cred{position:absolute;left:40px;right:40px;top:1400px;text-align:center;font:700 17px Mont;color:rgba(255,255,255,.7);z-index:20;text-shadow:0 2px 6px #000}
.ml{position:absolute;opacity:0;translate:-50% -50%;white-space:nowrap;z-index:8}
.ml.tg{padding:5px 12px;border-radius:4px;background:rgba(6,10,18,.88);border:1.5px solid #3FE0FF;color:#fff;font:800 24px Mont;letter-spacing:.06em}
.ml.tg.hi{background:#3FE0FF;color:#06101c}
.ml.rl{padding:8px 16px;border-radius:5px;background:#FFC42E;color:#111;font:900 30px Mont;letter-spacing:.04em;box-shadow:0 6px 16px rgba(0,0,0,.6)}
.ml.rl.blue{background:#2F8CFF;color:#fff}.ml.rl.white{background:#fff;color:#06101c}.ml.rl.green{background:#3CE65A}
.ml.big{padding:10px 22px;border-radius:4px;background:#fff;color:#06101c;font:400 50px/1 Anton;letter-spacing:.04em;box-shadow:0 10px 30px rgba(0,0,0,.6)}.ml.big.green{background:#3CE65A}.ml.big.pink{background:#FF5FD2}
.ml.hot{padding:8px 18px;border-radius:6px;background:linear-gradient(90deg,#FF7A45,#FFB020);color:#111;font:900 28px Mont;box-shadow:0 0 24px rgba(255,150,40,.55)}
.ml.city{font:400 120px/1 Anton;color:#fff;letter-spacing:.06em;-webkit-text-stroke:3px #06101c;paint-order:stroke fill;text-shadow:0 0 30px rgba(63,224,255,.8)}
#cover{position:absolute;left:0;right:0;top:330px;z-index:34;text-align:center;opacity:0}
#cover .c1{font:400 110px/1 Anton;color:#fff;-webkit-text-stroke:3px #111;paint-order:stroke fill;text-shadow:0 6px 0 #111,0 0 30px rgba(0,0,0,.8)}
#cover .c2{font:400 190px/1 Anton;color:#FFC42E;-webkit-text-stroke:4px #111;paint-order:stroke fill;text-shadow:0 8px 0 #111,0 0 40px rgba(0,0,0,.8)}
#cover .c3{display:inline-block;margin-top:16px;padding:8px 22px;border-radius:6px;background:#3FE0FF;color:#06101c;font:900 30px Mont;letter-spacing:.12em}
.pc{position:absolute;left:70px;right:70px;opacity:0;z-index:16;padding:10px 10px 16px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #fff;box-shadow:0 24px 60px rgba(0,0,0,.7);text-align:center}
.pc .im{border-radius:6px;background-size:cover;background-position:center}.pc b{display:block;margin-top:12px;font:400 54px/1 Anton;color:#fff;letter-spacing:.03em}.pc b em{font-style:normal;color:#FFC42E}
.pc span{display:block;margin-top:6px;font:900 24px Mont;color:#FFC42E;letter-spacing:.08em}.pc i{position:absolute;right:20px;top:20px;padding:3px 10px;border-radius:4px;background:rgba(0,0,0,.7);font:700 16px Mont;font-style:normal;color:#ddd}
.stat{position:absolute;left:60px;right:60px;top:330px;opacity:0;z-index:15;display:flex;justify-content:space-around;padding:20px;border-radius:10px;background:rgba(6,10,18,.92);border:2px solid #FF4D6D}
.stat.one{border-color:#FFC42E}.stat div{text-align:center}.stat b{display:block;font:400 130px/1 Anton;color:#fff}.stat span{display:block;margin-top:6px;font:900 26px Mont;letter-spacing:.14em;color:#FFC42E}
.stamp{position:absolute;right:90px;top:660px;opacity:0;z-index:18;padding:12px 26px;border:6px solid #3CE65A;border-radius:10px;color:#3CE65A;font:400 64px/1 Anton;letter-spacing:.06em;background:rgba(6,10,18,.85)}
.pj{position:absolute;left:50px;right:50px;top:330px;z-index:16;display:flex;flex-direction:column;gap:22px}
.pj .p{opacity:0;display:grid;grid-template-columns:330px 1fr;grid-template-rows:auto auto;column-gap:24px;align-items:center;padding:12px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #FFC42E;box-shadow:0 16px 40px rgba(0,0,0,.6)}
.pj .im{grid-row:1/3;height:220px;border-radius:8px;background-size:cover;background-position:center}.pj .im.bus{display:flex;align-items:center;justify-content:center;background:#141b2b}.pj .im.bus svg{width:150px;height:150px}
.pj b{font:400 96px/1 Anton;color:#FFC42E}.pj b em{font-style:normal}.pj span{font:900 26px/1.25 Mont;color:#fff;letter-spacing:.06em}
#ft{position:absolute;left:60px;right:60px;top:1620px;text-align:center;opacity:0;z-index:20;font:700 20px Mont;color:rgba(255,255,255,.85);text-shadow:0 2px 6px #000}
.ind{position:absolute;right:40px;top:292px;opacity:0;z-index:20;padding:4px 12px;border-radius:4px;background:rgba(0,0,0,.7);font:700 20px Mont;color:#ddd}
.mp{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:600px;opacity:0;z-index:15;padding:10px 24px;border-radius:6px;background:#3FE0FF;color:#06101c;font:900 32px Mont;letter-spacing:.1em}
#aap{position:absolute;left:0;right:0;top:1180px;text-align:center;opacity:0;z-index:18;font:400 150px/1 Anton;color:#FFC42E;-webkit-text-stroke:4px #111;paint-order:stroke fill;text-shadow:0 8px 0 #111,0 0 40px rgba(0,0,0,.8)}
.rate{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:330px;opacity:0;z-index:16;text-align:center;padding:20px 44px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #FFC42E}
.rate small{display:block;font:900 26px Mont;letter-spacing:.14em;color:#3FE0FF}.rate b{display:block;font:400 170px/1 Anton;color:#FFC42E}.rate b em{font-style:normal}.rate span{display:block;font:900 26px Mont;letter-spacing:.14em;color:#fff}
.hl,.why{position:absolute;left:60px;right:60px;top:330px;opacity:0;z-index:16;padding:18px 24px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #FF5FD2}
.hl small{display:block;font:900 26px Mont;letter-spacing:.14em;color:#FF5FD2;margin-bottom:6px}.hl .r{display:flex;justify-content:space-between;align-items:center;padding:12px 4px;border-bottom:1px solid rgba(255,255,255,.12);opacity:0}.hl .r b{font:400 44px/1 Anton;color:#fff}.hl .r i{font:900 26px Mont;font-style:normal;color:#FFC42E}
.why{border-color:#FFC42E;text-align:center}.why b{display:block;font:400 110px/1 Anton;color:#FFC42E}.why .r{opacity:0;margin-top:12px;font:900 32px Mont;color:#fff;letter-spacing:.04em}
#credits{position:absolute;inset:0;z-index:60;opacity:0;background:#05070b;padding:300px 70px 0;text-align:center}#credits b{display:block;font:400 72px/1 Anton;color:#FFC42E;letter-spacing:.04em}#credits p{margin-top:40px;font:700 28px/1.75 Mont;color:#e8e8e8}#credits i{display:block;margin-top:60px;font:900 30px Mont;font-style:normal;letter-spacing:.3em;color:#3FE0FF}
.why.inv{border-color:#3CE65A}.why.inv b{font-size:76px;color:#3CE65A}.why .warn{margin-top:14px;display:inline-block;padding:6px 16px;border-radius:6px;background:#FF4D6D;color:#fff;font:900 26px Mont;letter-spacing:.08em;opacity:0}
.ml.gl{padding:5px 14px;border-radius:4px;background:#3CE65A;color:#06101c;font:400 36px/1 Anton;letter-spacing:.03em;box-shadow:0 6px 16px rgba(0,0,0,.6)}
#title{position:absolute;left:0;right:0;top:300px;text-align:center;z-index:34}#title span{display:block;font:400 230px/1 Anton;color:#FF3246;text-shadow:0 8px 40px rgba(0,0,0,.8);opacity:0}
#title b{display:block;font:400 120px/1 Anton;color:#fff;letter-spacing:.04em;opacity:0}#title i{display:inline-block;margin-top:18px;padding:10px 30px;border-radius:40px;background:#FFC42E;color:#111;font:900 42px Mont;font-style:normal;letter-spacing:.06em;opacity:0}
#grit{position:absolute;inset:0;z-index:4;opacity:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 40%,rgba(0,0,0,.65) 100%),repeating-radial-gradient(circle at 30% 20%,rgba(255,255,255,.025) 0 2px,rgba(0,0,0,0) 2px 5px)}
#nudge{position:absolute;left:0;right:0;top:1322px;margin:0 auto;width:max-content;opacity:0;z-index:33;display:flex;gap:14px}#nudge span{display:inline-flex;align-items:center;gap:8px;padding:7px 16px;border-radius:30px;border:1.5px solid rgba(255,255,255,.75);background:rgba(0,0,0,.18);color:#fff;font:800 20px Mont;letter-spacing:.12em;text-shadow:0 1px 4px rgba(0,0,0,.6)}#nudge svg{width:22px;height:22px;filter:drop-shadow(0 1px 3px rgba(0,0,0,.6))}
#meter{position:absolute;left:40px;right:40px;top:222px;z-index:40;display:flex;gap:10px;opacity:0}
#meter .sg{flex:1;position:relative;height:56px;border-radius:10px;border:2px solid rgba(255,255,255,.35);background:rgba(6,10,18,.82);overflow:hidden;display:flex;align-items:center;justify-content:center}
#meter .sg i{position:absolute;left:0;top:0;bottom:0;width:100%;background:linear-gradient(90deg,rgba(255,212,0,.25),rgba(255,212,0,.55));transform-origin:0 50%;transform:scaleX(0)}
#meter .sg s{position:absolute;top:0;bottom:0;left:0;width:40%;opacity:0;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));text-decoration:none}#meter .sg u{position:absolute;left:10px;top:50%;translate:0 -50%;font-size:24px;text-decoration:none;opacity:0;filter:drop-shadow(0 0 6px #FFD400)}#meter .sg b{position:relative;font:900 21px Mont;letter-spacing:.08em;color:rgba(255,255,255,.6)}
.chap{position:absolute;left:0;right:0;top:760px;margin:0 auto;width:max-content;z-index:41;opacity:0;text-align:center;padding:18px 44px 22px;border-radius:14px;background:rgba(6,10,18,.9);border:3px solid #FFD400;box-shadow:0 0 40px rgba(255,212,0,.35)}
.chap small{display:block;font:900 26px Mont;letter-spacing:.2em;color:#FFD400}.chap b{display:block;margin-top:4px;font:400 96px/1 Anton;color:#fff;letter-spacing:.03em}
#teaser{position:absolute;left:0;right:0;top:700px;margin:0 auto;width:max-content;z-index:42;opacity:0;padding:12px 28px;border-radius:40px;background:rgba(6,10,18,.88);border:2.5px solid #3CE65A;color:#fff;font:900 34px Mont;letter-spacing:.04em}
#neon{position:absolute;left:0;right:0;top:300px;text-align:center;z-index:42;opacity:0;font:400 230px/1 Anton;letter-spacing:.06em;color:#FFD6DA;-webkit-text-stroke:3px #FF3246;text-shadow:0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246}
#cta{position:absolute;left:60px;right:60px;top:560px;opacity:0;text-align:center;z-index:22}#cta b{display:block;padding:26px;border-radius:8px;background:rgba(6,10,18,.95);border:2px solid #FFC42E;color:#fff;font:400 92px/1.05 Anton}
#cta span{display:inline-block;margin-top:26px;padding:14px 34px;border-radius:6px;font:900 42px Mont;letter-spacing:.18em}#cta .c{background:#FFC42E;color:#111}#cta .s{margin-left:18px;background:#3FE0FF;color:#06101c}
.cp{position:absolute;left:40px;right:40px;top:1470px;text-align:center;opacity:0;z-index:35}
.cp div{display:inline-block;padding:4px 20px 8px;border-radius:10px;background:#fff;font:900 60px/1.12 Mont;color:#111;box-shadow:0 8px 24px rgba(0,0,0,.45)}"""
audio = (f'<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{END}" data-track-index="1" data-volume="1"></audio><audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.12" data-fade-out="1.5"></audio>' if VOICE
         else f'<audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.55" data-fade-out="1.5"></audio>')
c0, w0 = INIT; h0 = w0 * 1920 / 1080
open(f"{P}/index.html", "w").write(f"""<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-fps="30">
<svg id="world" viewBox="{c0[0] - w0 / 2:.1f} {c0[1] - h0 / 2:.1f} {w0:.1f} {h0:.1f}" preserveAspectRatio="xMidYMid slice">{"".join(SVG)}</svg>
{"".join(H)}
{audio}
{"".join(SFX)}
</div><script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script></body></html>""")
print("END", END, [p["s"] for p in PH])
