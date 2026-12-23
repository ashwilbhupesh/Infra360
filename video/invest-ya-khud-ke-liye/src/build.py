"""Invest karo ya sirf khud ke liye lo? Jaipur property — talking-head + 2-column board."""
import json, os
P = "proj"
LINES = [
    "Jaipur mein property: kis mein invest karo, aur kis mein nahi, jab tak khud use na karna ho.",
    "Pehle invest.",
    "Ek: khet ki zameen. Shehar ke badhte kinaare pe, sahi kaagzon ke saath. Zameen sabse lambi race jeetti hai.",
    "Do: residential plot ya kothi. JDA approved, patta ke saath. Zameen bhi aapki, value bhi aapki.",
    "Teen: warehouse. Company lambe time ke liye kiraye pe leti hai, kiraya steady aata hai.",
    "Chaar: industrial plot. RIICO area mein, jahan udyog badh rahe hain, wahan demand bhi badhti hai.",
    "Ab don't invest. Inhe sirf tab lo, jab khud use karna ho.",
    "Ek: high-rise flat. Building purani hoti hai, maintenance badhta hai. Rehna hai toh lo, investment ke liye nahi.",
    "Do: builder floor. Zameen mein hissa chhota, aur resale mushkil.",
    "Teen: commercial office space. Supply bahut zyada hai, toh khaali padne ka risk bhi.",
    "Chaar: mall mein shop. Kai mall khaali pade hain. Khud dukaan chalani hai, toh hi lo.",
    "Aapke paas kaunsi property hai? Comment mein likho. Aur jo flat ko investment samajh raha hai, use ye video bhejo.",
]
# (line idx, column, slot, label, image|svg, punch word, punch1, punch2)
ITEMS = [
    (2, 0, 0, "AGRICULTURAL LAND", "b_field.jpg", "Zameen sabse", 'ZAMEEN JEETTI HAI', '<y>LAMBI RACE</y>'),
    (3, 0, 1, "RESIDENTIAL PLOT / KOTHI", "b_home.jpg", "Zameen bhi", 'ZAMEEN BHI <y>AAPKI</y>', 'VALUE BHI <y>AAPKI</y>'),
    (4, 0, 2, "WAREHOUSE", "b_wh.jpg", "kiraya steady", 'LAMBA LEASE =', '<y>STEADY KIRAYA</y>'),
    (5, 0, 3, "INDUSTRIAL PLOT", "refinery.jpg", "wahan demand", 'UDYOG BADHE =', '<y>DEMAND BADHE</y>'),
    (7, 1, 0, "HIGH-RISE FLAT", "tower.jpg", "Rehna", 'REHNA HAI TOH <y>HAAN</y>', 'INVESTMENT KE LIYE <r>NAA</r>'),
    (8, 1, 1, "BUILDER FLOOR", "svg:floor", "Zameen mein", 'ZAMEEN MEIN HISSA', '<r>CHHOTA</r>'),
    (9, 1, 2, "COMMERCIAL SPACE", "svg:office", "toh khaali", 'SUPPLY ZYADA =', '<r>KHAALI KA RISK</r>'),
    (10, 1, 3, "SHOP IN A MALL", "mall.jpg", "Kai mall", 'FOOTFALL NAHI =', '<r>KIRAYA NAHI</r>'),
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
END = round(E(len(LINES) - 1) + 2.5, 2)
H, J, SFX = [], [], []
def sfx(n, t, v=.3): SFX.append(f'<audio id="sx{len(SFX)}" class="clip" src="assets/sfx/{n}.mp3" data-start="{max(0, t):.2f}" data-duration="2" data-track-index="{20 + len(SFX)}" data-volume="{v}"></audio>')
def show(sel, t, until=None, f="{opacity:0, y:30}", to='opacity:1, y:0, duration:.35, ease:"power3.out"'):
    if until is not None and until < t + .55: until = t + .55
    J.append(f'tl.fromTo("{sel}", {f}, {{{to}, immediateRender:false}}, {t:.2f});')
    if until is not None: J.append(f'tl.to("{sel}", {{opacity:0, duration:.25}}, {until - .25:.2f});')

SVG = {
    "plot": '<svg viewBox="0 0 300 220"><rect width="300" height="220" fill="#e9e3d2"/><rect x="0" y="95" width="300" height="30" fill="#9ca3af"/>' + "".join(f'<rect x="{10 + c * 72}" y="{10 + r * 125}" width="62" height="75" fill="#fff" stroke="#555" stroke-width="2"/>' for r in range(2) for c in range(4)) + '<rect x="154" y="135" width="62" height="75" fill="#E9B949" stroke="#111" stroke-width="4"/><text x="185" y="180" text-anchor="middle" font-family="Anton" font-size="22">PATTA</text></svg>',
    "office": '<svg viewBox="0 0 300 220"><rect width="300" height="220" fill="#c7d2fe"/><rect x="60" y="14" width="180" height="200" fill="#e2e8f0" stroke="#334155" stroke-width="3"/>' + "".join(f'<rect x="{72 + j * 42}" y="{26 + i * 38}" width="32" height="26" fill="{"#fff" if (i + j) % 2 else "#93c5fd"}" stroke="#64748b"/>' for i in range(5) for j in range(4)) + '<rect x="80" y="90" width="140" height="34" fill="#E31E24"/><text x="150" y="115" text-anchor="middle" font-family="Anton" font-size="24" fill="#fff">TO LET</text></svg>',
    "floor": '<svg viewBox="0 0 300 220"><rect width="300" height="220" fill="#cfd8e3"/><rect x="70" y="20" width="160" height="190" fill="#f1f5f9" stroke="#334155" stroke-width="3"/>' + "".join(f'<rect x="70" y="{20 + i * 47.5}" width="160" height="47.5" fill="{"#E9B949" if i == 2 else "none"}" stroke="#334155" stroke-width="2"/>' + "".join(f'<rect x="{88 + j * 44}" y="{32 + i * 47.5}" width="28" height="22" fill="#93c5fd"/>' for j in range(3)) for i in range(4)) + '<rect x="40" y="208" width="220" height="10" fill="#7c5c2e"/><text x="236" y="138" font-family="Anton" font-size="17" fill="#111">AAPKA</text></svg>',
}
def media(m, cls="im"):
    return f'<div class="{cls} svgm">{SVG[m[4:]]}</div>' if m.startswith("svg:") else f'<div class="{cls}" style="background-image:url(assets/img/{m})"></div>'

# talking head
if os.path.exists(f"{P}/assets/talk.mp4"):
    H.append(f'<video id="talk" class="clip" src="assets/talk.mp4" data-start="0" data-duration="{END}" data-track-index="2" playsinline></video>')
else:
    H.append('<div id="talk" class="ph"><div class="img" style="background-image:url(assets/img/hawa.jpg)"></div><div class="you"><i>&#127909;</i><b>AAPKA VIDEO</b><span>talking head yahan aayega</span></div></div>')
H.append('<div id="topg"></div><div id="botg"></div>')

# title
H.append('<div id="ttl"><div class="t1">INVEST <i>ya</i> DON&rsquo;T INVEST</div><div class="t2">JAIPUR REAL ESTATE</div></div>')
J.append(f'tl.fromTo("#ttl .t1", {{opacity:0, y:-60}}, {{opacity:1, y:0, duration:.35, ease:"expo.out", immediateRender:false}}, {S(0):.2f});')
J.append(f'tl.fromTo("#ttl .t2", {{opacity:0, scaleX:0}}, {{opacity:1, scaleX:1, duration:.4, ease:"expo.out", immediateRender:false}}, {wt(0, "aur kis") - .1:.2f});')
J.append(f'tl.set("#ttl", {{opacity:1}}, 0);')
sfx("impact-bass-1", S(0), .4); sfx("whoosh", wt(0, "aur kis") - .2, .3)
H.append('<div id="disc">Meri raay &middot; financial advice nahi &middot; har deal alag hoti hai</div>')
show("#disc", S(0) + .5, None, "{opacity:0}", "opacity:1, duration:.4")

# board
cols = [("INVEST", "inv"), ("DON&rsquo;T<br>INVEST", "use")]
bh = '<div id="brd"><div class="cols">'
for c, (hd, cl) in enumerate(cols):
    bh += f'<div class="col {cl}" id="col{c}"><div class="ch">{hd}</div><div class="tiles">'
    for it in [x for x in ITEMS if x[1] == c]:
        n = ITEMS.index(it)
        bh += f'<div class="tile" id="tl{n}"><div class="lb">{it[3]}</div>{media(it[4])}<div class="q">?</div></div>'
    bh += '</div></div>'
bh += '</div></div>'
H.append(bh)
J.append(f'tl.fromTo("#brd", {{opacity:0, y:120}}, {{opacity:1, y:0, duration:.45, ease:"expo.out", immediateRender:false}}, {S(0) + 1.2:.2f});')
J.append(f'tl.fromTo("#brd .tile", {{opacity:0, scale:.7}}, {{opacity:1, scale:1, duration:.25, stagger:.08, ease:"back.out(2)", immediateRender:false}}, {S(0) + 1.5:.2f});')
sfx("whoosh", S(0) + 1.2, .3)
# column focus
J.append(f'tl.to("#col1", {{opacity:.45, duration:.3}}, {S(1) - .1:.2f}); tl.to("#col1", {{opacity:1, duration:.3}}, {S(6) - .1:.2f}); tl.to("#col0", {{opacity:.45, duration:.3}}, {S(6) - .1:.2f}); tl.to("#col0", {{opacity:1, duration:.3}}, {S(11) - .1:.2f});')
J.append(f'tl.fromTo("#col0 .ch", {{scale:1}}, {{scale:1.12, duration:.25, yoyo:true, repeat:1, immediateRender:false}}, {S(1):.2f}); tl.fromTo("#col1 .ch", {{scale:1}}, {{scale:1.12, duration:.25, yoyo:true, repeat:1, immediateRender:false}}, {S(6):.2f});')
sfx("impact-bass-1", S(1), .3); sfx("impact-bass-1", S(6), .3)

# items: big card -> reveal slot -> punch
for n, (k, c, sl, lab, m, pw, p1, p2) in enumerate(ITEMS):
    t = S(k); u = S(k + 1) - .05; PT = wt(k, pw)
    nums = ["EK", "DO", "TEEN", "CHAAR"]
    H.append(f'<div class="big {"g" if c == 0 else "r"}" id="bg{n}"><div class="bn">{nums[sl]}</div>{media(m, "bim")}<div class="bl">{lab}</div><div class="bt">{"&#10004; INVEST" if c == 0 else "&#10008; DON&rsquo;T"}</div></div>')
    J.append(f'tl.fromTo("#bg{n}", {{opacity:0, scale:.6, rotation:{-6 if c == 0 else 6}}}, {{opacity:1, scale:1, rotation:{-2 if c == 0 else 2}, duration:.45, ease:"back.out(1.6)", immediateRender:false}}, {t - .05:.2f});')
    J.append(f'tl.fromTo("#bg{n} .bim", {{scale:1.15}}, {{scale:1, duration:{PT - t:.2f}, ease:"none", immediateRender:false}}, {t:.2f});')
    J.append(f'tl.fromTo("#bg{n} .bt", {{opacity:0, scale:2, rotation:-14}}, {{opacity:1, scale:1, rotation:-8, duration:.3, ease:"back.out(2.5)", immediateRender:false}}, {t + .6:.2f});')
    J.append(f'tl.to("#bg{n}", {{opacity:0, scale:.35, y:{700 if True else 0}, x:{-260 if c == 0 else 260}, duration:.35, ease:"power2.in"}}, {PT - .4:.2f});')
    sfx("whoosh-short", t - .1, .3); sfx("impact-bass-1", t + .05, .25); sfx("click-soft", PT - .05, .3)
    # slot reveal
    J.append(f'tl.to("#tl{n} .q", {{opacity:0, duration:.2}}, {PT - .05:.2f}); tl.fromTo("#tl{n}", {{scale:1}}, {{scale:1.12, duration:.18, yoyo:true, repeat:1, immediateRender:false}}, {PT - .05:.2f});')
    J.append(f'tl.to("#tl{n}", {{boxShadow:"0 0 0 6px {"#22c55e" if c == 0 else "#E31E24"}", duration:.2}}, {PT - .05:.2f}); tl.to("#tl{n}", {{boxShadow:"0 0 0 0px #000", duration:.3}}, {u:.2f});')
    # punch
    H.append(f'<div class="pun" id="pu{n}"><b>{p1}</b><b>{p2}</b></div>')
    J.append(f'tl.fromTo("#pu{n} b", {{opacity:0, y:40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.3, stagger:.2, ease:"back.out(2)", immediateRender:false}}, {PT + .05:.2f}); tl.to("#pu{n}", {{opacity:0, duration:.2}}, {u - .2:.2f}); tl.set("#pu{n}", {{opacity:1}}, 0);')
    sfx("impact-bass-1", PT + .1, .3)

# CTA
H.append('<div id="cta"><div class="cm">COMMENT KARO:</div><div class="cq">aapke paas <y>kaunsi</y> property hai?</div><div class="sh">&#10150; Flat ko investment samajhne waale ko bhejo</div></div>')
show("#cta", S(11) - .1, None, "{opacity:0, y:-40}", 'opacity:1, y:0, duration:.4, ease:"expo.out"')
J.append(f'tl.to("#ttl, #disc", {{opacity:0, duration:.25}}, {S(11) - .3:.2f});')
J.append(f'tl.fromTo("#cta .sh", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.5)", immediateRender:false}}, {wt(11, "bhejo") - .8:.2f});')
sfx("sparkle", S(11), .35)

# captions only on bridge lines (no punch there)
CAPL = [0, 1, 6]
HI = ["invest", "khud use", "nahi"]
def hl(t):
    for h in HI:
        i = t.lower().find(h)
        if i >= 0: t = t[:i] + '<span class="y">' + t[i:i + len(h)] + '</span>' + t[i + len(h):]
    return t
ci = 0
for n in CAPL:
    ph = PH[n]; words = ph["t"].split(); chunks = []; cur = ""
    for w_ in words:
        if cur and len(cur) + 1 + len(w_) > 22: chunks.append(cur); cur = w_
        else: cur = (cur + " " + w_).strip()
    chunks.append(cur); nx = PH[n + 1]["s"]; pos = 0
    for j, c in enumerate(chunks):
        a_, b_ = tchar(n, pos), tchar(n, pos + len(c)); pos += len(c) + 1
        b_ = min(b_ + .2, nx - .05) if j == len(chunks) - 1 else b_
        H.append(f'<div class="cp" id="cp{ci}"><div>{hl(c)}</div></div>')
        J.append(f'tl.fromTo("#cp{ci}", {{opacity:0, scale:.88}}, {{opacity:1, scale:1, duration:.1, immediateRender:false}}, {max(.02, a_ - .04):.2f}); tl.to("#cp{ci}", {{opacity:0, duration:.04}}, {max(a_ + .1, b_ - .04):.2f});')
        ci += 1
H.append('<div id="bug">@ASHWILLPOWER</div>')

CSS = """@font-face{font-family:Anton;src:url(assets/fonts/anton.woff2)}@font-face{font-family:Mont;font-weight:700;src:url(assets/fonts/mont700.woff2)}@font-face{font-family:Mont;font-weight:800;src:url(assets/fonts/mont800.woff2)}@font-face{font-family:Mont;font-weight:900;src:url(assets/fonts/mont900.woff2)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif;background:#000}
#talk{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}#talk.ph .img{position:absolute;inset:0;background-size:cover;background-position:center;filter:blur(6px) brightness(.45)}
#talk .you{position:absolute;left:0;right:0;top:640px;text-align:center;color:rgba(255,255,255,.55)}#talk .you i{font-size:90px;font-style:normal}#talk .you b{display:block;font:400 70px Anton}#talk .you span{font:800 26px Mont}
#topg{position:absolute;left:0;right:0;top:0;height:420px;z-index:3;background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,0))}
#botg{position:absolute;left:0;right:0;bottom:0;height:1000px;z-index:3;background:linear-gradient(0deg,rgba(0,0,0,.85) 55%,rgba(0,0,0,0))}
#ttl{position:absolute;left:0;right:0;top:120px;z-index:20;text-align:center;opacity:0}
#ttl .t1{display:inline-block;padding:10px 40px 14px;border-radius:14px;background:#0b0b0b;font:400 84px/1 Anton;color:#fff;opacity:0}#ttl .t1 i{font-family:Mont;font-weight:900;font-size:60px;color:#bbb}
#ttl .t2{display:block;width:max-content;margin:-6px auto 0;padding:10px 36px 14px;border-radius:14px;background:#0b0b0b;font:400 84px/1 Anton;color:#F5E33E;opacity:0}
#disc{position:absolute;left:0;right:0;top:372px;z-index:20;text-align:center;opacity:0;font:800 22px Mont;color:rgba(255,255,255,.7);text-shadow:0 2px 8px #000}
#brd{position:absolute;left:30px;right:30px;top:1160px;z-index:25;opacity:0;padding:12px;border-radius:20px;background:rgba(15,15,15,.88);border:2px solid rgba(255,255,255,.25)}
#brd .cols{display:flex;gap:12px}.col{flex:1;transform-origin:50% 0}.col+.col{border-left:3px solid #fff;padding-left:12px}
.ch{height:96px;display:flex;align-items:center;justify-content:center;font:900 52px/1 Georgia,serif;letter-spacing:.02em;border-bottom:3px solid #fff;margin-bottom:12px}
.inv .ch{color:#3BE36A;font-size:64px}.use .ch{color:#FF2D3A;font-size:46px;line-height:1}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tile{position:relative;height:270px;border-radius:8px;overflow:hidden;background:#222;opacity:0}
.tile .lb{position:absolute;left:0;right:0;top:0;z-index:2;height:58px;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 6px;background:#B3141C;color:#fff;font:900 22px/1.05 Mont}
.tile .im{position:absolute;left:0;right:0;top:58px;bottom:0;background-size:cover;background-position:center}
.svgm svg{width:100%;height:100%;display:block}.svgm{background:#e9e3d2}
.tile .q{position:absolute;left:0;right:0;top:58px;bottom:0;z-index:3;display:flex;align-items:center;justify-content:center;background:#1b1b1b;font:400 110px Anton;color:#444}
.big{position:absolute;left:190px;width:700px;top:440px;height:560px;z-index:30;opacity:0;border-radius:20px;overflow:hidden;border:6px solid #fff;box-shadow:0 30px 80px rgba(0,0,0,.7);background:#222}
.big .bim{position:absolute;inset:0;background-size:cover;background-position:center}.big .bim.svgm svg{height:100%}
.big .bn{position:absolute;left:0;top:0;z-index:2;padding:6px 26px 10px;border-bottom-right-radius:16px;background:#111;color:#fff;font:400 60px Anton}
.big .bl{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:14px;text-align:center;background:#B3141C;color:#fff;font:400 64px/1 Anton}
.big .bt{position:absolute;right:20px;top:20px;z-index:3;padding:8px 22px;border-radius:10px;font:900 34px Mont;color:#fff;border:4px solid #fff}
.big.g .bt{background:#16a34a}.big.r .bt{background:#E31E24}
.pun{position:absolute;left:30px;right:30px;top:960px;z-index:24;text-align:center}.pun b{opacity:0;display:block;font:900 62px/1.12 Mont;color:#fff;text-shadow:0 4px 0 #000,0 0 30px rgba(0,0,0,.9),0 0 8px #000}r{color:#FF3B3F}y{color:#F5E33E}
#cta{position:absolute;left:0;right:0;top:110px;z-index:22;opacity:0;text-align:center}#cta .cm{display:inline-block;padding:12px 40px;background:#0b0b0b;border-top:3px solid #fff;border-bottom:3px solid #fff;font:400 96px Anton;color:#fff}
#cta .cq{margin-top:16px;font:900 52px Mont;color:#fff;text-shadow:0 4px 20px #000}#cta .sh{display:inline-block;margin-top:24px;padding:14px 30px;border-radius:40px;background:#F5CE3E;color:#111;font:900 32px Mont}
#bug{position:absolute;right:40px;top:44px;z-index:30;font:900 22px Mont;letter-spacing:.1em;color:rgba(255,255,255,.75);text-shadow:0 2px 8px #000}
.cp{position:absolute;left:40px;right:40px;top:990px;text-align:center;opacity:0;z-index:35}.cp div{display:inline-block;padding:4px 20px 8px;border-radius:10px;background:#fff;font:900 56px/1.12 Mont;color:#111;box-shadow:0 8px 24px rgba(0,0,0,.45)}.y{color:#111;background:#F5CE3E;border-radius:6px;padding:0 6px}"""

audio = (f'<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{END}" data-track-index="1" data-volume="1"></audio><audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.1" data-fade-out="1.5"></audio>' if VOICE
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
