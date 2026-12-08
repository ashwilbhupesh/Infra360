"""Duniya se seekho, Jaipur mein banao · EP01: Singapore MICE -> Jaipur. Cinematic build."""
import json, os, math
P = "proj"
LINES = [
    "Ek chhota sa desh, sirf meetings karwa ke saal mein 15 hazaar crore kamata hai. Jaipur ye usse behtar kar sakta hai. Follow karo.",
    "Singapore ne conferences aur exhibitions ko industry bana diya. Business visitor, tourist se do guna kharch karta hai.",
    "Jaipur mein tourist sirf sardiyon mein aate hain. Par meetings ka koi mausam nahi hota.",
    "Aur Jaipur ke paas JECC Sitapura hai, airport paas mein, aur 2025 ka Meet in India conclave yahin hua.",
    "Ab jo plan bata raha hoon, wo Jaipur ke decision-makers tak pahunchna chahiye. Kisi officer ya industrialist ko jaante ho, unhe ye video bhejo.",
    "Pehla: Jaipur Convention Bureau, jo duniya ke bade conferences ki bidding kare.",
    "Doosra: Rajasthan ka Canton Fair. China mein saal mein do baar duniya bhar ke buyers aate hain, aur poore desh ki factories ko order milte hain. Waise hi JECC mein poore Rajasthan ka maal, aur order seedha Kishangarh, Bhilwara, Jodhpur tak.",
    "Teesra: har expo ke saath factory visit. Buyer Kishangarh ka marble aur Sanganer ki chhapai apni aankhon se dekhe, aur wahin order de.",
    "Chautha: Amer aur Nahargarh pe gala dinner, yaani Meet in a Palace package.",
    "Paanchva: garmi mein events pe incentive, taaki hotel baarah mahine full rahein.",
    "Aur sirf 5,000 naye hotel room bhare, toh har room pe 2 direct aur 8 indirect naukriyan. Yaani lagbhag 50,000 rozgaar.",
    "Badlaav hum hi laayenge. Share karo.",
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
END = round(E(11) + 3.0, 2)
H, J, SFX = [], [], []
def sfx(n, t, v=.3): SFX.append(f'<audio id="sx{len(SFX)}" class="clip" src="assets/sfx/{n}.mp3" data-start="{max(0, t):.2f}" data-duration="2" data-track-index="{20 + len(SFX)}" data-volume="{v}"></audio>')
def show(sel, t, until=None, f="{opacity:0, y:30}", to='opacity:1, y:0, duration:.35, ease:"power3.out"'):
    if until is not None and until < t + .55: until = t + .55
    J.append(f'tl.fromTo("{sel}", {f}, {{{to}, immediateRender:false}}, {t:.2f});')
    if until is not None: J.append(f'tl.to("{sel}", {{opacity:0, duration:.3}}, {until - .3:.2f});')
def fade(sel, t, until, d=.5):
    J.append(f'tl.fromTo("{sel}", {{opacity:0}}, {{opacity:1, duration:{d}, immediateRender:false}}, {t:.2f});')
    if until is not None: J.append(f'tl.to("{sel}", {{opacity:0, duration:{d}}}, {until - d:.2f});')
def count(i, a, b, t, d=.8, pre="", suf=""):
    J.append(f'(function(){{ const e=document.getElementById("{i}"), o={{v:{a}}}; tl.fromTo(o, {{v:{a}}}, {{v:{b}, duration:{d}, ease:"power2.out", immediateRender:false, onUpdate:()=>{{ e.textContent = "{pre}" + Math.round(o.v).toLocaleString("en-IN") + "{suf}"; }}}}, {t:.2f}); }})();')
def img(f): return os.path.exists(f"{P}/assets/img/{f}")
FD = float(open("rec/face_dur.txt").read()) if os.path.exists("rec/face_dur.txt") else 0
T0 = FD
GOLD = "#E9B949"

# ---------- cinematic backdrops (full-bleed photos with Ken Burns) ----------
def bg(i, f, t, until, s0=1.08, s1=1.0, x0=0, x1=0, filt="brightness(.55) saturate(1.1)", pos="center"):
    if img(f): H.append(f'<div class="bg" id="{i}"><div class="ph" style="background-image:url(assets/img/{f});background-position:{pos};filter:{filt}"></div></div>')
    else: H.append(f'<div class="bg" id="{i}"><div class="ph fallback"></div></div>')
    fade(f"#{i}", t, until, .45)
    J.append(f'tl.fromTo("#{i} .ph", {{scale:{s0}, x:{x0}}}, {{scale:{s1}, x:{x1}, duration:{until - t:.2f}, ease:"none", immediateRender:false}}, {t:.2f});')

def chap(i, num, txt, t, until):
    H.append(f'<div class="chap" id="{i}"><small>{num}</small><b>{txt}</b><i></i></div>')
    J.append(f'tl.fromTo("#{i}", {{opacity:0, letterSpacing:"0.6em"}}, {{opacity:1, letterSpacing:"0.12em", duration:.6, ease:"power3.out", immediateRender:false}}, {t:.2f}); tl.fromTo("#{i} i", {{scaleX:0}}, {{scaleX:1, duration:.6, ease:"power3.out", immediateRender:false}}, {t + .1:.2f}); tl.to("#{i}", {{opacity:0, duration:.3}}, {until - .3:.2f});')

def src(txt, t, until):
    i = f"src{len(H)}"
    H.append(f'<div class="src" id="{i}">{txt}</div>'); fade(f"#{i}", t, until, .3)

# ---------- 0 HOOK: Singapore money ----------
# world map opener: Asia -> zoom Singapore -> flight arc -> Jaipur
WM = json.load(open("world_meta.json"))
def wpx(lat, lon):
    n = 2 ** WM["z"] * 256
    return ((lon + 180) / 360 * n - WM["x0"] * 256, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n - WM["y0"] * 256)
sgx, sgy = wpx(1.29, 103.85); jpx, jpy = wpx(26.91, 75.79); cx0, cy0 = wpx(16, 92)
tJ = wt(0, "Jaipur")
H.append(f'<div id="wmap"><div id="wcam"><img src="assets/img/world.jpg"/><svg viewBox="0 0 {WM["W"]} {WM["H"]}" width="{WM["W"]}" height="{WM["H"]}">'
         f'<path id="warc" pathLength="1" d="M{sgx:.0f} {sgy:.0f} Q{(sgx + jpx) / 2 + 60:.0f} {min(sgy, jpy) - 260:.0f} {jpx:.0f} {jpy:.0f}"/>'
         f'<g class="wp" id="wsg" transform="translate({sgx:.0f} {sgy:.0f})"><circle class="pl" r="22"/><circle class="pl2" r="22"/><circle r="9"/><text x="0" y="-34" text-anchor="middle">SINGAPORE</text></g>'
         f'<g class="wp gold" id="wjp" transform="translate({jpx:.0f} {jpy:.0f})"><circle class="pl" r="22"/><circle r="10"/><text x="0" y="-34" text-anchor="middle">JAIPUR</text></g>'
         f'<circle id="plane" r="9" cx="{sgx:.0f}" cy="{sgy:.0f}"/></svg></div><div class="vig"></div></div>')
def wcam(x, y, sc, t, d, cy=990, ease="power2.inOut"):
    J.append(f'tl.to("#wcam", {{x:{540 - x * sc:.0f}, y:{cy - y * sc:.0f}, scale:{sc}, duration:{d:.2f}, ease:"{ease}"}}, {t:.2f});')
J.append(f'tl.set("#wcam", {{transformOrigin:"0 0", x:{540 - cx0 * .95:.0f}, y:{960 - cy0 * .95:.0f}, scale:.95}}, 0); tl.set("#warc", {{strokeDasharray:1, strokeDashoffset:1}}, 0); tl.set("#wjp, #plane", {{opacity:0}}, 0);')
J.append(f'tl.fromTo("#wmap", {{opacity:0}}, {{opacity:1, duration:.4, immediateRender:false}}, {T0:.2f}); tl.to("#wmap", {{opacity:0, duration:.15}}, {tJ:.2f});')
J.append(f'tl.fromTo("#wsg", {{opacity:0, scale:4, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.5, ease:"back.out(2)", immediateRender:false}}, {T0 + .25:.2f});')
J.append(f'tl.fromTo("#wsg .pl", {{scale:1, opacity:.9, transformOrigin:"50% 50%"}}, {{scale:4, opacity:0, duration:1, repeat:8, ease:"power1.out", immediateRender:false}}, {T0 + .3:.2f}); tl.fromTo("#wsg .pl2", {{scale:1, opacity:.9, transformOrigin:"50% 50%"}}, {{scale:4, opacity:0, duration:1, repeat:8, ease:"power1.out", immediateRender:false}}, {T0 + .8:.2f});')
tz = max(T0 + 1.2, tJ - 1.6)
wcam(sgx, sgy, 1.25, T0 + .5, tz - T0 - .5)
J.append(f'tl.to("#warc", {{strokeDashoffset:0, duration:1.1, ease:"power1.inOut"}}, {tz:.2f}); tl.set("#plane", {{opacity:1}}, {tz:.2f}); (function(){{ const p=document.getElementById("warc"), c=document.getElementById("plane"), L=p.getTotalLength(), o={{v:0}}; tl.fromTo(o, {{v:0}}, {{v:1, duration:1.1, ease:"power1.inOut", immediateRender:false, onUpdate:()=>{{ const q=p.getPointAtLength(o.v*L); c.setAttribute("cx", q.x); c.setAttribute("cy", q.y); }}}}, {tz:.2f}); }})();')
wcam((sgx + jpx) / 2, (sgy + jpy) / 2 - 80, .8, tz, .6)
wcam(jpx, jpy, 1.6, tz + .6, tJ - tz - .55, 1000, "power2.in")
J.append(f'tl.fromTo("#wjp", {{opacity:0, scale:3, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2)", immediateRender:false}}, {tz + .9:.2f});')
sfx("whoosh", tz, .35)
H.append('<div id="sgc"><div class="ph" style="background-image:url(assets/img/mbs2.jpg)"></div><b>SINGAPORE</b></div>')
show("#sgc", T0 + 1.0, tz + .2, "{opacity:0, y:40, scale:.9}", 'opacity:1, y:0, scale:1, duration:.4, ease:"back.out(1.6)"')
H.append('<div id="hk"><small>EK CHHOTA SA DESH &middot; SIRF MEETINGS SE</small><div class="num">&#8377;<em id="hkn">0</em><span>CR</span></div><div class="sub">HAR SAAL</div></div>')
show("#hk", T0 + .15, tz + .3, "{opacity:0, scale:1.25}", 'opacity:1, scale:1, duration:.6, ease:"power3.out"')
count("hkn", 0, 15000, wt(0, "15 hazaar") - .9, 1.3)
sfx("riser", T0, .35); sfx("impact-bass-1", wt(0, "15 hazaar"), .45)
src("&#8776; S$2.3 bn MICE tourism receipts, 2025 &middot; Singapore Tourism Board", T0 + .3, tz + .3)
bg("b0j", "hawa.jpg", wt(0, "Jaipur") - .05, S(1) + .3, 1.3, 1.05, 0, 0, "brightness(.6) saturate(1.2) contrast(1.05)")
H.append('<div id="hk2"><b>JAIPUR</b><span>ISSE BEHTAR KAR SAKTA HAI</span></div>')
show("#hk2", wt(0, "Jaipur"), S(1) + .1, "{opacity:0, scale:1.6}", 'opacity:1, scale:1, duration:.4, ease:"expo.out"')
J.append(f'tl.fromTo("#hk2 span", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, immediateRender:false}}, {wt(0, "behtar") - .3:.2f});')
J.append(f'tl.fromTo("#flash", {{opacity:0}}, {{opacity:.9, duration:.06, yoyo:true, repeat:1, immediateRender:false}}, {wt(0, "Jaipur") - .05:.2f});')
sfx("impact-bass-1", wt(0, "Jaipur"), .5)
H.append('<div id="fol"><i>+</i> FOLLOW &middot; #JaipurKaPlan</div>')
show("#fol", wt(0, "Follow") - .2, S(1) + .2, "{opacity:0, scale:.5}", 'opacity:1, scale:1, duration:.35, ease:"back.out(2.5)"'); sfx("pop", wt(0, "Follow"), .3)

# ---------- 1 SINGAPORE: 2x spend ----------
chap("ch1", "SEEKH #1 &middot; SINGAPORE", "MEETINGS = INDUSTRY", S(1), S(2) - .05)
bg("b1", "stbconf.jpg", S(1) - .1, S(2) + .1, 1.0, 1.15, 0, 0, "brightness(.5) saturate(1.15)", "60% center")
H.append('<div id="cmp"><div class="col"><i class="pic" style="background-image:url(assets/img/tourist.jpg)"></i><b>TOURIST</b><div class="bar"><u id="br1"></u></div><em>1&times;</em></div>'
         '<div class="col gd"><i class="pic" style="background-image:url(assets/img/biz.jpg)"></i><b>BUSINESS VISITOR</b><div class="bar"><u id="br2"></u></div><em>2&times;</em></div></div>')
show("#cmp", wt(1, "Business") - .3, S(2) - .05, "{opacity:0, y:80}", 'opacity:1, y:0, duration:.45, ease:"power3.out"')
J.append(f'tl.fromTo("#br1", {{scaleY:0}}, {{scaleY:1, duration:.6, ease:"power2.out", immediateRender:false}}, {wt(1, "tourist") - .2:.2f}); tl.fromTo("#br2", {{scaleY:0}}, {{scaleY:1, duration:.8, ease:"back.out(1.4)", immediateRender:false}}, {wt(1, "do guna") - .3:.2f});')
J.append(f'tl.fromTo("#cmp .gd em", {{scale:3, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2)", immediateRender:false}}, {wt(1, "do guna"):.2f});')
sfx("whoosh", S(1) - .1, .3); sfx("impact-bass-1", wt(1, "do guna"), .35)
src("MICE visitors spend almost 2&times; leisure visitors &middot; STB / MTI Singapore", wt(1, "Business"), S(2) - .05)

# ---------- 2 SEASON CALENDAR ----------
MO = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
SEAS = {0, 1, 2, 9, 10, 11}
bg("b2", "jnight.jpg", S(2) - .1, S(3) + .1, 1.1, 1.0, 40, 0, "brightness(.3) saturate(.8)")
chap("ch2", "JAIPUR KI PROBLEM", "SEASON KA KHEL", S(2), S(3) - .05)
H.append('<div id="cal">' + "".join(f'<div class="m{" s" if n in SEAS else ""}" id="m{n}"><b>{m}</b><i></i></div>' for n, m in enumerate(MO)) + '<div class="lg"><span class="a">&#9679; TOURIST SEASON</span><span class="b">&#9679; HOTEL KHAALI</span></div><div class="all">MEETINGS = 12 MAHINE</div></div>')
show("#cal", S(2) + .1, S(3) - .05, "{opacity:0, y:60}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.fromTo("#cal .m", {{opacity:0, rotationX:-90, transformPerspective:700}}, {{opacity:1, rotationX:0, duration:.35, stagger:.05, ease:"back.out(1.6)", immediateRender:false}}, {S(2) + .2:.2f});')
J.append(f'tl.to("#cal .m.s", {{backgroundColor:"{GOLD}", color:"#111", duration:.25, stagger:.05}}, {wt(2, "sardiyon") - .3:.2f}); tl.to("#cal .m:not(.s)", {{backgroundColor:"rgba(160,20,30,.85)", duration:.25, stagger:.05}}, {wt(2, "sardiyon") + .1:.2f});')
J.append(f'tl.fromTo("#cal .lg", {{opacity:0}}, {{opacity:1, duration:.3, immediateRender:false}}, {wt(2, "sardiyon"):.2f}); tl.to("#cal .lg", {{opacity:0, duration:.2}}, {wt(2, "meetings") - .2:.2f});')
J.append(f'tl.to("#cal .m", {{backgroundColor:"#3FE0FF", color:"#06101c", duration:.2, stagger:.04}}, {wt(2, "meetings"):.2f}); tl.fromTo("#cal .all", {{opacity:0, scale:1.5}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2)", immediateRender:false}}, {wt(2, "mausam") - .2:.2f});')
sfx("click-soft", wt(2, "sardiyon"), .3); sfx("sparkle", wt(2, "meetings"), .35)

# ---------- MAP (satellite, camera moves) ----------
M = json.load(open("sat_meta.json"))
def mp(lat, lon):
    n = 2 ** M["z"] * 256
    return ((lon + 180) / 360 * n - M["x0"] * 256, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n - M["y0"] * 256)
PTS = {"jecc": (26.7828, 75.8270), "air": (26.8242, 75.8122), "hawa": (26.9239, 75.8267), "amer": (26.9855, 75.8513)}
route = json.load(open("tonk.json"))["elements"]
route.sort(key=lambda e: -max(g["lat"] for g in e["geometry"]))
rp = "".join(f'<path class="rt" pathLength="1" d="M{" L".join(f"{mp(g["lat"], g["lon"])[0]:.1f} {mp(g["lat"], g["lon"])[1]:.1f}" for g in e["geometry"])}"/>' for e in route)
ax, ay = mp(*PTS["air"]); jx, jy = mp(*PTS["jecc"])
link = f'<path id="lnk" pathLength="1" d="M{ax:.0f} {ay:.0f} Q{(ax + jx) / 2 + 160:.0f} {(ay + jy) / 2:.0f} {jx:.0f} {jy:.0f}"/>'
import random; random.seed(4)
HT = []
for k in range(14):
    a = k / 14 * 2 * math.pi + random.uniform(-.2, .2); r = random.uniform(70, 170)
    HT.append((jx + r * math.cos(a), jy + r * math.sin(a) * .8))
hot = "".join(f'<g class="ht" transform="translate({x:.0f} {y:.0f})"><rect x="-14" y="-30" width="28" height="30" rx="3"/><path d="M-8 -24h5v5h-5zM3 -24h5v5h-5zM-8 -14h5v5h-5zM3 -14h5v5h-5z" fill="{GOLD}"/></g>' for x, y in HT)
def pin(k, lab, cls=""):
    x, y = mp(*PTS[k]); return f'<g class="pin {cls}" id="pn_{k}" transform="translate({x:.0f} {y:.0f})"><circle class="pl" r="44"/><circle r="18"/><g class="lb"><rect x="26" y="-92" width="{len(lab) * 29 + 44}" height="74" rx="12"/><text x="46" y="-40">{lab}</text></g></g>'
H.append(f'<div id="map"><div id="cam"><img src="assets/img/sat.jpg"/><svg viewBox="0 0 {M["W"]} {M["H"]}" width="{M["W"]}" height="{M["H"]}">{rp}{link}{hot}'
         f'{pin("amer", "AMER")}{pin("hawa", "HAWA MAHAL")}{pin("air", "&#9992; AIRPORT")}{pin("jecc", "JECC SITAPURA", "gold")}</svg></div><div class="vig"></div></div>')
def cam(k, sc, t, d, cx=540, cy=760, ease="power2.inOut"):
    x, y = mp(*PTS[k]) if isinstance(k, str) else k
    J.append(f'tl.to("#cam", {{x:{cx - x * sc:.0f}, y:{cy - y * sc:.0f}, scale:{sc}, duration:{d}, ease:"{ease}"}}, {t:.2f});')
J.append('tl.set("#cam", {transformOrigin:"0 0"}, 0);')
hx, hy = mp(*PTS["hawa"])
J.append(f'tl.set("#cam", {{x:{540 - hx * .62:.0f}, y:{760 - hy * .62:.0f}, scale:.62}}, 0);')
J.append('tl.set("#map .pin, #map .rt, #lnk, #map .ht", {opacity:0}, 0); tl.set("#map .rt, #lnk", {strokeDasharray:1, strokeDashoffset:1}, 0);')
fade("#map", S(3) - .1, S(4) + .05, .4)
chap("ch3", "JAIPUR KE PAAS", "TAIYAARI HAI", S(3), S(3) + 1.6)
J.append(f'tl.to("#pn_hawa, #pn_amer", {{opacity:1, duration:.3, stagger:.1}}, {S(3) + .1:.2f});')
mx, my = (hx + jx) / 2, (hy + jy) / 2
cam((mx, my), .55, S(3) + .1, 1.2)
J.append(f'tl.to("#map .rt", {{opacity:1, strokeDashoffset:0, duration:.9, stagger:.012, ease:"power1.inOut"}}, {S(3) + .3:.2f});')
J.append(f'tl.fromTo("#pn_jecc", {{opacity:0, scale:3, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.45, ease:"back.out(2)", immediateRender:false}}, {wt(3, "JECC") - .1:.2f});')
J.append(f'tl.fromTo("#pn_air", {{opacity:0, y:"-=60"}}, {{opacity:1, y:"+=60", duration:.4, ease:"bounce.out", immediateRender:false}}, {wt(3, "airport") - .1:.2f});')
J.append(f'tl.fromTo("#map .pin.gold .pl", {{scale:1, opacity:.8, transformOrigin:"50% 50%"}}, {{scale:2.6, opacity:0, duration:1.1, repeat:6, ease:"power1.out", immediateRender:false}}, {wt(3, "JECC"):.2f});')
cam("jecc", 1.0, wt(3, "airport") + .3, 1.4, 540, 820)
sfx("whoosh", S(3) - .1, .3); sfx("ping", wt(3, "JECC"), .35); sfx("pop", wt(3, "airport"), .3)
H.append('<div class="pcard" id="pjecc"><div class="ph" style="background-image:url(assets/img/jecc.jpg)"></div><b>JECC &middot; SITAPURA</b></div>')
show("#pjecc", wt(3, "JECC") + .1, wt(3, "Meet") - .2, "{opacity:0, y:-40, scale:.9}", 'opacity:1, y:0, scale:1, duration:.4, ease:"back.out(1.6)"')
H.append('<div class="pcard" id="pmii"><div class="ph" style="background-image:url(assets/img/mii.jpg)"></div><b>MEET IN INDIA &middot; JAIPUR 2025</b></div>')
show("#pmii", wt(3, "Meet") - .2, S(4) - .05, "{opacity:0, rotationY:-90, transformPerspective:1000}", 'opacity:1, rotationY:0, duration:.45, ease:"back.out(1.6)"')
H.append('<div class="news" id="nw"><small>PIB &middot; MINISTRY OF TOURISM &middot; 2025</small><b>&ldquo;Meet in India&rdquo; Conclave held in <u>Jaipur</u></b><span>GITB follows at JECC</span></div>')
show("#nw", wt(3, "Meet") - .3, S(4) - .05, "{opacity:0, rotationX:-90, transformPerspective:900, y:-20}", 'opacity:1, rotationX:0, y:0, duration:.45, ease:"back.out(1.6)"'); sfx("whoosh-short", wt(3, "Meet") - .3, .3)

# ---------- 4 CTA: share ----------
H.append('<div id="cta1"><div class="ph1"><div class="scr"><div class="msg">&#127909; Singapore jaisa Jaipur &middot; plan</div><div class="fw">&#10150; FORWARD</div></div></div>'
         '<div class="to"><span id="to1">&#128084; OFFICER</span><span id="to2">&#127981; INDUSTRIALIST</span></div><b>YE PLAN SAHI LOGON<br>TAK PAHUNCHAO</b></div>')
bg("b4", "vidhan.jpg", S(4) - .2, wt(4, "officer") + .2, 1.15, 1.0, 0, 0, "brightness(.62) saturate(1.15)")
bg("b4b", "sachiv.jpg", wt(4, "officer") - .2, wt(4, "industrialist") + .2, 1.0, 1.12, 0, 0, "brightness(.62) saturate(1.15)")
bg("b4c", "refinery.jpg", wt(4, "industrialist") - .2, S(5) + .1, 1.12, 1.0, 0, 0, "brightness(.65) saturate(1.15)")
H.append('<div class="dmk" id="dmk"><span id="dk1">VIDHAN SABHA</span><span id="dk2">SACHIVALAYA</span><span id="dk3">INDUSTRY</span></div>')
J.append(f'tl.set("#dmk span", {{opacity:0}}, 0); tl.to("#dk1", {{opacity:1, duration:.3}}, {S(4):.2f}); tl.to("#dk1", {{opacity:0, duration:.2}}, {wt(4, "officer") - .1:.2f}); tl.to("#dk2", {{opacity:1, duration:.3}}, {wt(4, "officer"):.2f}); tl.to("#dk2", {{opacity:0, duration:.2}}, {wt(4, "industrialist") - .1:.2f}); tl.to("#dk3", {{opacity:1, duration:.3}}, {wt(4, "industrialist"):.2f}); tl.to("#dk3", {{opacity:0, duration:.2}}, {S(5) - .1:.2f});')
show("#cta1", S(4), S(5) - .05, "{opacity:0, scale:.9}", 'opacity:1, scale:1, duration:.4, ease:"power3.out"')
J.append(f'tl.fromTo("#cta1 .ph1", {{rotationY:-35, rotationX:12, transformPerspective:1200}}, {{rotationY:0, rotationX:0, duration:1.2, ease:"power2.out", immediateRender:false}}, {S(4):.2f});')
J.append(f'tl.fromTo("#cta1 .fw", {{scale:1}}, {{scale:1.12, duration:.3, yoyo:true, repeat:5, immediateRender:false}}, {wt(4, "bhejo") - 1.0:.2f});')
J.append(f'tl.fromTo("#to1, #to2", {{opacity:0, x:-80}}, {{opacity:1, x:0, duration:.35, stagger:.25, ease:"back.out(2)", immediateRender:false}}, {wt(4, "officer") - .2:.2f});')
sfx("whoosh", S(4) - .2, .3); sfx("pop", wt(4, "officer"), .3); sfx("pop", wt(4, "industrialist"), .3)

# ---------- 5..9 PLAN STEPS ----------
def step(n, k, title, sub, t, until):
    H.append(f'<div class="stp" id="st{n}"><div class="nn">0{n}</div><div class="tx"><small>STEP 0{n}</small><b>{title}</b><span>{sub}</span></div></div>')
    J.append(f'tl.fromTo("#st{n}", {{opacity:0, x:-120}}, {{opacity:1, x:0, duration:.45, ease:"expo.out", immediateRender:false}}, {t:.2f}); tl.fromTo("#st{n} .nn", {{scale:2.2, opacity:0}}, {{scale:1, opacity:1, duration:.5, ease:"expo.out", immediateRender:false}}, {t:.2f}); tl.to("#st{n}", {{opacity:0, x:80, duration:.3}}, {until - .3:.2f});')
    sfx("whoosh-short", t, .3); sfx("impact-bass-1", t + .1, .25)
H.append('<div id="plan"><b>THE PLAN</b><span>5 STEPS</span></div>')
show("#plan", S(5) - .7, S(5) + .25, "{opacity:0, scale:1.4}", 'opacity:1, scale:1, duration:.35, ease:"expo.out"')
# 5 bureau: globe with arcs
H.append('<div class="bgsolid" id="b5"></div>'); fade("#b5", S(5) - .2, S(6) + .1, .3)
step(1, 5, "JAIPUR CONVENTION BUREAU", "Duniya ke bade conferences ki bidding", S(5), S(6) - .05)
CITY = [("LONDON", -250, -150), ("NEW YORK", -330, 40), ("DUBAI", -120, 60), ("SINGAPORE", 230, 160), ("TOKYO", 300, -120)]
mer = "".join(f'<ellipse class="mr" cx="0" cy="0" rx="{260 * abs(math.cos(a)):.0f}" ry="260"/>' for a in [0, .5, 1.0, 1.35])
par = "".join(f'<ellipse cx="0" cy="{y}" rx="{math.sqrt(260 ** 2 - y ** 2):.0f}" ry="{abs(math.sqrt(260 ** 2 - y ** 2)) * .18:.0f}"/>' for y in [-170, -85, 0, 85, 170])
arcs = "".join(f'<path class="arc" pathLength="1" d="M{x} {y} Q{(x + 40) / 2:.0f} {min(y, 0) - 200} 40 0"/><g class="ct"><circle cx="{x}" cy="{y}" r="8"/><text x="{x}" y="{y + 36}" text-anchor="middle">{c}</text></g>' for c, x, y in CITY)
H.append(f'<svg id="globe" viewBox="-420 -420 840 840"><circle r="262" class="gb"/><g class="grid">{mer}{par}</g>{arcs}<g id="jp"><circle cx="40" cy="0" r="16"/><circle class="pl" cx="40" cy="0" r="16"/><text x="40" y="-30" text-anchor="middle">JAIPUR</text></g></svg>')
show("#globe", S(5) + .25, S(6) - .05, "{opacity:0, scale:.6}", 'opacity:1, scale:1, duration:.6, ease:"expo.out"')
J.append(f'tl.fromTo("#globe .grid", {{rotation:-20, transformOrigin:"50% 50%"}}, {{rotation:10, duration:{S(6) - S(5):.2f}, ease:"none", immediateRender:false}}, {S(5):.2f});')
J.append(f'tl.set("#globe .arc", {{strokeDasharray:1, strokeDashoffset:1}}, 0); tl.to("#globe .arc", {{strokeDashoffset:0, duration:.6, stagger:.2, ease:"power2.out"}}, {wt(5, "duniya") - .2:.2f}); tl.fromTo("#globe .ct", {{opacity:0}}, {{opacity:1, duration:.2, stagger:.2, immediateRender:false}}, {wt(5, "duniya") - .3:.2f});')
J.append(f'tl.fromTo("#jp .pl", {{scale:1, opacity:.9, transformOrigin:"50% 50%"}}, {{scale:3.5, opacity:0, duration:.9, repeat:4, immediateRender:false}}, {wt(5, "duniya") + .6:.2f});')
sfx("sparkle", wt(5, "bidding"), .3)
# 6 Rajasthan ka Canton Fair: Canton photo, then Rajasthan hub map with order lines out of Jaipur
bg("b6", "canton.jpg", S(6) - .2, wt(6, "buyers") + .1, 1.15, 1.0, 0, 0, "brightness(.5) saturate(1.1)")
bg("b6b", "canton2.jpg", wt(6, "buyers") - .3, wt(6, "Waise") + .2, 1.0, 1.15, 0, 0, "brightness(.5) saturate(1.1)")
step(2, 6, "RAJASTHAN KA CANTON FAIR", "Saal mein 2 baar &middot; poore Rajasthan ka maal", S(6), S(7) - .05)
H.append('<div id="cf"><b>CANTON FAIR &middot; CHINA</b><span>Saal mein <u>2 baar</u> &middot; duniya bhar ke buyers</span><em>&#8594; poore desh ki factories ko order</em></div>')
show("#cf", wt(6, "China") - .2, wt(6, "Waise") - .1, "{opacity:0, y:60}", 'opacity:1, y:0, duration:.4, ease:"back.out(1.6)"')
J.append(f'tl.fromTo("#cf em", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.3, immediateRender:false}}, {wt(6, "factories") - .3:.2f});')
def rpx(lat, lon):
    n = 2 ** 8 * 256
    return ((lon + 180) / 360 * n - 177 * 256, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n - 105 * 256)
HUB = [("KISHANGARH", "MARBLE", 26.59, 74.86, "Kishangarh"), ("BHILWARA", "TEXTILE", 25.35, 74.63, "Bhilwara"), ("JODHPUR", "FURNITURE", 26.24, 73.02, "Jodhpur"), ("BIKANER", "WOOL", 28.02, 73.31, "Jodhpur")]
jx8, jy8 = rpx(26.91, 75.79)
hubs = ""
for n, (nm, pr, la, lo, w) in enumerate(HUB):
    x, y = rpx(la, lo)
    wl = max(len(nm) * 24, len(pr) * 21) + 28; lx = -wl - 6 if nm == "KISHANGARH" else -10
    hubs += (f'<path class="ol" id="ol{n}" pathLength="1" d="M{jx8:.0f} {jy8:.0f} Q{(jx8 + x) / 2:.0f} {(jy8 + y) / 2 - 140:.0f} {x:.0f} {y:.0f}"/>'
             f'<g class="hb" id="hb{n}" transform="translate({x:.0f} {y:.0f})"><circle r="16"/><rect x="{lx}" y="24" width="{wl}" height="92" rx="10"/><text x="{lx + 16}" y="64" class="a">{nm}</text><text x="{lx + 16}" y="100" class="b">{pr}</text></g>')
H.append(f'<div id="rmap"><div id="rcam"><img src="assets/img/raj8.jpg"/><svg viewBox="0 0 1792 1792" width="1792" height="1792">{hubs}'
         f'<g id="jhub" transform="translate({jx8:.0f} {jy8:.0f})"><circle class="pl" r="30"/><circle r="22"/><rect x="-150" y="-112" width="300" height="70" rx="12"/><text x="0" y="-62" text-anchor="middle">JECC JAIPUR</text></g></svg></div><div class="vig"></div>'
         f'<div class="ordt">ORDER &#8594; RAJASTHAN KI FACTORIES</div></div>')
cxr, cyr = rpx(26.55, 74.45)
J.append(f'tl.set("#rcam", {{transformOrigin:"0 0", x:{540 - cxr * 1.0:.0f}, y:{900 - cyr * 1.0:.0f}, scale:1.0}}, 0); tl.set("#rmap .ol", {{strokeDasharray:1, strokeDashoffset:1}}, 0); tl.set("#rmap .hb", {{opacity:0}}, 0);')
tw6 = wt(6, "Waise") - .1
fade("#rmap", tw6, S(7) + .05, .35)
J.append(f'tl.fromTo("#rcam", {{scale:1.7, x:{540 - jx8 * 1.7:.0f}, y:{900 - jy8 * 1.7:.0f}}}, {{scale:1.12, x:{540 - cxr * 1.12:.0f}, y:{900 - cyr * 1.12:.0f}, duration:1.4, ease:"power2.inOut", immediateRender:false}}, {tw6:.2f});')
J.append(f'tl.fromTo("#jhub .pl", {{scale:1, opacity:.9, transformOrigin:"50% 50%"}}, {{scale:3, opacity:0, duration:1, repeat:5, immediateRender:false}}, {tw6:.2f});')
J.append(f'tl.to("#rmap .ol", {{strokeDashoffset:0, duration:.6, stagger:.2, ease:"power2.out"}}, {wt(6, "order seedha") - .2:.2f}); tl.to("#rmap .hb", {{opacity:1, duration:.25, stagger:.2}}, {wt(6, "order seedha") + .2:.2f});')
J.append(f'tl.fromTo("#rmap .ordt", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, immediateRender:false}}, {wt(6, "order seedha") - .1:.2f});')
sfx("whoosh", tw6, .3)
for n in range(4): sfx("pop", wt(6, "order seedha") + .2 + n * .2, .22)
src("Canton Fair (China Import &amp; Export Fair), Guangzhou &middot; held every spring &amp; autumn since 1957", wt(6, "China") - .2, wt(6, "Waise") - .1)
# 7 expo + factory visit
H.append('<div class="bgsolid" id="b7"></div>'); fade("#b7", S(7) - .2, S(8) + .1, .3)
step(3, 7, "EXPO + FACTORY VISIT", "Buyer khud dekhe, wahin order de", S(7), S(8) - .05)
SH = [("jecc.jpg", "1 &middot; EXPO @ JECC", "expo"), ("marble.jpg", "2 &middot; KISHANGARH MARBLE", "Kishangarh"), ("textile.jpg", "3 &middot; SANGANER CHHAPAI", "Sanganer")]
H.append('<div id="tri">' + "".join(f'<div class="tp" id="tp{n}"><div class="ph" style="background-image:url(assets/img/{f})"></div><b>{t}</b></div>' for n, (f, t, w) in enumerate(SH)) + '<div class="ok" id="okd">&#9989; ORDER</div></div>')
show("#tri", S(7), S(8) - .05, "{opacity:0}", "opacity:1, duration:.2")
for n, (f, t, w) in enumerate(SH):
    tw = wt(7, w) - .2
    J.append(f'tl.fromTo("#tp{n}", {{opacity:0, rotationY:90, transformPerspective:1200}}, {{opacity:1, rotationY:0, duration:.5, ease:"back.out(1.4)", immediateRender:false}}, {tw:.2f}); tl.fromTo("#tp{n} .ph", {{scale:1.3}}, {{scale:1, duration:2.5, ease:"power2.out", immediateRender:false}}, {tw:.2f});')
    sfx("whoosh-short", tw, .25)
J.append(f'tl.fromTo("#okd", {{opacity:0, scale:2.5}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2.5)", immediateRender:false}}, {wt(7, "order") - .2:.2f});'); sfx("impact-bass-1", wt(7, "order"), .35)
# 8 palace: day / night split
bg("b8", "amer.jpg", S(8) - .15, S(9) + .1, 1.2, 1.0, 0, 0, "brightness(.7) saturate(1.25)")
step(4, 8, "MEET IN A PALACE", "Amer &middot; Nahargarh pe gala dinner", S(8), S(9) - .05)
H.append('<div id="dn"><div class="d"><i>&#9728;</i><b>DIN</b><span>CONFERENCE @ JECC</span></div><div class="n"><i>&#127769;</i><b>RAAT</b><span>GALA @ AMER</span></div></div>')
show("#dn", wt(8, "gala") - .3, S(9) - .05, "{opacity:0, y:60}", 'opacity:1, y:0, duration:.4, ease:"back.out(1.6)"'); sfx("sparkle", wt(8, "Palace"), .35)
H.append('<div class="glow" id="gl8"></div>'); fade("#gl8", wt(8, "Palace") - .2, S(9) - .05, .4)
# 9 summer incentive: thermometer + calendar all lit
H.append('<div class="bgsolid warm" id="b9"></div>'); fade("#b9", S(9) - .2, S(10) + .1, .3)
step(5, 9, "SUMMER EVENT INCENTIVE", "Garmi mein bhi hotel full", S(9), S(10) - .05)
H.append('<div id="th"><div class="tube"><u></u></div><b>45&deg;C</b><span>FIR BHI FULL</span></div>')
H.append('<div id="cal2">' + "".join(f'<div class="m{" s" if n in SEAS else ""}"><b>{m}</b></div>' for n, m in enumerate(MO)) + '</div>')
show("#th", S(9) + .1, S(10) - .05, "{opacity:0, x:-60}", 'opacity:1, x:0, duration:.4, ease:"power3.out"')
J.append(f'tl.fromTo("#th u", {{scaleY:.1}}, {{scaleY:1, duration:1, ease:"power2.out", immediateRender:false}}, {wt(9, "garmi") - .2:.2f});')
show("#cal2", S(9) + .1, S(10) - .05, "{opacity:0, y:60}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.to("#cal2 .m:not(.s)", {{backgroundColor:"{GOLD}", color:"#111", duration:.2, stagger:.08}}, {wt(9, "baarah") - .5:.2f});')
sfx("click-soft", wt(9, "incentive"), .3); sfx("sparkle", wt(9, "baarah"), .35)

# ---------- 10 JOBS ----------
H.append('<div class="bgsolid" id="b10"></div>'); fade("#b10", S(10) - .2, S(11) + .1, .3)
chap("ch10", "AGAR YE HUA TOH", "KITNI NAUKRIYAN?", S(10), S(10) + 1.4)
H.append('<div id="rooms">' + "".join('<i></i>' for _ in range(200)) + '<small>1 BLOCK = 25 ROOMS &middot; 5,000 ROOMS</small></div>')
show("#rooms", S(10) + .1, S(11) - .05, "{opacity:0}", "opacity:1, duration:.2")
J.append(f'tl.fromTo("#rooms i", {{opacity:0, scale:0}}, {{opacity:1, scale:1, duration:.15, stagger:.006, ease:"back.out(3)", immediateRender:false}}, {wt(10, "5,000") - .2:.2f});')
H.append('<div id="eqj"><div class="r"><b>5,000</b><i>&times;</i><b>(2 + 8)</b></div><div class="res"><em id="jn">0</em><span>NAUKRIYAN</span></div>'
         '<div class="sp"><div class="a"><b>10,000</b><span>DIRECT &middot; hotel staff</span></div><div class="b"><b>40,000</b><span>INDIRECT &middot; driver, guide, caterer, kaarigar</span></div></div></div>')
show("#eqj", wt(10, "har room") - .3, S(11) - .05, "{opacity:0, y:60}", 'opacity:1, y:0, duration:.4, ease:"power3.out"')
J.append(f'tl.fromTo("#eqj .res", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2)", immediateRender:false}}, {wt(10, "50,000") - 1.2:.2f});')
count("jn", 0, 50000, wt(10, "50,000") - 1.1, 1.2)
J.append(f'tl.fromTo("#eqj .sp > div", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, stagger:.2, immediateRender:false}}, {wt(10, "direct") - .2:.2f});')
J.append(f'tl.to("#rooms i", {{backgroundColor:"{GOLD}", boxShadow:"0 0 10px {GOLD}", duration:.2, stagger:.004}}, {wt(10, "50,000") - 1.1:.2f});')
sfx("riser", wt(10, "har room") - .5, .3); sfx("impact-bass-1", wt(10, "50,000"), .5)
src("Anumaan &middot; 1 hotel room &asymp; 2 direct + 8 indirect jobs (Hotel Association of India) &middot; 5,000 rooms = scenario", wt(10, "har room") - .3, S(11) - .05)

# ---------- 11 CLOSE ----------
bg("b11", "jnight.jpg", S(11) - .2, END, 1.0, 1.15, 0, 0, "brightness(.5) saturate(1.2)")
H.append('<div id="fin"><b>' + "".join(f'<span>{c if c != " " else "&nbsp;"}</span>' for c in "BADLAAV HUM HI") + '</b><b class="g">LAAYENGE</b><div class="tg">#JaipurKaPlan &middot; EP 01</div><div class="bt">&#10150; SHARE KARO</div></div>')
show("#fin", S(11) - .1, None, "{opacity:0}", "opacity:1, duration:.2")
J.append(f'tl.fromTo("#fin b:first-child span", {{opacity:0, y:60, rotationX:-90}}, {{opacity:1, y:0, rotationX:0, duration:.4, stagger:.04, ease:"back.out(2)", immediateRender:false}}, {S(11) - .1:.2f});')
J.append(f'tl.fromTo("#fin .g", {{opacity:0, scale:2}}, {{opacity:1, scale:1, duration:.45, ease:"expo.out", immediateRender:false}}, {wt(11, "laayenge") - .1:.2f}); tl.fromTo("#fin .tg, #fin .bt", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, stagger:.2, immediateRender:false}}, {wt(11, "Share") - .3:.2f});')
J.append(f'tl.to("#fin .bt", {{scale:1.1, duration:.3, yoyo:true, repeat:7}}, {wt(11, "Share") + .3:.2f});')
sfx("impact-bass-1", wt(11, "laayenge"), .5); sfx("sparkle", wt(11, "Share"), .35)

# ---------- persistent: series chip, grain, letterbox, flash ----------
H.append('<div id="series"><b>DUNIYA SE SEEKHO</b><span>JAIPUR MEIN BANAO &middot; EP 01</span></div>'); show("#series", T0 + .4, None, "{opacity:0, x:-40}", 'opacity:1, x:0, duration:.5, ease:"power3.out"')
H.append('<div id="lb1"></div><div id="lb2"></div><div id="grain"></div><div id="flash"></div>')
J.append(f'tl.fromTo("#lb1, #lb2", {{scaleY:1}}, {{scaleY:0, duration:.8, ease:"power3.inOut", immediateRender:false}}, {wt(0, "Jaipur") - .2:.2f});')
J.append(f'tl.fromTo("#grain", {{x:0, y:0}}, {{x:-40, y:30, duration:.08, repeat:{int(END / .08)}, yoyo:true, ease:"steps(2)", immediateRender:false}}, 0);')
for k in (1, 3, 5, 8, 10):
    J.append(f'tl.fromTo("#flash", {{opacity:0}}, {{opacity:.35, duration:.07, yoyo:true, repeat:1, immediateRender:false}}, {S(k) - .1:.2f});')

# ---------- captions ----------
HI = ["15 hazaar crore", "behtar", "Follow", "Singapore", "industry", "do guna", "sardiyon", "koi mausam nahi", "JECC Sitapura", "airport", "Meet in India", "decision-makers", "officer", "industrialist", "bhejo", "Convention Bureau", "bidding", "Canton Fair", "do baar", "factories", "Kishangarh", "Bhilwara", "Jodhpur", "factory visit", "Sanganer", "order de", "gala dinner", "Meet in a Palace", "incentive", "baarah mahine", "5,000", "2 direct", "8 indirect", "50,000 rozgaar", "hum hi", "Share"]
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
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#05070b}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif;background:radial-gradient(ellipse at 50% 40%,#141b29 0%,#05070b 75%)}
.bg{position:absolute;inset:0;opacity:0;z-index:1;overflow:hidden}.bg .ph{position:absolute;inset:-4%;background-size:cover}.bg .ph.fallback{background:radial-gradient(ellipse at 50% 40%,#2a2340,#05070b)}
.bg:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,7,11,.55) 0%,rgba(5,7,11,0) 30%,rgba(5,7,11,0) 60%,rgba(5,7,11,.85) 100%)}
.bgsolid{position:absolute;inset:0;opacity:0;z-index:2;background:radial-gradient(ellipse at 50% 35%,#1b2436 0%,#05070b 75%)}.bgsolid.warm{background:radial-gradient(ellipse at 50% 35%,#4a2410 0%,#0b0604 75%)}
#wmap{position:absolute;inset:0;z-index:3;opacity:0;overflow:hidden;background:#02040a}#wcam{position:absolute;left:0;top:0;transform-origin:0 0}#wcam img{display:block;filter:brightness(.75) saturate(1.2) contrast(1.1)}#wcam svg{position:absolute;left:0;top:0;overflow:visible}
#wmap .vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%,rgba(0,0,0,0) 30%,rgba(0,0,0,.8) 100%)}
.wp circle{fill:#3FE0FF;stroke:#fff;stroke-width:3}.wp .pl,.wp .pl2{fill:rgba(63,224,255,.4);stroke:none}.wp text{font:400 38px Anton;fill:#fff;letter-spacing:2px;paint-order:stroke;stroke:#000;stroke-width:6px}
.wp.gold circle{fill:#E9B949}.wp.gold .pl{fill:rgba(233,185,73,.45)}.wp.gold text{fill:#E9B949}
#warc{fill:none;stroke:#E9B949;stroke-width:6;stroke-linecap:round;filter:drop-shadow(0 0 10px #E9B949)}#plane{fill:#fff;filter:drop-shadow(0 0 12px #fff)}
#sgc{position:absolute;left:300px;right:300px;top:1140px;height:240px;z-index:19;opacity:0;border-radius:16px;overflow:hidden;border:3px solid #3FE0FF;box-shadow:0 0 40px rgba(63,224,255,.4)}#sgc .ph{position:absolute;inset:0;background-size:cover;background-position:center}#sgc b{position:absolute;left:12px;bottom:10px;padding:4px 12px;border-radius:6px;background:#3FE0FF;color:#06101c;font:400 32px Anton}
.pcard{position:absolute;left:70px;right:70px;top:200px;height:340px;z-index:25;opacity:0;border-radius:18px;overflow:hidden;border:4px solid #fff;box-shadow:0 30px 70px rgba(0,0,0,.7)}.pcard .ph{position:absolute;inset:0;background-size:cover;background-position:center}.pcard b{position:absolute;left:16px;bottom:14px;padding:6px 16px;border-radius:8px;background:#E9B949;color:#111;font:400 40px Anton}
#cmp .col i.pic{display:block;height:230px;border-radius:16px;background-size:cover;background-position:center;border:3px solid rgba(255,255,255,.85);box-shadow:0 20px 40px rgba(0,0,0,.6)}#cmp .gd i.pic{border-color:#E9B949}#cmp .bar{height:300px!important}#cmp{top:470px!important}
.dmk{position:absolute;left:0;right:0;top:230px;z-index:21;text-align:center}.dmk span{position:absolute;left:0;right:0;margin:0 auto;width:max-content;padding:10px 26px;border-radius:10px;background:rgba(0,0,0,.7);font:400 64px Anton;letter-spacing:.12em;color:#E9B949}
#cf{position:absolute;left:60px;right:60px;top:620px;z-index:20;opacity:0;padding:24px;border-radius:18px;background:rgba(8,10,16,.88);border:3px solid #E31E24;text-align:center}#cf b{display:block;font:400 78px/1 Anton;color:#fff}#cf span{display:block;margin-top:12px;font:900 34px Mont;color:#cbd5e1}#cf span u{text-decoration:none;color:#111;background:#E9B949;padding:0 8px;border-radius:6px}#cf em{display:block;margin-top:14px;font:900 34px Mont;font-style:normal;color:#E9B949}
#rmap{position:absolute;inset:0;z-index:3;opacity:0;overflow:hidden;background:#000}#rcam{position:absolute;left:0;top:0;transform-origin:0 0}#rcam img{display:block;filter:brightness(.8) saturate(1.2) contrast(1.1)}#rcam svg{position:absolute;left:0;top:0;overflow:visible}#rmap .vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 35%,rgba(0,0,0,.75) 100%)}
#rmap .ol{fill:none;stroke:#E9B949;stroke-width:8;stroke-linecap:round;filter:drop-shadow(0 0 10px #E9B949)}#rmap .hb circle{fill:#fff;stroke:#111;stroke-width:4}#rmap .hb rect{fill:rgba(8,10,16,.88);stroke:#E9B949;stroke-width:2}#rmap .hb text.a{font:400 40px Anton;fill:#fff}#rmap .hb text.b{font:900 26px Mont;fill:#E9B949}
#jhub circle{fill:#E9B949;stroke:#fff;stroke-width:4}#jhub .pl{fill:rgba(233,185,73,.5);stroke:none}#jhub rect{fill:#E9B949}#jhub text{font:400 48px Anton;fill:#111}
#rmap .ordt{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1330px;padding:12px 26px;border-radius:10px;background:#E9B949;color:#111;font:400 46px Anton;opacity:0}
#tri .ok{align-self:center;padding:10px 30px;border-radius:40px;background:#3CE65A;color:#06101c;font:400 52px Anton;opacity:0}
#hk{position:absolute;left:0;right:0;top:520px;text-align:center;z-index:20;opacity:0}#hk small{font:900 30px Mont;letter-spacing:.22em;color:#fff}
#hk .num{margin-top:18px;font:400 230px/1 Anton;color:#fff;text-shadow:0 0 60px rgba(233,185,73,.55)}#hk .num em{font-style:normal;color:#E9B949}#hk .num span{font-size:110px;margin-left:12px}
#hk .sub{margin-top:8px;font:400 64px Anton;color:#fff;letter-spacing:.3em}
#hk2{position:absolute;left:0;right:0;top:560px;text-align:center;z-index:21;opacity:0}#hk2 b{display:block;font:400 250px/1 Anton;color:#fff;letter-spacing:.04em;text-shadow:0 10px 60px rgba(0,0,0,.6)}#hk2 span{display:inline-block;margin-top:12px;padding:10px 26px;background:#E9B949;color:#111;font:900 40px Mont;border-radius:8px}
#fol{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1000px;z-index:22;opacity:0;padding:14px 30px;border-radius:50px;background:#fff;color:#111;font:900 34px Mont}#fol i{font-style:normal;color:#E31E24;margin-right:6px}
.chap{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:24;opacity:0;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.9),0 0 8px rgba(0,0,0,.8)}.chap small{display:block;font:900 26px Mont;color:#E9B949;letter-spacing:.3em}.chap b{display:block;margin-top:8px;font:400 92px/1 Anton;letter-spacing:.08em}.chap i{display:block;width:420px;height:4px;margin:16px auto 0;background:linear-gradient(90deg,transparent,#E9B949,transparent)}
.src{position:absolute;left:40px;right:40px;top:1405px;text-align:center;z-index:30;opacity:0;font:700 18px Mont;color:rgba(255,255,255,.65)}
#cmp{position:absolute;left:110px;right:110px;top:560px;height:720px;z-index:20;opacity:0;display:flex;gap:60px;align-items:flex-end}
#cmp .col{flex:1;text-align:center}#cmp .col i{display:block;font-size:90px;font-style:normal}#cmp .col b{display:block;margin:10px 0 16px;font:900 30px Mont;color:#fff;letter-spacing:.08em}
#cmp .bar{height:420px;display:flex;align-items:flex-end;justify-content:center}#cmp .bar u{display:block;width:150px;border-radius:14px 14px 0 0;transform-origin:50% 100%;background:linear-gradient(180deg,#9aa4b5,#4b5566)}
#br1{height:45%}#br2{height:100%;background:linear-gradient(180deg,#FFE08A,#E9B949 50%,#A87516)!important;box-shadow:0 0 60px rgba(233,185,73,.6)}
#cmp em{display:block;margin-top:14px;font:400 110px/1 Anton;font-style:normal;color:#fff}#cmp .gd em{color:#E9B949}
#cal{position:absolute;left:70px;right:70px;top:520px;z-index:20;opacity:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
#cal .m,#cal2 .m{height:150px;border-radius:14px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center;color:#fff}#cal .m b,#cal2 .m b{font:400 52px Anton;letter-spacing:.06em}
#cal .lg{grid-column:1/5;display:flex;justify-content:center;gap:30px;margin-top:14px;font:900 28px Mont}#cal .lg .a{color:#E9B949}#cal .lg .b{color:#ff5a64}
#cal .all{grid-column:1/5;justify-self:center;margin-top:-40px;padding:14px 34px;border-radius:12px;background:#3FE0FF;color:#06101c;font:400 72px/1 Anton;box-shadow:0 0 60px rgba(63,224,255,.6)}
#map{position:absolute;inset:0;z-index:3;opacity:0;overflow:hidden;background:#000}#cam{position:absolute;left:0;top:0;transform-origin:0 0}#cam img{display:block;filter:brightness(.95) saturate(1.3) contrast(1.12)}#cam svg{position:absolute;left:0;top:0;overflow:visible}
#map .vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(0,0,0,0) 35%,rgba(0,0,0,.75) 100%)}
.rt{fill:none;stroke:#3FE0FF;stroke-width:10;stroke-linecap:round;filter:drop-shadow(0 0 8px #3FE0FF)}
#lnk{fill:none;stroke:#E9B949;stroke-width:12;stroke-linecap:round;stroke-dasharray:1;filter:drop-shadow(0 0 12px #E9B949)}
.ht rect{fill:#fff;stroke:#111;stroke-width:2}
.pin circle{fill:#fff;stroke:#111;stroke-width:3}.pin .pl{fill:rgba(255,255,255,.35);stroke:none}.pin.gold circle{fill:#E9B949}.pin.gold .pl{fill:rgba(233,185,73,.5)}
.pin .lb rect{fill:rgba(10,12,18,.9);stroke:#fff;stroke-width:2}.pin .lb text{font:400 52px Anton;fill:#fff;letter-spacing:1px}.pin.gold .lb rect{fill:#E9B949;stroke:none}.pin.gold .lb text{fill:#111}
.news{position:absolute;left:60px;right:60px;top:1150px;z-index:25;opacity:0;padding:20px 26px;border-radius:14px;background:#fff;border-left:12px solid #E9B949;box-shadow:0 20px 50px rgba(0,0,0,.6)}.news small{display:block;font:900 20px Mont;color:#64748b;letter-spacing:.1em}.news b{display:block;margin-top:6px;font:900 44px/1.15 Mont;color:#111}.news b u{text-decoration:none;background:#E9B949;padding:0 6px}.news span{display:block;margin-top:6px;font:700 24px Mont;color:#475569}
#cta1{position:absolute;left:0;right:0;top:640px;z-index:20;opacity:0;text-align:center}
#cta1 .ph1{width:300px;height:420px;margin:0 auto;border-radius:48px;background:#111;border:10px solid #2b2f38;box-shadow:0 40px 80px rgba(0,0,0,.6),0 0 0 2px #555;padding:30px 22px;position:relative}
#cta1 .scr{height:100%;border-radius:28px;background:linear-gradient(180deg,#0f1f1a,#0b1411);padding:26px 18px;display:flex;flex-direction:column;justify-content:flex-end;gap:18px}
#cta1 .msg{align-self:flex-start;max-width:90%;padding:16px;border-radius:14px;background:#1f2c34;color:#fff;font:700 19px Mont;text-align:left}#cta1 .fw{align-self:center;padding:10px 22px;border-radius:40px;background:#25D366;color:#06101c;font:900 22px Mont;white-space:nowrap}
#cta1 .to{display:flex;justify-content:center;gap:20px;margin-top:30px}#cta1 .to span{padding:12px 24px;border-radius:12px;background:#fff;color:#111;font:900 30px Mont}
#cta1 > b{display:block;margin-top:28px;font:400 82px/1.02 Anton;color:#fff}
#plan{position:absolute;left:0;right:0;top:600px;z-index:26;opacity:0;text-align:center}#plan b{display:block;font:400 200px/1 Anton;color:#E9B949;text-shadow:0 0 60px rgba(233,185,73,.5)}#plan span{font:900 40px Mont;color:#fff;letter-spacing:.4em}
.stp{position:absolute;left:50px;right:50px;top:230px;z-index:25;opacity:0;display:flex;align-items:center;gap:24px;padding:18px 24px;border-radius:18px;background:rgba(8,10,16,.88);border:2px solid rgba(233,185,73,.6);box-shadow:0 20px 60px rgba(0,0,0,.6)}
.stp .nn{flex:0 0 auto;font:400 150px/1 Anton;color:transparent;-webkit-text-stroke:3px #E9B949}.stp small{display:block;font:900 22px Mont;color:#E9B949;letter-spacing:.3em}.stp b{display:block;font:400 64px/1.02 Anton;color:#fff}.stp span{display:block;margin-top:6px;font:800 26px Mont;color:#cbd5e1}
#globe{position:absolute;left:120px;top:520px;width:840px;height:840px;z-index:20;opacity:0;overflow:visible}#globe .gb{fill:radial-gradient(#123,#000);fill:#0d1a2c;stroke:#3FE0FF;stroke-width:3;filter:drop-shadow(0 0 40px rgba(63,224,255,.35))}
#globe .grid ellipse{fill:none;stroke:rgba(63,224,255,.3);stroke-width:2}#globe .arc{fill:none;stroke:#E9B949;stroke-width:6;stroke-linecap:round;filter:drop-shadow(0 0 8px #E9B949)}
#globe .ct circle{fill:#fff}#globe .ct text{font:900 24px Mont;fill:#fff}#jp circle{fill:#E9B949}#jp text{font:400 44px Anton;fill:#E9B949}
#tri{position:absolute;left:50px;right:50px;top:560px;z-index:20;opacity:0;display:flex;flex-direction:column;gap:20px}.tp{position:relative;height:250px;border-radius:16px;overflow:hidden;border:3px solid rgba(255,255,255,.85);opacity:0}.tp .ph{position:absolute;inset:0;background-size:cover;background-position:center}.tp b{position:absolute;left:18px;bottom:16px;padding:8px 18px;border-radius:8px;background:#E9B949;color:#111;font:400 44px Anton}
#dn{position:absolute;left:50px;right:50px;top:1040px;z-index:20;opacity:0;display:flex;gap:18px}#dn > div{flex:1;padding:18px;border-radius:16px;text-align:center}#dn .d{background:rgba(255,255,255,.92)}#dn .n{background:rgba(10,14,30,.9);border:2px solid #E9B949}
#dn i{display:block;font-size:60px;font-style:normal}#dn b{display:block;font:400 64px/1 Anton}#dn .d b{color:#111}#dn .n b{color:#E9B949}#dn span{display:block;margin-top:6px;font:900 22px Mont}#dn .d span{color:#334155}#dn .n span{color:#fff}
.glow{position:absolute;inset:0;z-index:4;opacity:0;background:radial-gradient(ellipse at 50% 55%,rgba(255,190,90,.25),rgba(0,0,0,0) 60%);mix-blend-mode:screen}
#th{position:absolute;left:90px;top:560px;z-index:20;opacity:0;text-align:center}#th .tube{width:70px;height:400px;margin:0 auto;border-radius:35px;border:4px solid #fff;background:rgba(255,255,255,.1);display:flex;align-items:flex-end;padding:8px;overflow:hidden}#th .tube u{display:block;width:100%;height:100%;border-radius:30px;background:linear-gradient(180deg,#ff3b30,#ff9500);transform-origin:50% 100%}
#th b{display:block;margin-top:12px;font:400 64px Anton;color:#ff6a3d}#th span{font:900 22px Mont;color:#fff}
#cal2{position:absolute;left:260px;right:60px;top:580px;z-index:20;opacity:0;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}#cal2 .m{height:110px}#cal2 .m.s{background:#E9B949;color:#111}#cal2 .m b{font-size:44px}
#rooms{position:absolute;left:90px;right:90px;top:430px;z-index:20;opacity:0;display:grid;grid-template-columns:repeat(20,1fr);gap:7px}#rooms i{display:block;height:28px;border-radius:4px;background:rgba(255,255,255,.75)}#rooms small{grid-column:1/21;text-align:center;margin-top:8px;font:800 20px Mont;color:rgba(255,255,255,.7)}
#eqj{position:absolute;left:50px;right:50px;top:780px;z-index:21;opacity:0;text-align:center}#eqj .r{display:flex;justify-content:center;gap:18px;align-items:center}#eqj .r b{font:400 90px/1 Anton;color:#fff}#eqj .r i{font:900 60px Mont;color:#E9B949;font-style:normal}
#eqj .res{margin-top:12px}#eqj .res em{display:block;font:400 200px/1 Anton;font-style:normal;color:#E9B949;text-shadow:0 0 60px rgba(233,185,73,.55)}#eqj .res span{font:900 40px Mont;color:#fff;letter-spacing:.3em}
#eqj .sp{display:flex;gap:16px;margin-top:22px}#eqj .sp > div{flex:1;padding:14px;border-radius:14px}#eqj .sp .a{background:#fff}#eqj .sp .b{background:#E9B949}#eqj .sp b{display:block;font:400 64px/1 Anton;color:#111}#eqj .sp span{display:block;margin-top:4px;font:800 20px Mont;color:#111}
#fin{position:absolute;left:0;right:0;top:540px;z-index:22;opacity:0;text-align:center}#fin b{display:block;font:400 150px/1 Anton;color:#fff}#fin b span{display:inline-block}#fin .g{color:#E9B949;font-size:190px;text-shadow:0 0 60px rgba(233,185,73,.5)}
#fin .tg{margin-top:26px;font:900 40px Mont;color:#fff;letter-spacing:.1em}#fin .bt{display:inline-block;margin-top:26px;padding:18px 44px;border-radius:50px;background:#E9B949;color:#111;font:900 44px Mont}
#series{position:absolute;left:40px;top:110px;z-index:40;opacity:0;padding:10px 18px;border-left:6px solid #E9B949;background:rgba(0,0,0,.55)}#series b{display:block;font:400 34px/1 Anton;color:#fff;letter-spacing:.06em}#series span{display:block;margin-top:4px;font:900 16px Mont;color:#E9B949;letter-spacing:.16em}
#lb1,#lb2{position:absolute;left:0;right:0;height:210px;background:#000;z-index:38}#lb1{top:0;transform-origin:50% 0}#lb2{bottom:0;transform-origin:50% 100%}
#grain{position:absolute;inset:-60px;z-index:39;pointer-events:none;opacity:.09;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>")}
#flash{position:absolute;inset:0;z-index:37;background:#fff;opacity:0;pointer-events:none}
.cp{position:absolute;left:40px;right:40px;top:1470px;text-align:center;opacity:0;z-index:35}.cp div{display:inline-block;padding:4px 20px 8px;border-radius:10px;background:#fff;font:900 60px/1.12 Mont;color:#111;box-shadow:0 8px 24px rgba(0,0,0,.45)}.y{color:#111;background:#E9B949;border-radius:6px;padding:0 6px}
#face{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:50;opacity:0}"""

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
