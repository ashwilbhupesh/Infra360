"""Shekhawati real estate / infra reel — satellite map tour. Text preview until rec/phrases.json exists."""
import json, math, os
P = "proj"
LINES = [
    "Chaliye, Shekhawati ka real estate samajhte hain, Sikar, Jhunjhunu aur Churu, aur end mein bataunga kahan invest karein.",
    "Shekhawati se highway seedhe Jaipur, Delhi-Haryana, Hisar aur Bikaner tak jaate hain.",
    "Kotputli-Kishangarh greenfield expressway Sikar se guzrega, aur Jhunjhunu-Chirawa highway 4-lane ho raha hai.",
    "Ringas se Khatu Shyam ji nayi rail line, aur Sikar aur Churu ki rail line double ho rahi hai.",
    "Teeno zilon mein Yamuna ka paani lane ka 32,000 crore ka project aa raha hai.",
    "660 se zyada havelis ko sawarne ke liye 200 crore, yaani heritage homestay ki demand.",
    "Khatu Shyam ji aur Salasar Balaji se hotel aur dharamshala ki demand, Sikar mein 1 lakh coaching students, aur Pilani mein BITS, yaani rent ki pakki demand.",
    "Khetri mein Hindustan Copper apna utpadan double kar raha hai.",
    "Sikar mein plot lagbhag 20 se 40 hazaar rupaye gaj, Jhunjhunu aur Churu mein isse kam. Investment ke liye expressway exits jaise Palsana aur Ringas, Khatu ke paas, Churu mein Salasar aur Ratangarh, Chirawa 4-lane aur Mandawa-Nawalgarh heritage belt dekhiye, lekin kagaz jaanch ke hi.",
    "Sikar, Jhunjhunu ya Churu, aapke hisaab se kaun sabse tez badhega? Comment karo, aur follow karo.",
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
PXKM = 256 * 2 ** 13 / 40075 / math.cos(math.radians(28.0))
KX = 98.2
def km(a, b): return math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * KX)
SVG, H, J, SFX = [], [], [], []
def sfx(n, t, v=.3): SFX.append(f'<audio id="sx{len(SFX)}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.2f}" data-duration="2" data-track-index="{20 + len(SFX)}" data-volume="{v}"></audio>')
def pd(pts, close=False): return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + (" Z" if close else "")
BLUE, GOLD, CYAN = "#2F8CFF", "#FFC42E", "#3FE0FF"
TM = json.load(open("tiles_meta.json")); TOWN = json.load(open("towns.json"))
ALW = (28.06, 75.05); CW = wp(*ALW)

# ---------- base layers ----------
SVG.append('<rect x="-900000" y="-900000" width="2000000" height="2000000" fill="#05070b"/>')
SVG.append('<g id="base">')
SVG.append('<image href="assets/img/bm4.jpg" x="-302848" y="-363008" width="786432" height="786432" preserveAspectRatio="none"/>')
r = TM["raj"]
SVG.append(f'<image href="assets/img/raj8.jpg" x="{r["x"]}" y="{r["y"]}" width="{r["w"]}" height="{r["h"]}" preserveAspectRatio="none"/>')
SVG.append(f'<image href="assets/img/t_raj8.jpg" x="{r["x"]}" y="{r["y"]}" width="{r["w"]}" height="{r["h"]}" preserveAspectRatio="none" style="mix-blend-mode:multiply;opacity:.7"/>')
for k, f in (("dist", "dist11"), ("city", "city13")):
    m = TM[k]; SVG.append(f'<image href="assets/img/{f}.jpg" x="{m["x"]}" y="{m["y"]}" width="{m["w"]}" height="{m["h"]}" preserveAspectRatio="none"/>')
SVG.append('</g>')
DG = {f["properties"]["district"]: f for f in json.load(open("data/rajasthan_districts.geojson"))["features"]}
def gpath(g):
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return " ".join(pd([wp(la, lo) for lo, la in poly[0]], True) for poly in polys)
AD = " ".join(pd([wp(la, lo) for lo, la in rr], True) for rr in json.load(open("dist_rings.json")))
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
TEH = json.load(open("tehsils.json")); TNAME = {}
SVG.append('<g id="teh">')
for nm, v in TEH.items():
    d_ = " ".join(pd([wp(*q) for q in rr], True) for rr in v["rings"])
    SVG.append(f'<path class="th" id="th_{nm.replace(' ', '_')}" d="{d_}" style="fill:#FFD400;fill-opacity:0;stroke:#fff;stroke-width:2;stroke-dasharray:6 5;stroke-opacity:.55;vector-effect:non-scaling-stroke"/>')
SVG.append('</g>')
RAIL = json.load(open("rail.json"))["elements"]
SVG.append('<g id="rail" style="opacity:0">' + "".join(f'<path class="rw" pathLength="1" d="{pd([wp(p_["lat"], p_["lon"]) for p_ in w["geometry"]])}" style="fill:none;stroke:#fff;stroke-width:5;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 5px #fff)"/>' for w in RAIL) + '</g>')
SVG.append('<g id="tnames" style="opacity:0">' + "".join(f'<text class="tnm" x="{wp(*v["c"])[0]:.0f}" y="{wp(*v["c"])[1]:.0f}" text-anchor="middle" style="font:900 230px Mont;fill:#fff;stroke:#06101c;stroke-width:46px;paint-order:stroke fill;letter-spacing:10px;opacity:0">{TNAME.get(nm, nm.upper())}</text>' for nm, v in TEH.items()) + '</g>')

# ---------- camera (van Wijk smooth zoom-pan) ----------
V_SPACE = (wp(24.5, 76.0), 420000); V_RAJ = (wp(26.4, 74.2), 62000)
V_DIST = (wp(28.00, 75.10), 24000); V_CITY = (wp(27.61, 75.14), 2000)
INIT = (wp(28.00, 75.10), 24000); CAMS = [(0, 0, INIT[0], INIT[1])]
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
    until = max(until, t + .75); c, w = cam_at(t + 1.2); r = r or w / 13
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

# ---------- shared geo helpers ----------
def pip(p, ring):
    x, y = p[1], p[0]; c = False
    for (a, b), (e, f) in zip(ring, ring[1:]):
        if (a > y) != (e > y) and x < (f - b) * (y - a) / (e - a) + b: c = not c
    return c
def teh_of(p):
    for k, v in TEH.items():
        if any(pip(p, r) for r in v["rings"]): return k
    return None
RD = json.load(open("nh.json"))["elements"]
def ways(ref, sec, rmax, near_ok=False, src=None):
    out = []
    for w in (src or RD):
        if ref not in w["tags"].get("ref", "").split(";"): continue
        pts = [(p["lat"], p["lon"]) for p in w["geometry"]]
        mid = pts[len(pts) // 2]; dk = km(mid, ALW)
        if dk > rmax: continue
        b = (math.degrees(math.atan2((mid[1] - ALW[1]) * KX, (mid[0] - ALW[0]) * 111)) + 360) % 360
        if dk > 4 and not sec(b): continue
        if dk <= 4 and not near_ok: continue
        out.append((dk, pts))
    return out

# ---------- 0 HOOK: Shekhawati neon outline ----------
FDX = float(open("rec/face_dur.txt").read()) if os.path.exists("rec/face_dur.txt") else 0
ta = round(max(S(1) - .2, FDX + 1.0), 2)
J.append(f'tl.set("#dimal", {{opacity:0}}, 0); tl.to("#dimal", {{opacity:1, duration:.5}}, {ta - .5:.2f}); tl.set("#rajl", {{opacity:0}}, 0);')
J.append(f'tl.fromTo("#alw", {{opacity:0}}, {{opacity:1, duration:.4, immediateRender:false}}, {ta - .2:.2f});')
H.append('<div id="title"><span>SHEKHAWATI</span><b>REAL ESTATE</b></div><div id="grit"></div>')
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
J.append(f'tl.set("#rail", {{opacity:1}}, {tr_:.2f}); tl.fromTo("#rail .rw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.9, ease:"power1.inOut", immediateRender:false}}, {tr_:.2f}); tl.to("#rail .rw", {{strokeWidth:3, opacity:.6, duration:.4}}, {wt(1, "Jaipur") - .2:.2f});')
J.append(f'tl.to(".tnm", {{opacity:.55, duration:.3}}, {wt(1, "Jaipur") - .2:.2f});')
def shade(nm, t, until, op=.42):
    if nm not in TEH: return
    k = list(TEH).index(nm) + 1
    J.append(f'tl.fromTo("#th_{nm.replace(" ", "_")}", {{fillOpacity:0}}, {{fillOpacity:{op}, duration:.3, immediateRender:false}}, {t:.2f}); tl.to("#th_{nm.replace(" ", "_")}", {{fillOpacity:0, duration:.3}}, {until - .3:.2f});')
    J.append(f'tl.fromTo("#tnames text:nth-child({k})", {{fill:"#fff"}}, {{fill:"#FFD400", duration:.2, immediateRender:false}}, {t:.2f}); tl.to("#tnames text:nth-child({k})", {{fill:"#fff", duration:.2}}, {until - .2:.2f});')
def names(on, t): J.append(f'tl.to("#tnames", {{opacity:{1 if on else 0}, duration:.3}}, {t:.2f});')

# ---------- news headline cards ----------
NH_ = [0]
def news(text, src, t, until, top=300):
    i = f"nw{NH_[0]}"; NH_[0] += 1
    H.append(f'<div class="hdl" id="{i}" style="top:{top}px"><u>&#128240; NEWS</u><b>{text}</b><i>{src}</i></div>')
    show("#" + i, t, until, "{opacity:0, y:-24, scale:.96}", 'opacity:1, y:0, scale:1, duration:.32, ease:"power3.out"'); sfx("click-soft", t, .22)
def seg_near(p, a, b):
    ax, ay = a[1] * KX, a[0] * 111; bx, by = b[1] * KX, b[0] * 111; px, py = p[1] * KX, p[0] * 111
    dx, dy = bx - ax, by - ay; u = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - u * dx, py - ay - u * dy)
def route(ref, a, b, tol=10):
    out = []
    for w in RD:
        if ref not in w["tags"].get("ref", "").split(";"): continue
        pts = [(p["lat"], p["lon"]) for p in w["geometry"]]
        if all(seg_near(q, a, b) < tol for q in pts[::3] + [pts[-1]]): out.append(pts)
    return out
def glowline(i, pts_list, col, w=11):
    SVG.append(f'<g id="{i}" style="opacity:0">' + "".join(f'<path class="gl_{i}" pathLength="1" d="{pd([wp(*q) for q in pts])}" style="fill:none;stroke:{col};stroke-width:{w};stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px {col})"/>' for pts in pts_list) + '</g>')
def growline(i, pts, t, d):
    P = [wp(*q) for q in pts]
    J.append(f'(function(){{ const P={[[round(x),round(y)] for x,y in P]}, e=document.getElementById("{i}"), g=document.getElementById("{i}g"); let L=[0]; for(let i=1;i<P.length;i++) L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1])); const T=L[L.length-1], o={{p:0}}; tl.set([e,g], {{opacity:1}}, {t:.2f}); tl.fromTo(o, {{p:0}}, {{p:1, duration:{d:.2f}, ease:"none", immediateRender:false, onUpdate:()=>{{ const d=o.p*T; let s="M"+P[0][0]+" "+P[0][1]; for(let i=1;i<P.length;i++){{ if(L[i]<=d) s+=" L"+P[i][0]+" "+P[i][1]; else {{ const f=(d-L[i-1])/(L[i]-L[i-1]); s+=" L"+(P[i-1][0]+(P[i][0]-P[i-1][0])*f)+" "+(P[i-1][1]+(P[i][1]-P[i-1][1])*f); break; }} }} e.setAttribute("d", s); g.setAttribute("d", s); }}}}, {t:.2f}); }})();')
def growsvg(i, col, w=15):
    SVG.append(f'<path id="{i}g" d="M0 0" style="fill:none;stroke:{col};stroke-width:{w * 2.3:.0f};stroke-opacity:.35;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;filter:blur(6px);opacity:0"/>')
    SVG.append(f'<path id="{i}" d="M0 0" style="fill:none;stroke:{col};stroke-width:{w};stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 10px {col});opacity:0"/>')
SK, JH, CH = TOWN["Sikar"], TOWN["Jhunjhunu"], TOWN["Churu"]
REG = (28.06, 75.05)

# ---------- 1 HIGHWAYS out of Shekhawati ----------
tc = zoom(S(1) - .1, (wp(28.00, 75.10), 26000), 1.2)
names(True, S(1))
RT = [("hw1", "NH52", SK, (27.05, 75.75), "1 JAIPUR &searr;", (27.15, 75.70), "Jaipur", 70),
      ("hw2", "NH11", JH, (28.12, 76.25), "2 DELHI&ndash;HARYANA &rarr;", (28.12, 76.15), "Delhi", -70),
      ("hw3", "NH52", CH, (29.10, 75.70), "3 HISAR &uarr;", (28.95, 75.60), "Hisar", -70),
      ("hw4", "NH11", (28.00, 74.97), (28.05, 73.85), "4 BIKANER &larr;", (28.05, 74.05), "Bikaner", -70)]
RLAB = {}
for i_, ref, a, b, nm_, lp, kw_, dy_ in RT:
    pts = route(ref, a, b, 16)
    glowline(i_, pts, GOLD, 10)
    t0 = max(tc - .2, wt(1, kw_) - .15)
    J.append(f'tl.set("#{i_}", {{opacity:1}}, {t0:.2f}); tl.fromTo("#{i_} path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.8, ease:"power1.out", immediateRender:false}}, {t0:.2f}); tl.to("#{i_} path", {{strokeWidth:6, opacity:.7, duration:.4}}, {S(2) - .1:.2f}); tl.to("#{i_}", {{opacity:0, duration:.4}}, {S(3) - .2:.2f});')
    lab(nm_, wp(*lp), t0 + .4, S(2) + .1, tc, dy=dy_, cls="big"); circ(wp(*lp), t0 + .3, S(2) + .1, 8 * PXKM)
    sfx("pop", t0 + .4, .2); RLAB[i_] = (nm_, lp, dy_)

# ---------- 2 EXPRESSWAY (live) + NH-11 4-LANE ----------
te = zoom(S(2) - .1, (wp(27.80, 75.45), 19000), 1.0)
KK = [(27.70, 76.20), (27.66, 75.80), (27.605, 75.50), (27.486, 75.378), (27.366, 75.399), (27.10, 75.20), (26.85, 75.00), (26.59, 74.86)]
growsvg("kk", "#3FF2FF")
tkk = max(te - .3, wt(2, "Kotputli") - .1); KKD = max(1.6, wt(2, "Sikar") + .6 - tkk)
growline("kk", KK, tkk, KKD); hide("#kk", S(3) - .1); hide("#kkg", S(3) - .1)
lab("KOTPUTLI &rarr;", wp(27.69, 76.05), tkk + .1, S(3) - .1, te, dy=0, cls="big")
lab("&darr; KISHANGARH", wp(27.10, 75.15), tkk + KKD * .8, S(3) - .1, te, dy=0, cls="big")
for nm_, pp_, dx_ in (("PALSANA", TOWN["Palsana"], -130), ("KHATU", TOWN["Khatu Shyam Ji"], -120), ("RINGAS", TOWN["Ringas"], 120)):
    circ(wp(*pp_), tkk + KKD * .55, S(3) - .1, 4 * PXKM, "#3FF2FF"); q_ = wp(*pp_); lab(nm_, (q_[0] + dx_ * 19000 / 1080, q_[1]), tkk + KKD * .6, S(3) - .1, te, dy=0, cls="tg lg")
n11 = route("NH11", JH, (28.13, 76.10), 7)
glowline("n11", n11, "#3CE65A", 13)
t11 = wt(2, "Chirawa") - .2
J.append(f'tl.set("#n11", {{opacity:1}}, {t11:.2f}); tl.fromTo("#n11 path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.9, ease:"power1.inOut", immediateRender:false}}, {t11:.2f}); tl.to("#n11", {{opacity:0, duration:.4}}, {S(3) - .2:.2f});')
lab("JHUNJHUNU&ndash;CHIRAWA &middot; 4-LANE", wp(28.25, 75.75), wt(2, "4-lane") - .2, S(3) - .1, te, dy=-60, cls="rl green")
news("Kotputli&ndash;Kishangarh greenfield expressway: Sikar ke 43 gaon se guzrega", "Rajasthan Patrika", tkk + .3, wt(2, "Jhunjhunu") - .1)
news("NH-11 Jhunjhunu&ndash;Chirawa&ndash;Pacheri 4-lane + Chirawa bypass: tender", "NHAI &middot; 2026", wt(2, "Jhunjhunu"), S(3) - .1)
names(False, S(3) - .3); sfx("whoosh", tkk, .25)

# ---------- 3 RAIL ----------
trl = zoom(S(3) - .1, (wp(27.78, 75.05), 12000), 1.0)
growsvg("rk", "#FF4D6D", 11); growline("rk", [TOWN["Ringas"], (27.37, 75.48), TOWN["Khatu Shyam Ji"]], wt(3, "Ringas") - .1, .9); hide("#rk", S(4) - .1); hide("#rkg", S(4) - .1)
lab("RINGAS &rarr; KHATU &middot; NAYI LINE", wp(27.33, 75.48), wt(3, "Khatu") - .1, S(4) - .1, trl, dy=70, cls="rl white")
growsvg("cr", "#FF4D6D", 9); growline("cr", [CH, (28.20, 74.80), TOWN["Ratangarh"]], wt(3, "Churu") - .1, .8); hide("#cr", S(4) - .1); hide("#crg", S(4) - .1)
growsvg("rs", "#FF4D6D", 9); growline("rs", [TOWN["Ringas"], (27.48, 75.33), SK], wt(3, "Sikar") - .1, .8); hide("#rs", S(4) - .1); hide("#rsg", S(4) - .1)
lab("DOUBLING", wp(28.19, 74.78), wt(3, "double") - .1, S(4) - .1, trl, dy=-60, cls="rl")
news("Ringas&ndash;Khatu nayi rail line &middot; Ringas&ndash;Sikar, Churu&ndash;Ratangarh doubling", "Indian Railways &middot; PIB", wt(3, "Ringas") + .2, S(4) - .1)
sfx("whoosh", wt(3, "Ringas"), .25)

# ---------- 4 YAMUNA WATER ----------
tyw = zoom(S(4) - .1, (wp(28.10, 75.20), 24000), 1.0)
growsvg("yw", "#2FA8FF", 14); growline("yw", [(29.20, 76.40), (28.80, 76.00), (28.45, 75.70), JH], S(4) + .1, 1.2); hide("#yw", S(5) - .1); hide("#ywg", S(5) - .1)
lab("YAMUNA KA PAANI &darr;", wp(29.00, 76.15), S(4) + .4, S(5) - .1, tyw, dy=0, cls="rl blue")
J.append(f'tl.fromTo("#alw", {{fillOpacity:0}}, {{fillOpacity:.35, duration:.5, yoyo:true, repeat:3, immediateRender:false}}, {S(4) + 1.2:.2f});')
news("&#8377;32,000 Cr: Yamuna ka paani Sikar, Jhunjhunu, Churu tak", "Rajasthan Budget 2026&ndash;27", S(4) + .1, S(5) - .1)

# ---------- 5 HAVELIS ----------
thv = zoom(S(5) - .1, (wp(27.98, 75.12), 9000), 1.0)
for n_, (nm_, pp_, dy_) in enumerate((("MANDAWA", TOWN["Mandawa"], -60), ("NAWALGARH", TOWN["Nawalgarh"], 60), ("FATEHPUR", TOWN["Fatehpur"], 60), ("RAMGARH", TOWN["Ramgarh Shekhawati"], -60))):
    tq = S(5) + .3 + n_ * .25; circ(wp(*pp_), tq, S(6) - .1, 3 * PXKM, "#FFC42E"); lab(nm_, wp(*pp_), tq + .1, S(6) - .1, thv, dy=dy_, cls="tg gold lg"); sfx("pop", tq, .15)
news("&#8377;200 Cr: 660+ havelis ka kayakalp", "Rajasthan Budget 2026&ndash;27", S(5) + .1, S(6) - .1)
H.append('<div class="mp" id="hms">&#127968; HERITAGE HOMESTAY DEMAND</div>'); show("#hms", wt(5, "homestay") - .2, S(6) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')

# ---------- 6 KHATU + SALASAR + COACHING ----------
tfa = zoom(S(6) - .1, (wp(27.55, 75.05), 9500), 1.0)
KH = TOWN["Khatu Shyam Ji"]; SL = TOWN["Salasar"]; PP = TOWN["Piprali Road, Sikar"]
mark(wp(*KH), wt(6, "Khatu"), S(7) - .1, "mk_kh"); lab("KHATU SHYAM JI", wp(*KH), wt(6, "Khatu"), S(7) - .1, tfa, dy=-64, cls="big")
mark(wp(*SL), wt(6, "Salasar"), S(7) - .1, "mk_sl"); lab("SALASAR BALAJI", wp(*SL), wt(6, "Salasar"), S(7) - .1, tfa, dy=-64, cls="big")
mark(wp(*PP), wt(6, "coaching"), S(7) - .1, "mk_pp"); lab("SIKAR &middot; COACHING HUB", wp(*PP), wt(6, "coaching"), S(7) - .1, tfa, dy=64, cls="big")
tbt = zoom(wt(6, "BITS") - .4, (wp(28.00, 75.30), 14000), .9)
mark(wp(*TOWN["Pilani"]), wt(6, "BITS"), S(7) - .1, "mk_bt"); lab("BITS PILANI", wp(*TOWN["Pilani"]), wt(6, "BITS"), S(7) - .1, tbt, dy=-64, cls="big")
H.append('<div class="mp" id="hdd">HOTEL &middot; DHARAMSHALA &middot; HOSTEL &middot; RENT</div>'); show("#hdd", wt(6, "hotel") - .2, S(7) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
sfx("sparkle", wt(6, "Khatu"), .25)

# ---------- 7 KHETRI COPPER ----------
tkt = zoom(S(7) - .1, (wp(28.00, 75.75), 6000), 1.0)
KT = TOWN["Khetri"]
mark(wp(*KT), wt(7, "Khetri"), S(8) - .1, "mk_kt"); lab("KHETRI &middot; HINDUSTAN COPPER", wp(*KT), wt(7, "Khetri"), S(8) - .1, tkt, dy=-64, cls="big")
news("Khetri copper: utpadan double karne ki taiyari &middot; Chandmari mine ko clearance", "Hindustan Copper &middot; 2026", S(7) + .1, S(8) - .1)
shade("Jhunjhunu", wt(7, "Khetri") - .1, S(8), .25)

# ---------- 8 RATES + INVESTMENT ----------
trt = zoom(S(8) - .1, (wp(27.95, 75.10), 22000), 1.0)
H.append('<div class="r3" id="r3"><small>PLOT RATE &middot; PER GAJ &middot; LAGBHAG</small>'
         '<div class="r" id="ra"><b>SIKAR</b><i>&#8377;20&ndash;40K</i></div>'
         '<div class="r" id="rb"><b>JHUNJHUNU</b><i>&#8377;15&ndash;35K</i></div>'
         '<div class="r" id="rc"><b>CHURU</b><i>&#8377;12&ndash;30K</i></div></div>')
show("#r3", S(8) + .1, wt(8, "Investment") - .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35, ease:"power3.out"')
for k_, nm_ in (("ra", "Sikar"), ("rb", "Jhunjhunu"), ("rc", "Churu")):
    show("#" + k_, wt(8, nm_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3, ease:"power3.out"'); shade(nm_, wt(8, nm_) - .1, wt(8, "Investment"), .3); sfx("click-soft", wt(8, nm_), .2)
names(True, S(8) + .1); names(False, wt(8, "Investment") - .2)
tinv = wt(8, "Investment") - .1
H.append('<div class="why inv" id="inv"><b>INVESTMENT OPPORTUNITY</b><div class="r" id="iv0">&#10003; EXPRESSWAY EXITS &middot; PALSANA, RINGAS</div><div class="r" id="iv1">&#10003; KHATU &middot; CHURU: SALASAR, RATANGARH</div><div class="r" id="iv2">&#10003; CHIRAWA 4-LANE &middot; HERITAGE BELT</div><div class="warn">&#9888; KAGAZ JAANCH KE HI</div></div>')
show("#inv", tinv, S(9) - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("impact-bass-1", wt(8, "Investment"), .25)
for n_, kw_ in ((0, "Palsana"), (1, "Salasar"), (2, "Chirawa")): show(f"#iv{n_}", wt(8, kw_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3')
INV = [('PALSANA', TOWN["Palsana"], ("Palsana", 1), -55, -60), ('RINGAS', TOWN["Ringas"], ("Ringas", 1), 55, 60), ('KHATU', KH, ("Khatu", 1), 55, -60), ('SALASAR', SL, ("Salasar", 1), -55, 0), ('RATANGARH', TOWN["Ratangarh"], ("Ratangarh", 1), -55, 0),
       ('CHIRAWA', TOWN["Chirawa"], ("Chirawa", 1), -55, 0), ('MANDAWA', TOWN["Mandawa"], ("Mandawa", 1), -55, 0), ('NAWALGARH', TOWN["Nawalgarh"], ("Nawalgarh", 1), 55, 0)]
tiv = zoom(tinv, (wp(27.80, 75.05), 17500), 1.0)
for n_, (nm_, pp_, kw_, dy_, dx_) in enumerate(INV):
    tt_ = max(tiv, wt(8, *kw_)); q_ = wp(*pp_); w_ = cam_at(tiv + .1)[1]
    circ(q_, tt_, S(9) - .1, w_ / 30, "#3CE65A"); lab(nm_, (q_[0] + dx_ * w_ / 1080, q_[1]), tt_ + .1, S(9) - .1, tiv, dy=dy_, cls="gl"); sfx("pop", tt_, .15)
show("#inv .warn", wt(8, "kagaz") - .1, None, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3')
H.append('<div class="ind" id="ind3">Plot asking prices (listings, 2026) &middot; registry rate alag ho sakta hai</div>'); show("#ind3", S(8) + .1, S(9) - .1, "{opacity:0}", "opacity:1, duration:.3")

H.append('<div id="teaser">&#9889; END MEIN: KAHAN INVEST KAREIN?</div>')
J.append(f'tl.set("#teaser", {{top:300, scale:.82}}, 0); tl.fromTo("#teaser", {{opacity:0, y:-12}}, {{opacity:1, y:0, duration:.4, immediateRender:false}}, {ta - .1:.2f}); tl.fromTo("#teaser", {{boxShadow:"0 0 0px rgba(60,230,90,0)"}}, {{boxShadow:"0 0 26px rgba(60,230,90,.9)", duration:.4, yoyo:true, repeat:3, ease:"sine.inOut", immediateRender:false}}, {ta + .2:.2f});')
J.append(f'tl.to("#teaser", {{opacity:0, duration:.35}}, {wt(1, "Jaipur") - .45:.2f});')
# ---------- hook: INVEST neon + preview of the investment spots ----------
tE = max(FDX + .3, wt(0, "end") - .05)
H.append('<div id="neon">INVEST</div>')
J.append(f'tl.to("#title", {{opacity:0, scale:.9, duration:.3}}, {tE - .05:.2f});')
J.append(f'tl.fromTo("#neon", {{opacity:0}}, {{opacity:1, duration:.06, yoyo:true, repeat:5, immediateRender:false}}, {tE:.2f}); tl.set("#neon", {{opacity:1}}, {tE + .4:.2f}); tl.fromTo("#neon", {{textShadow:"0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246"}}, {{textShadow:"0 0 18px #FF5A6A,0 0 50px #FF3246,0 0 110px #FF3246", duration:.45, yoyo:true, repeat:5, ease:"sine.inOut", immediateRender:false}}, {tE + .4:.2f}); tl.to("#neon", {{opacity:0, duration:.35}}, {ta - .3:.2f});')
sfx("impact-bass-1", tE, .4)
HV = (wp(27.70, 75.20), 15000); CAMS.insert(1, (round(tE + .1, 2), .7, HV[0], HV[1]))
for n_, (nm_, pp_, _, dy_, dx_) in enumerate(INV):
    tq = tE + .5 + n_ * .16
    circ(wp(*pp_), tq, ta - .1, HV[1] / 30, "#3CE65A")
    q_ = wp(*pp_); lab(nm_.replace(" &middot; ", " "), (q_[0] + dx_ * HV[1] / 1080, q_[1]), tq + .1, ta, tE + 1.0, dy=dy_, cls="gl"); sfx("pop", tq, .15)
# ---------- photo thumbnails ----------
def tnp(k, img, t1, t2, side="r", top=320, pos="center"):
    H.append(f'<div class="tn {side}" id="tn_{k}" style="top:{top}px"><div class="im" style="background-image:url(assets/img/{img});background-position:{pos}"></div></div>')
    show(f"#tn_{k}", t1, t2, "{opacity:0, scale:.8}", 'opacity:1, scale:1, duration:.3, ease:"back.out(1.6)"')
tnp("kt", "khatu_temple.jpg", wt(6, "Khatu") + .2, wt(6, "coaching") - .1, "r", 1100)
tnp("co", "coaching.jpg", wt(6, "coaching"), wt(6, "BITS") - .2, "r", 1100, "center 40%")
# ---------- section meter ----------
SECS = [("CONNECTIVITY", S(1) + .4, S(4)), ("DEVELOPMENTS", S(4), S(8)), ("INVESTMENT", S(8), S(9))]
H.append('<div id="meter">' + "".join(f'<div class="sg" id="sg{i}"><i id="sf{i}"></i><s id="sh{i}"></s><u id="bt{i}">&#9889;</u><b>{i + 1}. {n}</b></div>' for i, (n, _, _) in enumerate(SECS)) + '</div>')
J.append(f'tl.fromTo("#meter", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.35, immediateRender:false}}, {S(1) + .4:.2f}); tl.to("#meter", {{opacity:0, duration:.3}}, {S(9) + .6:.2f});')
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
tq9 = zoom(S(9) - .1, (wp(27.85, 75.10), 24000), 1.1)
names(True, S(9))
J.append(f'tl.to("#alw", {{opacity:1, duration:.3}}, {S(9):.2f});')
H.append('<div id="cta"><b>SIKAR, JHUNJHUNU YA CHURU?</b><span class="c">COMMENT KARO</span><span class="s">FOLLOW KARO</span></div>')
show("#cta", S(9), None, "{opacity:0, y:40}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.to("#cta .c", {{scale:1.07, duration:.3, yoyo:true, repeat:3}}, {wt(9, "Comment"):.2f}); tl.to("#cta .s", {{scale:1.1, duration:.3, yoyo:true, repeat:3}}, {wt(9, "follow"):.2f});')
for k_, nm_ in ((0, "Sikar"), (1, "Jhunjhunu"), (2, "Churu")): shade(nm_, wt(9, nm_) - .1, END + 5, .3)
sfx("sparkle", wt(9, "Comment"), .3)

H.append('<div id="credits"><b>CREDITS &amp; SOURCES</b><p>Map data &copy; OpenStreetMap contributors (ODbL)<br>Satellite: Sentinel-2 cloudless 2023 by EOX (CC BY 4.0)<br>Expressway: Rajasthan Patrika &middot; NH-11: NHAI tender<br>Rail: Indian Railways &middot; PIB<br>Yamuna water &amp; havelis: Rajasthan Budget 2026&ndash;27<br>Khetri: Hindustan Copper<br>Plot rates: listing sites (asking prices)<br>Photos: respective owners &middot; graphics indicative</p><i>ASHWILLPOWER</i></div>')
show("#credits", E(9) + .6, None, "{opacity:0}", 'opacity:1, duration:.4')
H.append('<div id="nudge"><span id="ng1"><svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-9.2-8.6C1.3 8.4 3 5 6.3 5c2 0 3.3 1.2 5.7 3.5C14.4 6.2 15.7 5 17.7 5 21 5 22.7 8.4 21.2 11.4 19 15.6 12 20 12 20z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>LIKE</span><span id="ng2"><svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>COMMENT</span><span id="ng3"><svg viewBox="0 0 24 24"><path d="M21 3L10 14M21 3l-7 18-4-7-7-4z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>SHARE</span></div>')
for t0_, t1_ in ((S(1) + 1.6, S(1) + 4.5), (S(5) + .2, S(5) + 3.0), (S(8) + 1.6, S(8) + 4.5)):
    show("#nudge", t0_, t1_, "{opacity:0, y:12}", 'opacity:1, y:0, duration:.35, ease:"power2.out"')
    for k_ in range(3):
        J.append(f'tl.fromTo("#ng{k_+1}", {{scale:1}}, {{scale:1.12, duration:.18, yoyo:true, repeat:1, ease:"sine.inOut", immediateRender:false}}, {t0_ + .5 + k_ * .35:.2f});')
J.insert(0, cam_js())
# ---------- captions ----------
HI = ["Shekhawati", "Jaipur", "Delhi-Haryana", "Hisar", "Bikaner", "Kotputli-Kishangarh", "4-lane", "Ringas", "Khatu Shyam ji", "double", "Yamuna", "32,000 crore", "660", "200 crore", "homestay", "Salasar Balaji", "1 lakh", "BITS", "Khetri", "Hindustan Copper", "20 se 40 hazaar", "Investment", "Palsana", "Ratangarh", "Chirawa", "Mandawa-Nawalgarh", "kagaz jaanch", "Comment", "follow"]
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
H.append('<div id="cred">Map: &copy; OpenStreetMap contributors (ODbL) &middot; Sentinel-2 cloudless (EOX) &middot; locations &amp; village dots indicative &middot; sources: Railways, RIICO, Patrika, ANI, news reports</div>')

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
.pj{position:absolute;left:50px;right:50px;top:200px;z-index:16;display:flex;flex-direction:column;gap:22px}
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
.thumb{position:absolute;left:40px;top:1090px;width:300px;opacity:0;z-index:16;padding:6px 6px 10px;border-radius:10px;background:rgba(6,10,18,.94);border:2px solid #fff;box-shadow:0 14px 36px rgba(0,0,0,.6);text-align:center}
.thumb .im{height:250px;border-radius:6px;background-size:cover;background-position:center}.thumb b{display:block;margin-top:8px;font:400 28px/1 Anton;color:#fff}.thumb span{display:block;margin-top:4px;font:900 16px Mont;color:#FFC42E;letter-spacing:.06em}
#credits{position:absolute;inset:0;z-index:60;opacity:0;background:#05070b;padding:300px 70px 0;text-align:center}#credits b{display:block;font:400 72px/1 Anton;color:#FFC42E;letter-spacing:.04em}#credits p{margin-top:40px;font:700 28px/1.75 Mont;color:#e8e8e8}#credits i{display:block;margin-top:60px;font:900 30px Mont;font-style:normal;letter-spacing:.3em;color:#3FE0FF}
.why.inv{border-color:#3CE65A}.why.inv b{font-size:76px;color:#3CE65A}.why .warn{margin-top:14px;display:inline-block;padding:6px 16px;border-radius:6px;background:#FF4D6D;color:#fff;font:900 26px Mont;letter-spacing:.08em;opacity:0}
.ml.gl{padding:5px 14px;border-radius:4px;background:#3CE65A;color:#06101c;font:400 36px/1 Anton;letter-spacing:.03em;box-shadow:0 6px 16px rgba(0,0,0,.6)}
#title{position:absolute;left:0;right:0;top:300px;text-align:center;z-index:34}#title span{display:block;font:400 230px/1 Anton;color:#FF3246;text-shadow:0 8px 40px rgba(0,0,0,.8);opacity:0}
#title b{display:block;font:400 120px/1 Anton;color:#fff;letter-spacing:.04em;opacity:0}#title i{display:inline-block;margin-top:18px;padding:10px 30px;border-radius:40px;background:#FFC42E;color:#111;font:900 42px Mont;font-style:normal;letter-spacing:.06em;opacity:0}
#grit{position:absolute;inset:0;z-index:4;opacity:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 40%,rgba(0,0,0,.65) 100%),repeating-radial-gradient(circle at 30% 20%,rgba(255,255,255,.025) 0 2px,rgba(0,0,0,0) 2px 5px)}
.tn{position:absolute;top:320px;width:440px;opacity:0;z-index:16;padding:6px;border-radius:10px;background:rgba(6,10,18,.94);border:2px solid #fff;box-shadow:0 14px 36px rgba(0,0,0,.6)}.tn.r{right:40px}.tn.l{left:40px}.tn .im{height:270px;border-radius:6px;background-size:cover;background-position:center}
#nudge{position:absolute;left:0;right:0;top:1322px;margin:0 auto;width:max-content;opacity:0;z-index:33;display:flex;gap:14px}#nudge span{display:inline-flex;align-items:center;gap:8px;padding:7px 16px;border-radius:30px;border:1.5px solid rgba(255,255,255,.75);background:rgba(0,0,0,.18);color:#fff;font:800 20px Mont;letter-spacing:.12em;text-shadow:0 1px 4px rgba(0,0,0,.6)}#nudge svg{width:22px;height:22px;filter:drop-shadow(0 1px 3px rgba(0,0,0,.6))}
#meter{position:absolute;left:40px;right:40px;top:222px;z-index:40;display:flex;gap:10px;opacity:0}
#meter .sg{flex:1;position:relative;height:56px;border-radius:10px;border:2px solid rgba(255,255,255,.35);background:rgba(6,10,18,.82);overflow:hidden;display:flex;align-items:center;justify-content:center}
#meter .sg i{position:absolute;left:0;top:0;bottom:0;width:100%;background:linear-gradient(90deg,rgba(255,212,0,.25),rgba(255,212,0,.55));transform-origin:0 50%;transform:scaleX(0)}
#meter .sg s{position:absolute;top:0;bottom:0;left:0;width:40%;opacity:0;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));text-decoration:none}#meter .sg u{position:absolute;left:10px;top:50%;translate:0 -50%;font-size:24px;text-decoration:none;opacity:0;filter:drop-shadow(0 0 6px #FFD400)}#meter .sg b{position:relative;font:900 21px Mont;letter-spacing:.08em;color:rgba(255,255,255,.6)}
.chap{position:absolute;left:0;right:0;top:760px;margin:0 auto;width:max-content;z-index:41;opacity:0;text-align:center;padding:18px 44px 22px;border-radius:14px;background:rgba(6,10,18,.9);border:3px solid #FFD400;box-shadow:0 0 40px rgba(255,212,0,.35)}
.chap small{display:block;font:900 26px Mont;letter-spacing:.2em;color:#FFD400}.chap b{display:block;margin-top:4px;font:400 96px/1 Anton;color:#fff;letter-spacing:.03em}
#teaser{position:absolute;left:0;right:0;top:700px;margin:0 auto;width:max-content;z-index:42;opacity:0;padding:12px 28px;border-radius:40px;background:rgba(6,10,18,.88);border:2.5px solid #3CE65A;color:#fff;font:900 34px Mont;letter-spacing:.04em}
#neon{position:absolute;left:0;right:0;top:300px;text-align:center;z-index:42;opacity:0;font:400 230px/1 Anton;letter-spacing:.06em;color:#FFD6DA;-webkit-text-stroke:3px #FF3246;text-shadow:0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246}
.tn{width:520px!important}.tn .im{height:320px!important}
#cta{position:absolute;left:60px;right:60px;top:560px;opacity:0;text-align:center;z-index:22}#cta b{display:block;padding:26px;border-radius:8px;background:rgba(6,10,18,.95);border:2px solid #FFC42E;color:#fff;font:400 92px/1.05 Anton}
#cta span{display:inline-block;margin-top:26px;padding:14px 34px;border-radius:6px;font:900 42px Mont;letter-spacing:.18em}#cta .c{background:#FFC42E;color:#111}#cta .s{margin-left:18px;background:#3FE0FF;color:#06101c}
.cp{position:absolute;left:40px;right:40px;top:1470px;text-align:center;opacity:0;z-index:35}
.ml.tg.lg{font-size:30px;padding:6px 14px}.ml.rl.green{background:#3CE65A}
.uda{position:absolute;left:60px;right:60px;top:300px;opacity:0;z-index:16;padding:16px 26px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #2F8CFF}.uda small{display:block;font:900 24px Mont;letter-spacing:.14em;color:#7FB6FF}.uda div{display:flex;align-items:baseline;gap:16px}.uda b{font:400 120px/1 Anton;color:#fff}.uda span{font:900 34px Mont;color:#fff;letter-spacing:.1em}.uda i{margin-left:auto;padding:6px 14px;border-radius:6px;background:#FFC42E;color:#111;font:900 28px Mont;font-style:normal}
#cta{top:330px!important}#cta span{font-size:34px!important}#cta b{font-size:64px!important}#rate b{font-size:118px}
.hdl{position:absolute;left:50px;right:50px;opacity:0;z-index:18;padding:14px 22px 12px;border-radius:12px;background:#fff;box-shadow:0 18px 44px rgba(0,0,0,.65);border-left:10px solid #E8202A}.hdl u{display:inline-block;text-decoration:none;padding:3px 10px;border-radius:4px;background:#E8202A;color:#fff;font:900 20px Mont;letter-spacing:.12em}.hdl b{display:block;margin-top:8px;font:800 34px/1.18 Mont;color:#111}.hdl i{display:block;margin-top:6px;font:700 19px Mont;font-style:normal;color:#666}
.r3{position:absolute;left:60px;right:60px;top:300px;opacity:0;z-index:16;padding:16px 26px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #FFC42E}.r3 small{display:block;font:900 24px Mont;letter-spacing:.14em;color:#3FE0FF;margin-bottom:6px}.r3 .r{opacity:0;display:flex;justify-content:space-between;align-items:baseline;padding:8px 4px;border-bottom:1px solid rgba(255,255,255,.12)}.r3 b{font:400 52px/1 Anton;color:#fff}.r3 i{font:400 56px/1 Anton;font-style:normal;color:#FFC42E}
.ml.tg.lg{font-size:30px;padding:6px 14px}.ml.tg.gold{border-color:#FFC42E}.ml.rl.blue{background:#2F8CFF;color:#fff}
#cta{top:330px!important}#cta b{font-size:64px!important}#cta span{font-size:34px!important}
#title span{font-size:170px!important}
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
