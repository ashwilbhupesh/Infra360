"""Udaipur real estate / infra reel — satellite map tour. Text preview until rec/phrases.json exists."""
import json, math, os
P = "proj"
LINES = [
    "Chaliye, Udaipur ka real estate samajhte hain, aur end mein bataunga kahan invest karna sahi rahega.",
    "Udaipur se 6 highways bahar jaate hain: Nathdwara, Chittorgarh, Salumbar, Ahmedabad, Jhadol aur Pindwara.",
    "Debari se Kaya tak 6-lane greenfield bypass, aur Kaya se Kavita tak 30 km ka ring road prastavit hai.",
    "Dabok airport ka naya terminal 680 ki jagah 2,050 passengers sambhalega, aur Ahmedabad tak broad gauge aur Jaipur ke liye Vande Bharat bhi hai.",
    "Udaipur mein saal ke lagbhag 20 lakh desi aur 1.6 lakh videshi tourist aate hain, aur destination weddings se hotel aur resort ki demand badh rahi hai.",
    "Hindustan Zinc aur Madri, Sukher, Kaladwas jaise industrial areas se rozgaar milta hai.",
    "2023 mein UIT bana UDA, aur ab iske daayre mein 206 gaon hain, Girwa, Badgaon, Mavli aur Vallabhnagar tak.",
    "Nagar Nigam mein bhi 55 saal baad 34 naye gaon jude, yaani shehar tezi se bahar fail raha hai.",
    "Udaipur shehar mein plot ke rate lagbhag 30,000 se 65,000 rupaye per gaj hain, area ke hisaab se. Log Bhuwana aur Hiran Magri ki taraf ja rahe hain, kyunki wahan rate tezi se badhe hain. Investment ke liye ring road ke paas, Kaladwas, Sukher aur airport road dekhiye, lekin kagaz jaanch ke hi.",
    "Aapke hisaab se kaunsa road sabse tez badhega? Comment mein number likho. Part 2 mein Udaipur shehar area-wise samjhaunga, follow karo.",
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
PXKM = 256 * 2 ** 13 / 40075 / math.cos(math.radians(24.6))
KX = 101.1
def km(a, b): return math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * KX)
SVG, H, J, SFX = [], [], [], []
def sfx(n, t, v=.3): SFX.append(f'<audio id="sx{len(SFX)}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.2f}" data-duration="2" data-track-index="{20 + len(SFX)}" data-volume="{v}"></audio>')
def pd(pts, close=False): return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + (" Z" if close else "")
BLUE, GOLD, CYAN = "#2F8CFF", "#FFC42E", "#3FE0FF"
TM = json.load(open("tiles_meta.json")); TOWN = json.load(open("towns.json"))
ALW = (24.5854, 73.7125); CW = wp(*ALW)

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
V_DIST = (wp(24.50, 73.75), 15500); V_CITY = (wp(24.59, 73.71), 2000)
INIT = (wp(24.50, 73.75), 15500); CAMS = [(0, 0, INIT[0], INIT[1])]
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

# ---------- 0 HOOK: Udaipur neon outline ----------
FDX = float(open("rec/face_dur.txt").read()) if os.path.exists("rec/face_dur.txt") else 0
ta = round(max(S(1) - .2, FDX + 1.0), 2)
J.append(f'tl.set("#dimal", {{opacity:0}}, 0); tl.to("#dimal", {{opacity:1, duration:.5}}, {ta - .5:.2f}); tl.set("#rajl", {{opacity:0}}, 0);')
J.append(f'tl.fromTo("#alw", {{opacity:0}}, {{opacity:1, duration:.4, immediateRender:false}}, {ta - .2:.2f});')
H.append('<div id="title"><span>UDAIPUR</span><b>REAL ESTATE</b></div><div id="grit"></div>')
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
J.append(f'tl.set("#rail", {{opacity:1}}, {tr_:.2f}); tl.fromTo("#rail .rw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.9, ease:"power1.inOut", immediateRender:false}}, {tr_:.2f}); tl.to("#rail .rw", {{strokeWidth:3, opacity:.6, duration:.4}}, {wt(1, "Ahmedabad") - .2:.2f});')
J.append(f'tl.to(".tnm", {{opacity:.55, duration:.3}}, {wt(1, "Ahmedabad") - .2:.2f});')
def shade(nm, t, until, op=.42):
    if nm not in TEH: return
    k = list(TEH).index(nm) + 1
    J.append(f'tl.fromTo("#th_{nm.replace(" ", "_")}", {{fillOpacity:0}}, {{fillOpacity:{op}, duration:.3, immediateRender:false}}, {t:.2f}); tl.to("#th_{nm.replace(" ", "_")}", {{fillOpacity:0, duration:.3}}, {until - .3:.2f});')
    J.append(f'tl.fromTo("#tnames text:nth-child({k})", {{fill:"#fff"}}, {{fill:"#FFD400", duration:.2, immediateRender:false}}, {t:.2f}); tl.to("#tnames text:nth-child({k})", {{fill:"#fff", duration:.2}}, {until - .2:.2f});')
def names(on, t): J.append(f'tl.to("#tnames", {{opacity:{1 if on else 0}, duration:.3}}, {t:.2f});')

# ---------- 1 ROADS: 6 highways out of Udaipur (district view) ----------
tc = zoom(S(1) - .1, (wp(24.50, 73.72), 19000), 1.2)
DEST = {"n": ("1 NATHDWARA", TOWN["Nathdwara"]), "ne": ("2 CHITTORGARH", TOWN["Chittorgarh"]), "se": ("3 SALUMBAR", TOWN["Salumber"]),
        "s": ("4 AHMEDABAD", TOWN["Ahmedabad"]), "sw": ("5 JHADOL", (24.415, 73.491)), "w": ("6 PINDWARA", TOWN["Pindwara"])}
GROUPS = [("n", "NH58", lambda b: b < 40 or b > 345, wt(1, "Nathdwara"), True),
          ("ne", "NH48", lambda b: 40 < b < 110, wt(1, "Chittorgarh"), True),
          ("se", "SH32", lambda b: 125 < b < 195, wt(1, "Salumbar"), False),
          ("s", "NH48", lambda b: 160 < b < 225, wt(1, "Ahmedabad"), False),
          ("sw", "NH58", lambda b: 200 < b < 262, wt(1, "Jhadol"), False),
          ("w", "NH27", lambda b: 262 < b < 340, wt(1, "Pindwara"), False)]
RLAB = {}
for g, ref, sec, t0, nk in GROUPS:
    dn, dp = DEST[g]; rmax = min(km(dp, ALW) + 4, 96)
    segs = ways(ref, sec, rmax, nk)
    kept = []
    for dk, pts in sorted(segs, key=lambda x: -len(x[1])):
        m_ = pts[len(pts) // 2]
        if all(min(km(m_, q) for q in kp[::3]) > .6 for _, kp in kept): kept.append((dk, pts))
    segs = kept
    SVG.append(f'<g id="rd_{g}" class="rdg" style="opacity:0">' + "".join(f'<path class="rd" pathLength="1" d="{pd([wp(*q) for q in pts])}" style="fill:none;stroke:{GOLD};stroke-width:9;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 6px {GOLD})" data-d="{dk:.1f}"/>' for dk, pts in segs) + '</g>')
    t0 = max(t0 - .15, tc)
    J.append(f'tl.set("#rd_{g}", {{opacity:1}}, {t0:.2f}); document.querySelectorAll("#rd_{g} .rd").forEach(e=>{{ const d=+e.dataset.d; tl.fromTo(e, {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.3, ease:"none", immediateRender:false}}, {t0:.2f} + d/{rmax:.0f}*.9); }});')
    J.append(f'tl.to("#rd_{g} .rd", {{strokeWidth:5, opacity:.6, duration:.4}}, {S(2) - .1:.2f}); tl.to("#rd_{g}", {{opacity:0, duration:.4}}, {S(4) - .2:.2f});')
    if km(dp, ALW) > 92 and segs:
        far = max((q for _, pts in segs for q in pts if km(q, ALW) < 92), key=lambda q: km(q, ALW))
        bb = (math.degrees(math.atan2((dp[1] - ALW[1]) * KX, (dp[0] - ALW[0]) * 111)) + 360) % 360
        dn = dn + " " + ["&uarr;", "&nearr;", "&rarr;", "&searr;", "&darr;", "&swarr;", "&larr;", "&nwarr;"][int((bb + 22.5) // 45) % 8]; dp = far
    RLAB[g] = (dn, dp)
    circ(wp(*dp), t0 + .1, S(2) + .1, 7 * PXKM)
    lab(dn, wp(*dp), t0 + .3, S(2) + .1, tc, dy={"n": -110, "w": -70, "ne": 60, "s": 70, "se": 70, "sw": 70}[g], cls="big")
    sfx("click-soft", t0, .18); sfx("pop", t0 + .5, .2)
shade("Mavli", wt(1, "Chittorgarh") - .1, wt(1, "Salumbar")); shade("Jhadol", wt(1, "Jhadol") - .1, wt(1, "Pindwara")); shade("Gogunda", wt(1, "Pindwara") - .1, S(2))
J.append(f'tl.to("#alw", {{opacity:.5, duration:.3}}, {S(1):.2f});')

# ---------- 2 BYPASS + RING ROAD (city edge) ----------
KAYA = (24.464, 73.649); KAV = (24.679, 73.649); DEB = TOWN["Debari"]
tby = zoom(S(2) - .1, (wp(24.57, 73.71), 3300), 1.1)
names(False, S(2) - .2)
BYP = [DEB, (24.575, 73.792), (24.535, 73.772), (24.500, 73.735), (24.478, 73.690), KAYA]
RRD = [KAYA, (24.500, 73.615), (24.550, 73.598), (24.600, 73.600), (24.645, 73.615), KAV]
SVG.append(f'<path id="byp" pathLength="1" d="{pd([wp(*q) for q in BYP])}" style="fill:none;stroke:#3CE65A;stroke-width:11;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px #3CE65A);opacity:0"/>')
SVG.append(f'<path id="rrd" pathLength="1" d="{pd([wp(*q) for q in RRD])}" style="fill:none;stroke:#FF5FD2;stroke-width:10;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px #FF5FD2);opacity:0"/>')
SVG.append(f'<path id="rrd2" d="{pd([wp(*q) for q in RRD])}" style="fill:none;stroke:#fff;stroke-width:3;stroke-dasharray:10 12;vector-effect:non-scaling-stroke;opacity:0"/>')
tb1 = max(tby - .3, wt(2, "Debari") - .1); tr1 = wt(2, "Kavita") - .4
draw("#byp", tb1, 1.1); draw("#rrd", tr1, 1.2, "power1.inOut"); show("#rrd2", tr1 + 1.1, S(4) - .2, "{opacity:0}", "opacity:.9, duration:.3")
J.append(f'tl.to("#byp", {{strokeWidth:6, opacity:.8, duration:.4}}, {S(3) - .1:.2f}); tl.to("#rrd", {{strokeWidth:6, opacity:.8, duration:.4}}, {S(3) - .1:.2f});')
hide("#byp", S(4) - .2, .4); hide("#rrd", S(4) - .2, .4)
for nm_, pp_, w_, dy_ in (("DEBARI", DEB, "Debari", -60), ("KAYA", KAYA, "Kaya", 60), ("KAVITA", KAV, "Kavita", -60)):
    circ(wp(*pp_), wt(2, w_), S(3) - .1, None, "#FFD400"); lab(nm_, wp(*pp_), wt(2, w_), S(3) - .1, tby, dy=dy_, cls="big"); sfx("pop", wt(2, w_), .2)
lab("BYPASS &middot; DEBARI&ndash;KAYA &middot; 6-LANE", wp(24.52, 73.775), wt(2, "6-lane") - .1, S(3) + .1, tby, dy=0, cls="rl green")
lab("RING ROAD &middot; KAYA&ndash;KAVITA &middot; 30 KM", wp(24.57, 73.598), wt(2, "30") - .1, S(3) + .1, tby, dy=0, cls="rl pinkb")
H.append('<div class="ind" id="indby">Bypass &amp; ring road: prastavit &middot; alignment indicative</div>'); show("#indby", tby, S(3) - .1, "{opacity:0}", "opacity:1, duration:.3")
sfx("whoosh", tb1, .25); sfx("whoosh", tr1, .25)

# ---------- 3 AIRPORT + RAIL ----------
AP = TOWN["Maharana Pratap Airport"]
tap = zoom(S(3) - .1, (wp(24.60, 73.80), 2600), 1.0)
mark(wp(*AP), wt(3, "airport"), wt(3, "Ahmedabad") - .1, "mk_ap"); lab("&#9992; DABOK AIRPORT", wp(*AP), wt(3, "airport"), wt(3, "Ahmedabad") - .1, tap, dy=-64, cls="big")
H.append('<div class="stat" id="aps"><div><b id="apa">680</b><span>PEHLE</span></div><div><b>&rarr;</b><span>&nbsp;</span></div><div><b id="apb">680</b><span>NAYA TERMINAL</span></div></div>')
show("#aps", wt(3, "680") - .2, wt(3, "Ahmedabad") - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); count("apb", 680, 2050, wt(3, "2,050") - .2, .9); sfx("ping", wt(3, "2,050"), .25)
H.append('<div class="ind" id="indap">AAI &middot; peak-hour passenger capacity &middot; terminal under construction</div>'); show("#indap", wt(3, "680") - .2, wt(3, "Ahmedabad") - .1, "{opacity:0}", "opacity:1, duration:.3")
US = TOWN["Udaipur City railway station"]
trl = zoom(wt(3, "Ahmedabad") - .3, (wp(24.30, 73.68), 15000), 1.0)
J.append(f'tl.set("#rail", {{opacity:1}}, {trl - .9:.2f}); tl.set("#rail .rw", {{strokeDashoffset:0}}, {trl - .9:.2f}); tl.fromTo("#rail .rw", {{stroke:"#fff", strokeWidth:3, opacity:.6}}, {{stroke:"#FF4D6D", strokeWidth:9, opacity:1, duration:.4, repeat:3, yoyo:true, immediateRender:false}}, {wt(3, "broad"):.2f}); tl.to("#rail", {{opacity:0, duration:.3}}, {S(4) - .2:.2f});')
lab("BROAD GAUGE &darr; AHMEDABAD", wp(23.95, 73.62), wt(3, "broad") - .1, S(4) - .1, trl, dy=0, cls="rl white")
H.append('<div class="mp" id="vbj">VANDE BHARAT &middot; UDAIPUR &harr; JAIPUR</div>'); show("#vbj", wt(3, "Vande") - .2, S(4) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
sfx("whoosh", tap, .25); sfx("whoosh", wt(3, "broad"), .25)

# ---------- 4 TOURISM + WEDDINGS ----------
CP = TOWN["City Palace, Udaipur"]; LP = TOWN["Lake Pichola"]; FS = TOWN["Fateh Sagar Lake"]
ttr = zoom(S(4) - .1, (wp(24.585, 73.68), 1100), 1.1)
names(False, S(4) - .2); J.append(f'tl.to("#alw", {{opacity:0, duration:.3}}, {S(4):.2f});')
mark(wp(*LP), S(4) + .2, S(5) - .1, "mk_lp"); lab("LAKE PICHOLA", wp(*LP), S(4) + .3, S(5) - .1, ttr, dy=64, cls="big")
mark(wp(*CP), S(4) + .5, S(5) - .1, "mk_cp"); lab("CITY PALACE", wp(*CP), S(4) + .6, S(5) - .1, ttr, dy=-64, cls="big")
mark(wp(*FS), S(4) + .8, S(5) - .1, "mk_fs"); lab("FATEH SAGAR", wp(*FS), S(4) + .9, S(5) - .1, ttr, dy=-64, cls="big")
H.append('<div class="stat" id="tus"><div><b>~20 LAKH</b><span>DESI TOURIST / SAAL</span></div><div><b>1.6 LAKH</b><span>VIDESHI</span></div></div>')
show("#tus", wt(4, "20") - .3, wt(4, "weddings") - .2, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35"); sfx("ping", wt(4, "20"), .25)
H.append('<div class="mp" id="dwd">&#10084; DESTINATION WEDDINGS</div>'); show("#dwd", wt(4, "weddings") - .3, S(5) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')
H.append('<div class="stat one" id="hrd"><div><b>HOTEL + RESORT</b><span>DEMAND BADH RAHI</span></div></div>'); show("#hrd", wt(4, "hotel") - .2, S(5) - .1, "{opacity:0, y:30}", "opacity:1, y:0, duration:.35")
H.append('<div class="ind" id="indtu">Rajasthan Tourism Dept data via Udaipur Times (2025)</div>'); show("#indtu", wt(4, "20") - .3, S(5) - .1, "{opacity:0}", "opacity:1, duration:.3")
sfx("sparkle", wt(4, "weddings"), .25)

# ---------- 5 INDUSTRY / ROZGAAR ----------
SUK = (24.651, 73.710); MD = TOWN["Madri, Udaipur"]; KD = TOWN["Kaladwas"]
tsh = zoom(S(5) - .1, (wp(24.60, 73.745), 2000), 1.0)
EMP = [("HINDUSTAN ZINC &middot; DEBARI", DEB, "Zinc", -56, 0), ("MADRI &middot; RIICO", MD, "Madri", 56, -90), ("SUKHER &middot; RIICO", SUK, "Sukher", -56, 0), ("KALADWAS &middot; RIICO", KD, "Kaladwas", -56, 40)]
for nm_, pp_, w_, dy_, dx_ in EMP:
    circ(wp(*pp_), wt(5, w_), S(6) - .1, 1.0 * PXKM, "#FF8A1E"); q_ = wp(*pp_); lab(nm_, (q_[0] + dx_ * 2000 / 1080, q_[1]), wt(5, w_), S(6) - .1, tsh, dy=dy_, cls="tg orange lg"); sfx("pop", wt(5, w_), .2)
H.append('<div class="mp" id="rzg">&#9881; ROZGAAR KE KENDRA</div>'); show("#rzg", wt(5, "rozgaar") - .3, S(6) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"')

# ---------- 6 UDA 206 GAON ----------
t9 = zoom(S(6) - .1, (wp(24.62, 73.84), 11000), 1.2)
J.append(f'tl.to("#night", {{opacity:.6, duration:.6}}, {S(6) - .1:.2f});')
VIL = json.load(open("vil.json"))["elements"]
cand = sorted([(e["lat"], e["lon"]) for e in VIL if km((e["lat"], e["lon"]), ALW) > 4], key=lambda q: km(q, ALW))[:206]
SVG.append('<g id="vg">' + "".join(f'<circle class="vd{" nn34" if i_ < 34 else ""}" cx="{wp(*q)[0]:.0f}" cy="{wp(*q)[1]:.0f}" r="8" style="fill:#FFD36B;opacity:0;filter:drop-shadow(0 0 6px #FFB020)"/>' for i_, q in enumerate(cand)) + '</g>')
t86 = wt(6, "206") - .3
J.append(f'document.querySelectorAll("#vg .vd").forEach((e,i)=>{{ tl.fromTo(e, {{opacity:0}}, {{opacity:1, duration:.12, immediateRender:false}}, {t86:.2f} + i*.008); }});')
J.append(f'tl.fromTo("#vg .vd", {{opacity:1}}, {{opacity:.45, duration:.35, yoyo:true, repeat:5, stagger:{{each:.003, from:"random"}}, ease:"sine.inOut", immediateRender:false}}, {t86 + 1.9:.2f});')
H.append('<div class="uda" id="uda"><small>UIT &rarr; UDA &middot; 2023</small><div><b id="un">136</b><span>GAON</span><i id="u70">+70 &middot; 2025</i></div></div>')
show("#uda", wt(6, "UDA") - .2, S(7) - .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35')
count("un", 136, 206, t86, 1.0); show("#u70", t86 - .1, None, "{opacity:0, scale:1.4}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("riser", t86 - .2, .25); sfx("ping", t86 + 1.0, .25)
for nm_ in ("Girwa", "Badgaon", "Mavli", "Vallabhnagar"): shade(nm_, wt(6, nm_) - .1, S(7), .3)
names(True, wt(6, "Girwa") - .2); names(False, S(7) - .2)
H.append('<div class="ind" id="ind9">Udaipur Times &middot; Patrika &middot; gaon dots indicative</div>'); show("#ind9", t86, S(8) - .1, "{opacity:0}", "opacity:1, duration:.3")

# ---------- 7 NAGAR NIGAM +34 / city spreading ----------
tnn = zoom(S(7) - .1, (wp(24.59, 73.72), 3200), 1.1)
J.append(f'tl.to("#vg .vd:not(.nn34)", {{opacity:0, duration:.4}}, {S(7):.2f}); tl.to("#vg .nn34", {{opacity:1, duration:.3}}, {S(7):.2f}); tl.fromTo("#vg .nn34", {{attr:{{r:8}}}}, {{attr:{{r:14}}, duration:.4, yoyo:true, repeat:3, immediateRender:false}}, {wt(7, "34"):.2f});')
SVG.append(f'<circle id="shr" cx="{CW[0]:.0f}" cy="{CW[1]:.0f}" r="{2 * PXKM:.0f}" style="fill:none;stroke:{CYAN};stroke-width:6;stroke-dasharray:16 10;vector-effect:non-scaling-stroke;opacity:0;filter:drop-shadow(0 0 10px {CYAN})"/>')
J.append(f'tl.fromTo("#shr", {{opacity:0, attr:{{r:{2 * PXKM:.0f}}}}}, {{opacity:1, attr:{{r:{8 * PXKM:.0f}}}, duration:1.6, ease:"power2.out", immediateRender:false}}, {wt(7, "bahar") - .3:.2f}); tl.to("#shr", {{opacity:0, duration:.4}}, {S(8) - .2:.2f});')
H.append('<div class="nn" id="nn"><b>NAGAR NIGAM: +34 GAON</b><span>55 SAAL BAAD PEHLI BAAR (DEC 2024)</span></div>')
show("#nn", wt(7, "Nagar") - .2, S(8) - .1, "{opacity:0, y:30}", 'opacity:1, y:0, duration:.35'); sfx("impact-bass-1", wt(7, "34"), .25)
H.append('<div class="mp" id="spr">SHEHAR BAHAR FAIL RAHA HAI</div>'); show("#spr", wt(7, "bahar") - .3, S(8) - .1, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("whoosh", wt(7, "bahar"), .25)

# ---------- 8 RATES + WHERE + INVESTMENT ----------
th = zoom(S(8) - .1, (wp(24.59, 73.71), 1700), 1.0)
CHC = wp(24.586, 73.704)
SVG.append(f'<ellipse id="cityhl" cx="{CHC[0]:.0f}" cy="{CHC[1]:.0f}" rx="{4.6*PXKM:.0f}" ry="{5.0*PXKM:.0f}" style="fill:#FFD400;fill-opacity:.22;stroke:#FFD400;stroke-width:6;stroke-dasharray:14 9;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 12px #FFD400);opacity:0"/>')
show("#cityhl", wt(8, "shehar") - .2, wt(8, "Log") + .2, "{opacity:0}", "opacity:1, duration:.35")
lab("UDAIPUR SHEHAR", (CHC[0], CHC[1] - 5.8 * PXKM), wt(8, "shehar"), wt(8, "Log") + .2, th, dy=0, cls="big")
H.append('<div class="rate" id="rate"><small>UDAIPUR SHEHAR &middot; PLOT RATE</small><b>&#8377;<em id="rv">0</em>&ndash;<em id="rv2">0</em></b><span>PER GAJ (SQ YARD) &middot; AREA KE HISAAB SE</span></div>')
show("#rate", S(8) + .1, wt(8, "Log") + .1, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.35, ease:"power3.out"'); count("rv", 0, 30000, wt(8, "30,000") - .7, .9); count("rv2", 0, 65000, wt(8, "30,000") - .5, .9); sfx("ping", wt(8, "65,000"), .25)
BHW = TOWN["Bhuwana, Udaipur"]; HMG = TOWN["Hiran Magri, Udaipur"]
tinv = wt(8, "Investment") - .1
mark(wp(*BHW), wt(8, "Bhuwana"), tinv, "mk_bw"); lab("BHUWANA", wp(*BHW), wt(8, "Bhuwana"), tinv, th, dy=-58, cls="big pink")
mark(wp(*HMG), wt(8, "Hiran"), tinv, "mk_hm"); lab("HIRAN MAGRI", wp(*HMG), wt(8, "Hiran"), tinv, th, dy=58, cls="big pink")
H.append('<div class="hl" id="hlist"><small>LOG YAHAN JA RAHE HAIN</small>'
         '<div class="r" id="h1"><b>BHUWANA</b><i id="y1">&uarr; RATE TEZI SE</i></div>'
         '<div class="r" id="h2"><b>HIRAN MAGRI</b><i id="y2">&uarr; RATE TEZI SE</i></div></div>')
show("#hlist", wt(8, "Log") - .1, tinv, "{opacity:0, y:-30}", 'opacity:1, y:0, duration:.3')
for k_, w_ in (("h1", "Bhuwana"), ("h2", "Hiran")):
    show("#" + k_, wt(8, w_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3, ease:"power3.out"'); sfx("click-soft", wt(8, w_), .2)
for y_ in ("y1", "y2"): show("#" + y_, wt(8, "tezi") - .1, None, "{opacity:0, x:20}", 'opacity:1, x:0, duration:.3')
H.append('<div class="why inv" id="inv"><b>INVESTMENT OPPORTUNITY</b><div class="r" id="iv0">&#10003; RING ROAD KE PAAS</div><div class="r" id="iv1">&#10003; KALADWAS &middot; SUKHER</div><div class="r" id="iv2">&#10003; AIRPORT ROAD</div><div class="warn">&#9888; KAGAZ JAANCH KE HI</div></div>')
show("#inv", tinv, S(9) - .1, "{opacity:0, scale:1.2}", 'opacity:1, scale:1, duration:.3, ease:"back.out(2)"'); sfx("impact-bass-1", wt(8, "Investment"), .25)
for n_, kw_ in ((0, "ring"), (1, "Kaladwas"), (2, "airport")): show(f"#iv{n_}", wt(8, kw_) - .1, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.3')
INV = [('RING ROAD', (24.575, 73.600), ("ring", 1), -62, 60), ('KALADWAS', KD, ("Kaladwas", 1), 62, 0), ('SUKHER', SUK, ("Sukher", 1), -62, 0), ('AIRPORT ROAD', (24.612, 73.850), ("airport", 1), -62, -40)]
tiv = zoom(tinv, (wp(24.59, 73.74), 5200), 1.0)
J.append(f'tl.set("#rrd", {{opacity:.8, strokeDashoffset:0, strokeWidth:6}}, {tiv - .6:.2f}); tl.fromTo("#rrd", {{opacity:0}}, {{opacity:.85, duration:.4, immediateRender:false}}, {tiv - .6:.2f}); tl.to("#rrd", {{opacity:0, duration:.3}}, {S(9) - .2:.2f});')
for n_, (nm_, pp_, kw_, dy_, dx_) in enumerate(INV):
    tt_ = max(tiv, wt(8, *kw_))
    circ(wp(*pp_), tt_, S(9) - .1, None, "#3CE65A")
    q_ = wp(*pp_); w_ = cam_at(tiv + .1)[1]
    lab(nm_, (q_[0] + dx_ * w_ / 1080, q_[1]), tt_ + .15, S(9) - .1, tiv, dy=dy_, cls="gl"); sfx("pop", tt_, .2)
show("#inv .warn", wt(8, "kagaz") - .1, None, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.3')
H.append('<div class="ind" id="ind3">Plot asking prices (Housing.com, Square Yards, 2026) &middot; registry rate alag ho sakta hai</div>'); show("#ind3", S(8) + .1, S(9) - .1, "{opacity:0}", "opacity:1, duration:.3")
J.append(f'tl.to(["#vg"], {{opacity:0, duration:.35}}, {S(8) - .2:.2f}); tl.set(["#vg"], {{visibility:"hidden"}}, {S(8) + .2:.2f});')
J.append(f'tl.to("#night", {{opacity:0, duration:.4}}, {S(8) - .2:.2f});')

# ---------- 9 CTA map: the 6 numbered roads again ----------
tq9 = zoom(S(9) - .1, (wp(24.74, 73.72), 19000), 1.1)
for g, (dn, dp) in RLAB.items():
    J.append(f'tl.set("#rd_{g}", {{opacity:1}}, {S(9):.2f}); tl.set("#rd_{g} .rd", {{strokeDashoffset:0, strokeWidth:7, opacity:.9}}, {S(9):.2f}); tl.fromTo("#rd_{g}", {{opacity:0}}, {{opacity:1, duration:.4, immediateRender:false}}, {S(9):.2f});')
    lab(dn, wp(*dp), S(9) + .3, END + 5, tq9, dy={"n": -110, "w": -70, "ne": 60, "s": 70, "se": 70, "sw": 70}[g], cls="big")
H.append('<div class="ind" id="indq">' + "" + '</div>')
H.append('<div id="teaser">&#9889; END MEIN: KAHAN INVEST KAREIN?</div>')
J.append(f'tl.set("#teaser", {{top:300, scale:.82}}, 0); tl.fromTo("#teaser", {{opacity:0, y:-12}}, {{opacity:1, y:0, duration:.4, immediateRender:false}}, {ta - .1:.2f}); tl.fromTo("#teaser", {{boxShadow:"0 0 0px rgba(60,230,90,0)"}}, {{boxShadow:"0 0 26px rgba(60,230,90,.9)", duration:.4, yoyo:true, repeat:3, ease:"sine.inOut", immediateRender:false}}, {ta + .2:.2f});')
J.append(f'tl.to("#teaser", {{opacity:0, duration:.35}}, {wt(1, "Ahmedabad") - .45:.2f});')
# ---------- hook: INVEST neon + preview of the investment spots ----------
tE = max(FDX + .3, wt(0, "end") - .05)
H.append('<div id="neon">INVEST</div>')
J.append(f'tl.to("#title", {{opacity:0, scale:.9, duration:.3}}, {tE - .05:.2f});')
J.append(f'tl.fromTo("#neon", {{opacity:0}}, {{opacity:1, duration:.06, yoyo:true, repeat:5, immediateRender:false}}, {tE:.2f}); tl.set("#neon", {{opacity:1}}, {tE + .4:.2f}); tl.fromTo("#neon", {{textShadow:"0 0 10px #FF3246,0 0 30px #FF3246,0 0 60px #FF3246"}}, {{textShadow:"0 0 18px #FF5A6A,0 0 50px #FF3246,0 0 110px #FF3246", duration:.45, yoyo:true, repeat:5, ease:"sine.inOut", immediateRender:false}}, {tE + .4:.2f}); tl.to("#neon", {{opacity:0, duration:.35}}, {ta - .3:.2f});')
sfx("impact-bass-1", tE, .4)
HV = (wp(24.60, 73.73), 3200); CAMS.insert(1, (round(tE + .1, 2), .7, HV[0], HV[1]))
for n_, (nm_, pp_, _, dy_, dx_) in enumerate(INV):
    tq = tE + .5 + n_ * .18
    circ(wp(*pp_), tq, ta - .1, HV[1] / 13, "#3CE65A")
    q_ = wp(*pp_); lab(nm_.replace(" &middot; ", " "), (q_[0] + dx_ * HV[1] / 1080, q_[1]), tq + .1, ta, tE + 1.0, dy=dy_, cls="gl"); sfx("pop", tq, .15)
# ---------- photo thumbnails ----------
def tnp(k, img, t1, t2, side="r", top=1000, pos="center", tag=""):
    H.append(f'<div class="tn {side}" id="tn_{k}" style="top:{top}px"><div class="im" style="background-image:url(assets/img/{img});background-position:{pos}"></div>' + (f'<i class="tg2">{tag}</i>' if tag else '') + '</div>')
    show(f"#tn_{k}", t1, t2, "{opacity:0, scale:.8}", 'opacity:1, scale:1, duration:.3, ease:"back.out(1.6)"')
tnp("ap", "airport.jpg", wt(3, "airport") + .2, wt(3, "Ahmedabad") - .1, "l", 1120, "center 60%")
tnp("st", "station.jpg", wt(3, "broad"), S(4) - .1, "r", 380, "center 30%")
tnp("lp", "lake_palace.jpg", S(4) + .3, wt(4, "weddings") - .1, "r", 1120)
tnp("wd", "wedding.jpg", wt(4, "weddings"), S(5) - .1, "r", 1120, "center 40%")
tnp("in", "industry.jpg", wt(5, "Madri") + .1, S(6) - .1, "r", 380, "center 60%", "Representative photo")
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
H.append('<div id="cta"><b>KAUNSA ROAD SABSE TEZ BADHEGA?</b><span class="c">COMMENT MEIN NUMBER LIKHO</span></div>')
show("#cta", wt(9, "kaunsa") - .2, wt(9, "Part") - .1, "{opacity:0, y:40}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.to("#cta .c", {{scale:1.07, duration:.3, yoyo:true, repeat:3}}, {wt(9, "Comment"):.2f});')
sfx("sparkle", wt(9, "number"), .3)
H.append('<div id="p2"><small>PART 2</small><b>UDAIPUR SHEHAR<br>AREA-WISE</b><span>FOLLOW KARO &#128073;</span></div>')
show("#p2", wt(9, "Part") - .1, None, "{opacity:0, scale:1.3}", 'opacity:1, scale:1, duration:.35, ease:"back.out(2)"'); sfx("impact-bass-1", wt(9, "Part"), .3)

H.append('<div id="credits"><b>CREDITS &amp; SOURCES</b><p>Map data &copy; OpenStreetMap contributors (ODbL)<br>Satellite: Sentinel-2 cloudless 2023 by EOX (CC BY 4.0)<br>Bypass &amp; ring road: NHAI &middot; Udaipur Times<br>Airport: AAI &middot; Udaipur Times<br>Tourism: Rajasthan Tourism Dept (via Udaipur Times)<br>UDA &amp; Nagar Nigam: Udaipur Times &middot; Patrika<br>Plot rates: Housing.com &middot; Square Yards (asking prices, 2026)<br>Photos: respective owners &middot; AI images marked &middot; graphics indicative</p><i>ASHWILLPOWER</i></div>')
show("#credits", E(9) + .6, None, "{opacity:0}", 'opacity:1, duration:.4')
H.append('<div id="nudge"><span id="ng1"><svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-9.2-8.6C1.3 8.4 3 5 6.3 5c2 0 3.3 1.2 5.7 3.5C14.4 6.2 15.7 5 17.7 5 21 5 22.7 8.4 21.2 11.4 19 15.6 12 20 12 20z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>LIKE</span><span id="ng2"><svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>COMMENT</span><span id="ng3"><svg viewBox="0 0 24 24"><path d="M21 3L10 14M21 3l-7 18-4-7-7-4z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>SHARE</span></div>')
for t0_, t1_ in ((S(1) + 1.6, S(1) + 4.5), (S(5) + .2, S(5) + 3.0), (S(8) + 1.6, S(8) + 4.5)):
    show("#nudge", t0_, t1_, "{opacity:0, y:12}", 'opacity:1, y:0, duration:.35, ease:"power2.out"')
    for k_ in range(3):
        J.append(f'tl.fromTo("#ng{k_+1}", {{scale:1}}, {{scale:1.12, duration:.18, yoyo:true, repeat:1, ease:"sine.inOut", immediateRender:false}}, {t0_ + .5 + k_ * .35:.2f});')
J.insert(0, cam_js())
# ---------- captions ----------
HI = ["6 highways", "Nathdwara", "Chittorgarh", "Salumbar", "Ahmedabad", "Jhadol", "Pindwara", "6-lane", "30 km", "ring road", "2,050", "broad gauge", "Vande Bharat", "20 lakh", "1.6 lakh", "destination weddings", "Hindustan Zinc", "Madri", "Sukher", "Kaladwas", "UDA", "206 gaon", "34 naye gaon", "55 saal", "bahar fail", "30,000 se 65,000", "Bhuwana", "Hiran Magri", "Investment", "kagaz jaanch", "number likho", "Part 2", "follow"]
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
H.append('<div id="cred">Map: &copy; OpenStreetMap contributors (ODbL) &middot; Sentinel-2 cloudless (EOX) &middot; locations &amp; village dots indicative &middot; sources: AAI, UDA, Railways, Tourism Dept, news reports</div>')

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
#tus b{font-size:96px}
.tn{position:absolute;width:440px;opacity:0;z-index:16;padding:6px;border-radius:10px;background:rgba(6,10,18,.94);border:2px solid #fff;box-shadow:0 14px 36px rgba(0,0,0,.6)}.tn.r{right:40px}.tn.l{left:40px}.tn .im{height:270px;border-radius:6px;background-size:cover;background-position:center}.tn .tg2{position:absolute;right:12px;top:12px;padding:2px 8px;border-radius:4px;background:rgba(0,0,0,.7);font:700 14px Mont;font-style:normal;color:#ddd}
#cta{position:absolute;left:60px;right:60px;top:560px;opacity:0;text-align:center;z-index:22}#cta b{display:block;padding:26px;border-radius:8px;background:rgba(6,10,18,.95);border:2px solid #FFC42E;color:#fff;font:400 92px/1.05 Anton}
#cta span{display:inline-block;margin-top:26px;padding:14px 34px;border-radius:6px;font:900 42px Mont;letter-spacing:.18em}#cta .c{background:#FFC42E;color:#111}#cta .s{margin-left:18px;background:#3FE0FF;color:#06101c}
.cp{position:absolute;left:40px;right:40px;top:1470px;text-align:center;opacity:0;z-index:35}
.cp_x{}
.ml.rl.pinkb{background:#FF5FD2;color:#111}.ml.rl.purple{background:#B57CFF;color:#111}
.ml.tg.lg{font-size:30px;padding:6px 14px}.ml.tg.gold{border-color:#FFC42E}.ml.tg.orange{border-color:#FF8A1E}
.chip{position:absolute;left:40px;top:300px;opacity:0;z-index:20;padding:6px 16px;border-radius:6px;background:#FFC42E;color:#111;font:900 24px Mont;letter-spacing:.12em}
.tabs{position:absolute;left:0;right:0;top:300px;margin:0 auto;width:max-content;opacity:0;z-index:20;display:flex;gap:14px}.tabs span{padding:8px 20px;border-radius:30px;border:2px solid #fff;background:rgba(6,10,18,.85);color:#fff;font:900 28px Mont;letter-spacing:.1em}
.uda{position:absolute;left:60px;right:60px;top:300px;opacity:0;z-index:16;padding:16px 26px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #2F8CFF}.uda small{display:block;font:900 24px Mont;letter-spacing:.14em;color:#7FB6FF}.uda div{display:flex;align-items:baseline;gap:16px}.uda b{font:400 120px/1 Anton;color:#fff}.uda span{font:900 34px Mont;color:#fff;letter-spacing:.1em}.uda i{margin-left:auto;padding:6px 14px;border-radius:6px;background:#FFC42E;color:#111;font:900 28px Mont;font-style:normal}
.nn{position:absolute;left:60px;right:60px;top:1180px;opacity:0;z-index:16;text-align:center;padding:14px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #3CE65A}.nn b{display:block;font:400 64px/1 Anton;color:#3CE65A}.nn span{display:block;margin-top:6px;font:900 24px Mont;color:#fff;letter-spacing:.08em}
.cmp{position:absolute;left:60px;right:60px;top:300px;opacity:0;z-index:16;padding:18px 26px 14px;border-radius:12px;background:rgba(6,10,18,.94);border:2px solid #FFC42E}.cmp .r{display:flex;justify-content:space-between;align-items:baseline;margin-top:8px}.cmp .r span{font:900 26px Mont;color:#fff;letter-spacing:.08em}.cmp .r b{font:400 56px/1 Anton;color:#FFC42E}.cmp > i{display:block;height:12px;margin-top:8px;border-radius:6px;background:#FFC42E;transform-origin:0 50%}.cmp #cb2{background:#9aa3b5}.cmp .r{padding-right:130px}.cmp em{position:absolute;right:20px;top:42px;padding:6px 16px;border-radius:8px;background:#FF3246;color:#fff;font:400 54px/1 Anton;font-style:normal}.cmp small{display:block;margin-top:10px;font:700 17px Mont;color:#aaa}
#cta{top:330px!important}#rate b{font-size:112px}#p2{position:absolute;left:60px;right:60px;top:330px;opacity:0;z-index:22;text-align:center;padding:24px;border-radius:14px;background:rgba(6,10,18,.95);border:3px solid #FF3246;box-shadow:0 0 30px rgba(255,50,70,.5)}#p2 small{display:block;font:900 30px Mont;letter-spacing:.3em;color:#FF3246}#p2 b{display:block;margin-top:6px;font:400 96px/1.02 Anton;color:#fff}#p2 span{display:inline-block;margin-top:14px;padding:10px 26px;border-radius:8px;background:#3FE0FF;color:#06101c;font:900 34px Mont;letter-spacing:.14em}#cta b{font-size:64px!important}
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
