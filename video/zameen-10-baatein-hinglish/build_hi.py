import json, re
P = "/home/user/work/landhi/proj"
C = json.load(open("/home/user/work/landhi/cut.json"))
MAP = C["map"]; VIDEO_END = round(C["dur"] - 0.04, 2); ED = 2.6; END = round(VIDEO_END + ED, 2)
def m(t):  # source time -> tightened time
    for a, b, o in MAP:
        if t <= b: return round(o + max(0, t - a), 3)
    return VIDEO_END
SIL = [(2.96,3.27),(3.56,4.15),(6.16,6.50),(9.14,9.57),(9.98,10.26),(13.78,14.48),(14.95,15.25),(17.18,17.40),(18.85,19.39),(19.83,20.13),(24.49,25.01),(25.57,25.95),(29.83,30.23),(30.53,30.96),(31.91,32.42),(34.80,35.14),(36.12,36.62),(37.06,37.31),(38.76,38.97),(40.53,40.97),(41.46,41.64),(44.81,45.43),(45.86,46.20),(50.48,51.74),(52.17,52.35),(53.80,54.07),(54.68,54.89),(58.72,59.83)]
# (source start, source end, words as spoken; *x* = highlight)
LINES = [
 (0.21, 2.96, "Zameen kharidne se pehle in *cheezon* ko achhe se jaan lijiye."),
 (3.27, 9.14, "Ek, bechne wala *asli maalik* hai ya nahi? Uski *pehchaan* aur purane maalikon ki *chain* dekhiye."),
 (9.57, 13.78, "Do, *jamabandi* mein uska naam aur *namantaran* ki entry check kijiye."),
 (14.48, 18.85, "Teen, zameen mein *hissedaar* ya *waaris* hain, toh *sabke sign* hain ya nahi?"),
 (19.39, 24.49, "Chaar, zameen par koi *bank loan,* *court case,* *stay* ya purana *agreement* toh nahi?"),
 (25.01, 29.83, "Paanch, *kheti* ki zameen par *ghar* ya *godaam* banana hai, toh *conversion* zaroori hai."),
 (30.23, 36.12, "Chhe, plot hai toh *patta,* *approved layout* aur *JDA* se verification, ye sab check kijiye."),
 (36.62, 40.53, "Saat, mauke par *naap* karwaiye aur dekhiye *kabza* kiska hai."),
 (40.97, 44.81, "Aath, jo *raasta* dikh raha hai, wo *kaagzon mein darj* hai ya nahi?"),
 (45.43, 50.48, "Nau, zameen *adhigrahan,* *van bhoomi,* *naala,* ya koi *high-tension line* toh nahi hai?"),
 (51.74, 58.72, "Das, *stamp duty,* *registry,* *brokerage* aur *bakaya* jodiye, aur *refund-kabze* ki shartein *likhit mein* lijiye."),
 (59.83, 62.79, "Ye video *save* kar lijiye aur usko *bhejiye* jo zameen dekh raha hai."),
]
# word timing: spread words over the speech parts of each line by length
WT = []  # per line: list of dicts t, em, s
for a, b, txt in LINES:
    parts, cur = [], a
    for x, y in SIL:
        if x > a and y < b: parts.append((cur, x)); cur = y
    parts.append((cur, b))
    words, on = [], False
    for raw in txt.split():
        if raw.startswith("*"): on = True
        words.append({"t": raw.replace("*", ""), "em": on})
        if raw.rstrip(",.?").endswith("*"): on = False
    # assign parts: words split by sentence punctuation onto parts when counts allow
    wl = [len(w["t"]) + 1.5 for w in words]; tot = sum(wl); speech = sum(y - x for x, y in parts)
    acc = 0
    for w, L in zip(words, wl):
        pos = acc / tot * speech; acc += L
        for x, y in parts:
            if pos <= y - x: w["s"] = m(x + pos); break
            pos -= y - x
        else: w["s"] = m(parts[-1][1])
    WT.append(words)
def W(li, sub, n=1, off=0.0):
    k = 0
    for w in WT[li]:
        if sub in w["t"]:
            k += 1
            if k == n: return round(w["s"] + off, 2)
    raise KeyError((li, sub))
LS = [m(a) for a, _, _ in LINES]; LE = [m(b) for _, b, _ in LINES]

# ---------- captions ----------
toks = [w for ws in WT[1:] for w in ws]
def glen(g): return len(" ".join(w["t"] for w in g))
groups, cur = [], []
lineof = {id(w): i for i, ws in enumerate(WT) for w in ws}
for i, w in enumerate(toks):
    cur.append(w); nxt = toks[i + 1] if i + 1 < len(toks) else None
    brk = nxt is None or glen(cur + [nxt]) > 22 or w["t"][-1] in "?." or (w["t"][-1] == "," and glen(cur) >= 14) or lineof[id(nxt)] != lineof[id(w)]
    if brk: groups.append(cur); cur = []
caps = []
for gi, g in enumerate(groups):
    nx = groups[gi + 1][0]["s"] - 0.04 if gi + 1 < len(groups) else VIDEO_END
    caps.append((round(max(0.05, g[0]["s"] - 0.06), 2), round(min(nx, g[-1]["s"] + 0.9), 2), g))

FONTS = """
    @font-face { font-family: "Deva"; src: url("assets/fonts/deva.woff2") format("woff2"); font-weight: 100 900; }
    @font-face { font-family: "Inter"; src: url("assets/fonts/inter.woff2") format("woff2"); font-weight: 100 900; }
    @font-face { font-family: "Anton"; src: url("assets/fonts/anton.woff2") format("woff2"); }
"""
F = '"Inter", sans-serif'
BASE = FONTS + f"""
    #root {{ position: absolute; inset: 0; pointer-events: none; overflow: hidden; }}
    .host {{ position: absolute; inset: 0; }}
    .ins {{ position: absolute; inset: 0; background: radial-gradient(110% 70% at 50% 28%, #33261C 0%, #1B140F 62%, #120D0A 100%); }}
    .grain {{ position: absolute; inset: 0; opacity: 0.05; background-image: radial-gradient(rgba(255,240,220,0.9) 1px, transparent 1px); background-size: 6px 6px; }}
    .bug {{ position: absolute; left: 96px; top: 190px; font-family: "Inter", sans-serif; font-weight: 700; font-size: 26px; letter-spacing: 0.24em; color: rgba(243,231,211,0.6); z-index: 5; text-shadow: 0 1px 6px rgba(0,0,0,.6); }}
    .panel {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1100px; overflow: hidden; }}
    .panel video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1100px; object-fit: cover; }}
    .panel-fade {{ position: absolute; left: 0; right: 0; top: 840px; height: 262px; background: linear-gradient(180deg, rgba(18,13,10,0), #120D0A); }}
    .rep {{ position: absolute; right: 96px; top: 960px; font-family: {F}; font-weight: 600; font-size: 28px; color: rgba(243,231,211,0.7); }}
    .note {{ position: absolute; left: 96px; top: 960px; font-family: {F}; font-weight: 600; font-size: 28px; color: rgba(201,183,156,0.85); white-space: nowrap; }}
    .ln {{ fill: none; stroke: #F3E7D3; stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; }}
    .ln-a {{ fill: none; stroke: #E3A23B; stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; }}
    .draw {{ stroke-dasharray: 1; stroke-dashoffset: 1; }}
    .tag {{ position: absolute; display: inline-flex; align-items: center; gap: 14px; padding: 12px 26px 16px; border-radius: 16px; background: rgba(27,20,15,0.86); border: 1.5px solid rgba(243,231,211,0.25); font-family: {F}; font-weight: 800; font-size: 46px; color: #F3E7D3; white-space: nowrap; }}
    .tag.amb {{ border-color: #E3A23B; background: rgba(60,38,14,0.92); }}
    .tag.big {{ font-size: 64px; padding: 14px 32px 20px; }}
    .tag i {{ font-style: normal; display: inline-flex; width: 48px; height: 48px; border-radius: 50%; background: #E3A23B; color: #1B140F; align-items: center; justify-content: center; font-size: 30px; font-weight: 900; font-family: "Inter"; }}
    .tag i.x {{ background: #E3A23B; }}
    .serif {{ font-family: {F}; font-weight: 800; color: #F3E7D3; }}
    .lbl {{ font-family: {F}; font-weight: 700; font-size: 34px; color: #C9B79C; white-space: nowrap; }}
    .row {{ position: absolute; left: 96px; right: 96px; height: 92px; display: flex; align-items: center; gap: 22px; border-bottom: 1px solid rgba(243,231,211,0.16); font-family: {F}; font-weight: 800; font-size: 50px; color: #F3E7D3; }}
    .row b {{ display: inline-flex; width: 54px; height: 54px; border-radius: 12px; border: 2px solid #E3A23B; align-items: center; justify-content: center; color: #E3A23B; font-size: 32px; font-family: "Inter"; }}
"""
INSERTS = []
def rel(t, s): return round(t - s, 2)
SPECS = []
def scene(cid, start, end, body, js, videos=()):
    SPECS.append([cid, start, end, body, js, videos])
def write_scene(cid, start, end, body, js, videos=(), last=False):
    start, end = round(start, 2), round(end, 2)
    dur = round(end - start, 2); INSERTS.append((cid, start, dur))
    vids = "".join(f'<div class="panel" id="{cid}-pw{k}"><video id="{cid}-v{k}" class="clip" src="assets/broll/{src}.mp4" data-start="0" data-duration="{dur}" muted playsinline></video></div>' for k, src in enumerate(videos))
    html = f"""<template>
  <style>{BASE}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
    <div id="{cid}-host" class="host clip" data-start="0" data-duration="{dur}"><div id="{cid}-bg" class="ins"><div class="grain"></div></div></div>
    <div id="{cid}-vids">{vids}</div>
    <div id="{cid}-fg" class="host"><div class="bug">ASHWILLPOWER</div><div class="body" style="position:absolute;inset:0;transform:translateY(90px)">{body}</div></div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      const IN = (sel, t, f, to) => tl.fromTo(sel, Object.assign({{ opacity: 0, y: 16 }}, f || {{}}), Object.assign({{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, to || {{}}), Math.max(0, t));
      const DRAW = (sel, t, d) => tl.fromTo(sel, {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: d || 0.8, ease: "power2.inOut" }}, Math.max(0, t));
      tl.set(Array.from(document.querySelectorAll("#{cid}-fg .tag, #{cid}-fg .row, #{cid}-fg .pop")), {{ opacity: 0 }}, 0);
      tl.fromTo(["#{cid}-bg", "#{cid}-vids", "#{cid}-fg"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.18, ease: "power2.out" }}, 0);
      tl.fromTo("#{cid}-vids", {{ scale: 1.06 }}, {{ scale: 1.0, duration: {dur}, ease: "none" }}, 0);
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""
    open(f"{P}/compositions/{cid}.html", "w").write(html)
def tins(cid, s, items):  # items: (id, time)
    return "\n".join(f'      IN("#{cid}-{i}", {rel(t, s)});' for i, t in items)

FADE = '<div class="panel-fade"></div><div class="rep">Representative footage</div>'
DOC = lambda x, y, w, h: f'<rect class="ln" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>' + "".join(f'<path class="ln" style="stroke-width:3;opacity:.5" d="M{x+24} {y+44+k*30} H{x+w-24-(k%2)*40}"/>' for k in range(int((h-60)/30)))
NOTE = '<div class="note">Illustrative</div>'

# 01 owner
s, e = W(1, "bechne", off=-0.1), W(1, "aur", off=-0.05)
scene("c1a", s, e, FADE + '<div class="tag big amb pop" style="left:96px;top:760px" id="c1a-t">Asli maalik?</div><div class="tag pop" style="left:96px;top:300px" id="c1a-t2">Seller ki pehchaan</div>',
      tins("c1a", s, [("t", W(1, "asli")), ("t2", W(1, "pehchaan"))]), ["docs"])
s, e = e, LE[1] + 0.15
scene("c1b", s, e, f"""
      <svg style="position:absolute;left:96px;top:300px;width:888px;height:388px" viewBox="0 0 960 420">
        <g id="c1b-d1">{DOC(20,40,230,300)}</g><g id="c1b-d2">{DOC(365,40,230,300)}</g><g id="c1b-d3">{DOC(710,40,230,300)}</g>
        <path id="c1b-a1" class="ln-a draw" pathLength="1" d="M252 190 H362"/><path id="c1b-a2" class="ln-a draw" pathLength="1" d="M597 190 H707"/></svg>
      <div class="lbl" style="position:absolute;left:96px;top:240px">Purane maalik → naya maalik</div>
      <div class="tag big amb pop" style="left:96px;top:760px" id="c1b-t">Ownership chain</div>{NOTE}""",
      f"""      IN("#c1b-d1", 0.05); IN("#c1b-d2", 0.35); DRAW("#c1b-a1", 0.35, 0.35); IN("#c1b-d3", 0.7); DRAW("#c1b-a2", 0.7, 0.35);
      IN("#c1b-t", {rel(W(1, "chain"), s)});""")
# 02 records
s, e = W(2, "jamabandi", off=-0.15), W(2, "aur", off=-0.05)
scene("c2a", s, e, FADE + '<div class="tag big amb pop" style="left:96px;top:760px" id="c2a-t">Jamabandi mein naam</div>', tins("c2a", s, [("t", W(2, "jamabandi"))]), ["mag"])
s, e = e, LE[2] + 0.15
scene("c2b", s, e, f"""
      <svg style="position:absolute;left:96px;top:300px;width:888px;height:388px" viewBox="0 0 960 420"><g id="c2b-d1">{DOC(20,20,380,380)}</g><g id="c2b-d2">{DOC(560,20,380,380)}</g>
        <path id="c2b-ar" class="ln-a draw" pathLength="1" d="M420 210 H540 M515 190 L540 210 L515 230"/></svg>
      <div class="serif" style="position:absolute;left:100px;top:730px;font-size:52px">Revenue record</div>
      <div class="serif" id="c2b-h2" style="position:absolute;left:600px;top:730px;font-size:52px;color:#E3A23B">Namantaran</div>
      <div class="lbl" id="c2b-s" style="position:absolute;left:600px;top:810px">Maalik badalne ki entry</div>{NOTE}""",
      f"""      IN("#c2b-d1", 0.05); DRAW("#c2b-ar", {rel(W(2, "namantaran"), s)}, 0.4); IN("#c2b-d2", {rel(W(2, "namantaran"), s)}); IN("#c2b-h2", {rel(W(2, "namantaran"), s)}); IN("#c2b-s", {rel(W(2, "entry"), s)});""")
# 03 right to sell
s, e = W(3, "zameen", off=-0.1), W(3, "toh", off=-0.05)
scene("c3a", s, e, FADE + '<div class="tag big amb pop" style="left:96px;top:760px" id="c3a-t">Hissedaar?</div>', tins("c3a", s, [("t", W(3, "hissedaar"))]), ["sign1"])
s, e = e, LE[3] + 0.15
scene("c3b", s, e, f"""
      <svg style="position:absolute;left:96px;top:260px;width:888px;height:481px" viewBox="0 0 960 520">
        <rect class="ln-a" x="380" y="200" width="200" height="150" rx="6" style="fill:rgba(227,162,59,0.12)"/>
        <text x="480" y="290" text-anchor="middle" style="font-family:Inter;font-weight:800;font-size:46px;fill:#E3A23B">Zameen</text>
        <path class="ln" d="M180 120 L380 230 M780 120 L580 230"/><path class="ln" d="M480 470 L480 350"/>
        <circle class="ln" cx="150" cy="100" r="42"/><circle class="ln" cx="810" cy="100" r="42"/><circle class="ln" cx="480" cy="480" r="36"/></svg>
      <div class="tag" style="left:96px;top:430px">Hissedaar</div><div class="tag" style="left:730px;top:430px">Hissedaar</div>
      <div class="tag" style="left:560px;top:700px">Waaris</div>
      <div class="tag big amb pop" id="c3b-t2" style="left:96px;top:800px">Sabke sign zaroori</div>{NOTE.replace('class="note"', 'class="note" style="left:auto;right:96px"')}""",
      f"""      IN("#c3b-t2", {rel(W(3, "sabke"), s)});""")
# 04 loans & disputes
s, e = W(4, "zameen", off=-0.1), W(4, "court", off=-0.05)
scene("c4a", s, e, FADE + '<div class="tag big amb pop" style="left:96px;top:760px" id="c4a-t">Bank loan?</div>', tins("c4a", s, [("t", W(4, "bank"))]), ["mort"])
s, e = e, LE[4] + 0.15
items4 = [("Court case", W(4, "court")), ("Stay order", W(4, "stay")), ("Purana agreement", W(4, "agreement"))]
rows4 = "".join(f'<div class="row" id="c4b-r{k}" style="top:{640 + k*96}px;left:120px;right:120px"><b>&#10007;</b>{n}</div>' for k, (n, _) in enumerate(items4))
scene("c4b", s, e, FADE + '<div style="position:absolute;left:72px;right:72px;top:610px;height:340px;border-radius:24px;background:rgba(18,13,10,0.84)"></div>' + rows4,
      "\n".join(f'      IN("#c4b-r{k}", {rel(t, s)}, {{ x: -20, y: 0 }}, {{ x: 0 }});' for k, (_, t) in enumerate(items4)), ["statue"])
# 05 permitted use
s, e = W(5, "kheti", off=-0.15), LE[5] + 0.15
tiles = [("home", "Ghar", W(5, "ghar")), ("wh", "Godaam", W(5, "godaam"))]
tile_html = "".join(f'<div class="pop" id="c5a-k{k}" style="position:absolute;left:{96 + k*452}px;top:560px;width:436px;height:330px;border-radius:20px;overflow:hidden;border:2px solid rgba(243,231,211,0.35)"><video id="c5a-tv{k}" class="clip" src="assets/broll/{src}.mp4" data-start="{max(0, rel(t, s) - 0.1)}" data-duration="{round(e - s - max(0, rel(t, s) - 0.1), 2)}" muted playsinline style="position:absolute;left:0;top:0;width:436px;height:330px;object-fit:cover"></video><div style="position:absolute;left:0;right:0;bottom:0;padding:8px 18px 14px;background:linear-gradient(180deg,rgba(18,13,10,0),rgba(18,13,10,.9));font-family:Inter;font-weight:800;font-size:48px;color:#F3E7D3">{n}</div></div>' for k, (src, n, t) in enumerate(tiles))
scene("c5a", s, e, FADE + '<div class="tag pop" style="left:96px;top:300px" id="c5a-t0">Kheti ki zameen</div>' + tile_html + '<div class="tag amb pop" style="left:96px;top:910px" id="c5a-t1">Conversion zaroori</div>',
      "\n".join(f'      IN("#c5a-k{k}", {rel(t, s) - 0.05}, {{ scale: 0.94 }}, {{ scale: 1 }});' for k, (_, _, t) in enumerate(tiles)) + f'\n      IN("#c5a-t0", 0.1); IN("#c5a-t1", {rel(W(5, "conversion"), s)});', ["field"])
# 06 approvals
s, e = W(6, "plot", off=-0.15), LE[6] + 0.15
plots = "".join(f'<rect class="ln c6-p" x="{20+c*88}" y="{20+r*110 + (40 if r>=2 else 0)}" width="78" height="100" rx="4"/>' for r in range(4) for c in range(5))
items6 = [("Patta", W(6, "patta")), ("Approved layout", W(6, "approved")), ("JDA se jaanch", W(6, "JDA"))]
rows6 = "".join(f'<div class="tag pop" id="c6-c{k}" style="left:520px;top:{330 + k*120}px;font-size:42px"><i>&#10003;</i>{n}</div>' for k, (n, _) in enumerate(items6))
scene("c6", s, e, f"""
      <svg style="position:absolute;left:96px;top:300px;width:400px;height:480px" viewBox="0 0 460 540">{plots}<path class="ln-a" d="M10 255 H450" style="stroke-width:6"/></svg>{rows6}
      <div class="tag amb pop" id="c6-j" style="left:96px;top:820px;font-size:40px">JDA = Jaipur Development Authority</div>
      <div class="note">Illustrative layout · not an official document</div>""",
      "      tl.fromTo('.c6-p', { opacity: 0 }, { opacity: 1, duration: 0.2, stagger: 0.015 }, 0.05);\n" +
      "\n".join(f'      IN("#c6-c{k}", {rel(t, s)}, {{ x: -16, y: 0 }}, {{ x: 0 }});' for k, (_, t) in enumerate(items6)) + f'\n      IN("#c6-j", {rel(W(6, "JDA") + 0.3, s)});')
# 07 measure & possession
s, e = W(7, "mauke", off=-0.15), LE[7] + 0.15
scene("c7", s, e, f"""
      <svg style="position:absolute;left:96px;top:260px;width:888px;height:555px" viewBox="0 0 960 600">
        <g id="c7-ts"><path class="ln" d="M100 560 L150 380 L200 560 M150 380 V340"/><rect class="ln-a" x="120" y="290" width="60" height="50" rx="6"/><path class="ln" d="M180 315 H220"/></g>
        <path id="c7-plot" class="ln-a draw" pathLength="1" style="fill:rgba(227,162,59,0.10)" d="M400 140 L860 100 L900 460 L440 510 Z"/>
        <g id="c7-pins"><rect class="ln" x="390" y="120" width="20" height="40"/><rect class="ln" x="850" y="80" width="20" height="40"/><rect class="ln" x="890" y="440" width="20" height="40"/><rect class="ln" x="430" y="490" width="20" height="40"/></g>
        <path class="ln" style="stroke-dasharray:10 12;opacity:.6" d="M220 315 L400 140"/></svg>
      <div class="tag pop" id="c7-t1" style="left:500px;top:420px">Boundary + area</div>
      <div class="tag big amb pop" id="c7-t3" style="left:96px;top:800px">Kabza kiska?</div>{NOTE.replace('class="note"', 'class="note" style="left:auto;right:96px"')}""",
      f"""      IN("#c7-ts", 0.05); DRAW("#c7-plot", 0.15, 0.8); IN("#c7-pins", {rel(W(7, "naap"), s)});
      IN("#c7-t1", {rel(W(7, "naap"), s)}); IN("#c7-t3", {rel(W(7, "kabza"), s)});""")
# 08 legal access
s, e = W(8, "jo", off=-0.1), W(8, "wo", off=-0.05)
scene("c8a", s, e, FADE + '<div class="tag big pop" style="left:96px;top:760px" id="c8a-t">Dikhne wala raasta…</div>', tins("c8a", s, [("t", W(8, "raasta"))]), ["road"])
s, e = e, LE[8] + 0.15
scene("c8b", s, e, """
      <svg style="position:absolute;left:96px;top:260px;width:888px;height:555px" viewBox="0 0 960 600">
        <path class="ln" style="stroke-width:26;opacity:.3" d="M0 560 H960"/><path class="ln" style="stroke-dasharray:22 16" d="M0 560 H960"/>
        <rect class="ln-a" x="640" y="60" width="260" height="190" rx="6" style="fill:rgba(227,162,59,0.12)"/>
        <rect class="ln" style="opacity:.4" x="300" y="60" width="300" height="400" rx="6"/>
        <path class="ln" style="opacity:.55" d="M170 548 C190 420 300 330 470 300 C560 285 600 250 640 230"/>
        <path id="c8b-legal" class="ln-a draw" pathLength="1" d="M780 548 V250"/></svg>
      <div class="serif" style="position:absolute;left:715px;top:395px;font-size:46px;color:#E3A23B">Plot</div>
      <div class="tag" style="left:96px;top:300px;font-size:38px">Kachcha raasta ✗</div>
      <div class="tag big amb pop" id="c8b-t" style="left:96px;top:880px">Kaagzon mein darj ✓</div>""" + NOTE.replace('class="note"', 'class="note" style="left:auto;right:96px;top:110px"'),
      f'      DRAW("#c8b-legal", {rel(W(8, "kaagzon"), s)}, 0.6); IN("#c8b-t", {rel(W(8, "kaagzon"), s)});')
# 09 restrictions
s, e = W(9, "zameen", off=-0.1), W(9, "van", off=-0.05)
scene("c9a", s, e, FADE + '<div class="tag big amb pop" style="left:96px;top:760px" id="c9a-t">Adhigrahan?</div>', tins("c9a", s, [("t", W(9, "adhigrahan"))]), ["clear"])
s, e = e, W(9, "ya", off=-0.05)
scene("c9b", s, e, FADE + '<div class="tag pop" style="left:96px;top:300px" id="c9b-t0">Van bhoomi</div><div class="tag big amb pop" style="left:96px;top:760px" id="c9b-t">Naala</div>',
      tins("c9b", s, [("t0", W(9, "van")), ("t", W(9, "naala"))]), ["flood"])
s, e = e, LE[9] + 0.15
scene("c9c", s, e, FADE + '<div class="tag big amb pop" style="left:96px;top:760px" id="c9c-t">High-tension line</div>', tins("c9c", s, [("t", W(9, "high-tension"))]), ["ht"])
# 10 costs + written terms
s, e = W(10, "stamp", off=-0.15), W(10, "refund", off=-0.05)
items10 = [("Stamp duty", W(10, "stamp")), ("Registry", W(10, "registry")), ("Brokerage", W(10, "brokerage")), ("Bakaya", W(10, "bakaya"))]
rows10 = "".join(f'<div class="row" id="c10a-r{k}" style="top:{320 + k*104}px"><b>+</b>{n}</div>' for k, (n, _) in enumerate(items10))
scene("c10a", s, e, rows10 + '<div class="lbl" style="position:absolute;left:96px;top:250px;color:#E3A23B">Poora kharcha jodiye</div>' + f'<div class="tag big amb pop" id="c10a-t" style="left:96px;top:800px">= Asli keemat</div>',
      "\n".join(f'      IN("#c10a-r{k}", {rel(t, s)}, {{ x: -20, y: 0 }}, {{ x: 0 }});' for k, (_, t) in enumerate(items10)) + f'\n      IN("#c10a-t", {rel(W(10, "jodiye"), s)});')
s, e = e, LE[10] + 0.15
items10b = [("Refund ki shart", W(10, "refund")), ("Kabze ki shart", W(10, "shartein"))]
rows10b = "".join(f'<div class="tag pop" id="c10b-c{k}" style="left:96px;top:{300 + k*120}px"><i>&#10003;</i>{n}</div>' for k, (n, _) in enumerate(items10b))
scene("c10b", s, e, FADE + rows10b + '<div class="tag big amb pop" style="left:96px;top:760px" id="c10b-w">Sab likhit mein</div>',
      "\n".join(f'      IN("#c10b-c{k}", {rel(t, s)}, {{ x: -20, y: 0 }}, {{ x: 0 }});' for k, (_, t) in enumerate(items10b)) + f'\n      IN("#c10b-w", {rel(W(10, "likhit"), s)});', ["sign2"])

# CTA — share card
s = LE[10] + 0.1
scene("c11", s, VIDEO_END, """
      <div style="position:absolute;left:0;right:0;top:330px;text-align:center">
        <svg id="c11-ic" width="220" height="220" viewBox="0 0 100 100" style="display:inline-block"><circle cx="72" cy="22" r="11" class="ln-a" style="fill:rgba(227,162,59,.2)"/><circle cx="28" cy="50" r="11" class="ln-a" style="fill:rgba(227,162,59,.2)"/><circle cx="72" cy="78" r="11" class="ln-a" style="fill:rgba(227,162,59,.2)"/><path class="ln-a" d="M38 45 L62 27 M38 55 L62 73"/></svg>
        <div class="pop" id="c11-a" style="font:400 190px/1 Anton;color:#F5B04A;margin-top:20px">SHARE KARO</div>
        <div class="pop" id="c11-b" style="font:800 50px/1.3 Inter;color:#F3E7D3;margin-top:24px">Jo zameen dekh raha hai,<br>usko bhejiye</div>
      </div>""",
      f'''      IN("#c11-ic", 0.05, {{ scale: .6 }}, {{ scale: 1 }}); IN("#c11-a", {rel(W(11, "save"), s)}, {{ scale: 1.3 }}, {{ scale: 1 }}); IN("#c11-b", {rel(W(11, "bhejiye"), s)});''')
for i, sp in enumerate(SPECS):
    if i + 1 < len(SPECS): sp[2] = max(sp[2], SPECS[i + 1][1] + 0.2)
    write_scene(*sp)

# ---------- chrome ----------
HEADS = ["Maalik ki jaanch", "Zameen ke records", "Bechne ka haq", "Loan aur vivaad", "Zameen ka upyog", "Approvals ki jaanch", "Naap aur kabza", "Legal raasta", "Rok aur risk", "Kharcha + likhit shartein"]
CHECKS = [(round(LS[k + 1] - 0.05, 2), HEADS[k]) for k in range(10)]
cards = [(f"hd-{k+1}", t, (CHECKS[k+1][0] if k + 1 < 10 else LS[11] - 0.05), f"{k+1:02d}/10", h) for k, (t, h) in enumerate(CHECKS)]
hd_html = "".join(f'<div id="{i}" class="hd"><div class="hd-c">{c}</div><div class="hd-h">{h}</div></div>' for i, _, _, c, h in cards)
js = "".join(f"""
      tl.fromTo("#{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, {t});
      tl.fromTo("#{i} .hd-c", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {t});
      tl.fromTo("#{i} .hd-h", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {round(t + 0.06, 2)});
      tl.to("#{i}", {{ opacity: 0, duration: 0.15, ease: "power2.in" }}, {round(e - 0.15, 2)});""" for i, t, e, _, _ in cards)
open(f"{P}/compositions/chrome.html", "w").write(f"""<template>
  <style>{BASE}
    .hd {{ position: absolute; left: 96px; top: 1226px; max-width: 820px; display: flex; align-items: center; gap: 22px; padding: 12px 28px 16px 18px; border-radius: 18px; background: rgba(27,20,15,0.9); border-left: 6px solid #E3A23B; opacity: 0; }}
    .hd-c {{ font-family: "Inter", sans-serif; font-weight: 900; font-size: 46px; color: #1B140F; background: #E3A23B; border-radius: 12px; padding: 4px 14px; }}
    .hd-h {{ font-family: {F}; font-weight: 800; font-size: 54px; line-height: 1.2; color: #F3E7D3; white-space: nowrap; }}
    @font-face {{ font-family: "Anton"; src: url("assets/fonts/anton.woff2") format("woff2"); }}
    #op {{ position: absolute; left: 0; right: 0; top: 1215px; text-align: center; transform-origin: 50% 50%; }}
    .cv1 {{ font: 400 100px/1.0 Anton; color: #FFF8EE; letter-spacing: .01em; text-shadow: 0 6px 0 #1B140F, 0 0 30px rgba(0,0,0,.75); -webkit-text-stroke: 3px #1B140F; paint-order: stroke fill; }}
    .cv2 {{ font: 400 150px/1.0 Anton; color: #F5B04A; margin-top: 6px; text-shadow: 0 8px 0 #1B140F, 0 0 40px rgba(0,0,0,.8); -webkit-text-stroke: 4px #1B140F; paint-order: stroke fill; }}
    .cv2 span {{ color: #FFF8EE; }}
    .cv3 {{ display: inline-block; margin-top: 12px; font: 900 36px Inter; letter-spacing: .22em; color: #1B140F; background: #F5B04A; padding: 8px 26px; border-radius: 10px; }}
    #op-old {{ position: absolute; left: 96px; right: 120px; top: 1180px; padding: 12px 28px 18px; border-radius: 20px; background: rgba(27,20,15,0.9); border-left: 6px solid #E3A23B; }}
    #op-a {{ font-family: {F}; font-weight: 800; font-size: 50px; white-space: nowrap; color: #F3E7D3; line-height: 1.25; }}
    #op-b {{ font-family: {F}; font-weight: 900; font-size: 56px; white-space: nowrap; color: #E3A23B; line-height: 1.25; }}
    #pg {{ position: absolute; left: 96px; right: 164px; top: 1196px; display: flex; gap: 10px; opacity: 0; }}
    #pg i {{ flex: 1; height: 8px; border-radius: 4px; background: rgba(27,20,15,0.55); box-shadow: 0 0 0 1px rgba(243,231,211,0.25); }}
  </style>
  <div id="root" data-composition-id="chrome" data-width="1080" data-height="1920">
    <div id="chrome-host" class="host clip" data-start="0" data-duration="{VIDEO_END}">
      <div id="op"><div class="cv1">ZAMEEN KHARIDNE</div><div class="cv1">SE PEHLE</div><div class="cv2"><span>10</span> BAATEIN</div><div class="cv3">SHARE KARO</div></div>
      <div id="pg">{"".join(f'<i id="pg-{k+1}"></i>' for k in range(10))}</div>
      {hd_html}<div id="hd-end" class="hd"><div class="hd-h">Share karo</div></div>
    </div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#op", {{ scale: 1 }}, {{ scale: 1.05, duration: {round(LS[1] - 0.3, 2)}, ease: "none" }}, 0);
      tl.fromTo(".cv3", {{ scale: 1 }}, {{ scale: 1.12, duration: .18, yoyo: true, repeat: 3, ease: "power1.inOut" }}, 0.4);
      tl.to("#op", {{ opacity: 0, y: -10, duration: 0.2, ease: "power2.in" }}, {round(LS[1] - 0.25, 2)});
      tl.fromTo("#pg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {LS[1]});
      tl.to("#pg", {{ opacity: 0, duration: 0.2 }}, {LS[11] - 0.1});{"".join(f'''
      tl.fromTo("#pg-{k+1}", {{ backgroundColor: "rgba(27,20,15,0.55)" }}, {{ backgroundColor: "#E3A23B", duration: 0.2 }}, {t});''' for k, (t, _) in enumerate(CHECKS))}{js}
      window.__timelines["chrome"] = tl;
    }})();
  </script>
</template>
""")

# ---------- captions ----------
spans = [f'<div id="cp-{gi}" class="cp"><div class="cp-in">' + " ".join(f'<span class="w{" em" if w["em"] else ""}">{w["t"]}</span>' for w in g) + "</div></div>" for gi, (a, b, g) in enumerate(caps)]
data = [[a, b, [w["s"] for w in g]] for a, b, g in caps]
open(f"{P}/compositions/captions.html", "w").write("""<template>
  <style>""" + FONTS + """
    #root { position: absolute; inset: 0; pointer-events: none; }
    .cp { position: absolute; left: 96px; width: 820px; top: 1400px; display: flex; justify-content: center; opacity: 0; }
    .cp-in { max-width: 820px; text-align: center; padding: 8px 26px 16px; border-radius: 18px; background: rgba(20,14,10,0.84);
      font-family: "Inter", sans-serif; font-weight: 800; font-size: 58px; line-height: 1.25; color: #FFF8EE; }
    .w { opacity: 0.6; }
    .w.em { color: #F5B04A; }
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
    """ + "\n    ".join(spans) + """
  </div>
  <script>
    (function () {
      const tl = gsap.timeline({ paused: true });
      const G = """ + json.dumps(data) + """;
      G.forEach(([open, close, starts], i) => {
        const g = document.getElementById("cp-" + i);
        const ws = g.querySelectorAll(".w");
        tl.fromTo(g, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.1, ease: "power2.out" }, open);
        ws.forEach((w, k) => tl.fromTo(w, { opacity: 0.6 }, { opacity: 1, duration: 0.08, ease: "none" }, starts[k]));
        tl.to(g, { opacity: 0, duration: 0.08 }, close - 0.08);
        tl.set(g, { opacity: 0, visibility: "hidden" }, close);
      });
      window.__timelines["captions"] = tl;
    })();
  </script>
</template>
""")

# ---------- closing card ----------
items = ["Asli maalik", "Jamabandi + namantaran", "Sabke sign", "Loan / case / stay", "Conversion", "Patta + layout", "Naap + kabza", "Darj raasta", "Adhigrahan / van bhoomi", "Kharcha + likhit shartein"]
lis = "".join(f'<div class="ec-i"><b>{k+1:02d}</b>{t}</div>' for k, t in enumerate(items))
open(f"{P}/compositions/endcard.html", "w").write(f"""<template>
  <style>{BASE}
    #ec-t {{ position: absolute; left: 96px; right: 96px; top: 340px; font-family: {F}; font-weight: 800; font-size: 92px; line-height: 1.25; color: #F3E7D3; }}
    #ec-t em {{ font-style: normal; color: #E3A23B; }}
    #ec-l {{ position: absolute; left: 96px; right: 96px; top: 760px; display: grid; grid-template-columns: 1fr 1fr; gap: 40px 26px; }}
    .ec-i {{ font-family: {F}; font-weight: 700; font-size: 38px; color: #F3E7D3; display: flex; gap: 14px; align-items: baseline; white-space: nowrap; }}
    .ec-i b {{ font-family: "Inter"; font-weight: 800; font-size: 30px; color: #E3A23B; }}
    #ec-b {{ position: absolute; left: 0; right: 0; top: 1420px; text-align: center; font-family: "Inter"; font-weight: 700; font-size: 34px; letter-spacing: 0.3em; color: #C9B79C; }}
  </style>
  <div id="root" data-composition-id="endcard" data-width="1080" data-height="1920">
    <div id="endcard-host" class="host clip" data-start="0" data-duration="{ED}">
      <div id="endcard-bg" class="ins"><div class="grain"></div>
        <div id="ec-t">Ye checklist <em>share kijiye.</em></div>
        <div id="ec-l">{lis}</div><div id="ec-b">ASHWILLPOWER</div>
      </div>
    </div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#endcard-bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, 0);
      tl.fromTo("#ec-t", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.15);
      tl.fromTo(".ec-i", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.25, stagger: 0.05, ease: "power3.out" }}, 0.35);
      tl.fromTo("#ec-b", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 0.8);
      window.__timelines["endcard"] = tl;
    }})();
  </script>
</template>
""")

# ---------- root ----------
hosts = "\n".join(f'      <div id="{c}" class="scene" style="z-index: 4" data-composition-id="{c}" data-composition-src="compositions/{c}.html" data-start="{s}" data-duration="{d}" data-track-index="{1 + k % 2}" data-track-kind="graphics" data-width="1080" data-height="1920"></div>' for k, (c, s, d) in enumerate(INSERTS))
sfx = [f'      <audio id="sfx-chk-{k+1}" class="clip" src="assets/sfx/click-soft.mp3" data-start="{t}" data-duration="0.36" data-track-index="{11 + k % 2}" data-volume="0.32"></audio>' for k, (t, _) in enumerate(CHECKS)]
sfx.append(f'      <audio id="sfx-end" class="clip" src="assets/sfx/chime.mp3" data-start="{VIDEO_END}" data-duration="2.2" data-track-index="13" data-volume="0.16" data-fade-out="0.8"></audio>')
# punch-ins alternate at every jump cut to hide it
cuts = [round(o, 2) for _, _, o in MAP[1:]]
PUNCH = [(0, 1.0)] + [(t, 1.0 if k % 2 else 1.07) for k, t in enumerate(cuts)]
open(f"{P}/index.html", "w").write(f"""<!doctype html>
<html lang="hi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #120D0A; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #ground {{ position: absolute; inset: 0; background: #120D0A; }}
      #cam {{ position: absolute; inset: 0; transform-origin: 50% 30%; }}
      #avatar {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .scene {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-fps="30">
      <div id="ground"></div>
      <div id="cam" style="z-index: 1">
        <video id="avatar" class="clip" src="assets/avatar.mp4" data-start="0" data-duration="{VIDEO_END}" data-track-index="0" playsinline data-has-audio="true" data-volume="1"></video>
      </div>
{hosts}
      <div id="chrome" class="scene" style="z-index: 6" data-composition-id="chrome" data-composition-src="compositions/chrome.html" data-start="0" data-duration="{VIDEO_END}" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <div id="captions" class="scene" style="z-index: 7" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{VIDEO_END}" data-track-index="4" data-track-kind="captions" data-width="1080" data-height="1920"></div>
      <div id="endcard" class="scene" style="z-index: 9" data-composition-id="endcard" data-composition-src="compositions/endcard.html" data-start="{VIDEO_END}" data-duration="{ED}" data-track-index="5" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="10" data-volume="0.45" data-fade-in="0.5" data-fade-out="1.5"></audio>
{chr(10).join(sfx)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {json.dumps(PUNCH)}.forEach(([t, s]) => tl.set("#cam", {{ scale: s }}, t));
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
import os
for f in os.listdir(f"{P}/compositions"):
    if f.endswith(".html") and f[:-5] not in [c for c, _, _ in INSERTS] + ["chrome", "captions", "endcard"]: os.remove(f"{P}/compositions/{f}")
tot = sum(d for _, _, d in INSERTS)
print("END", END, "inserts", len(INSERTS), round(tot, 1), f"{100*tot/VIDEO_END:.0f}%")
print("lines", LS)
for c, s_, d in INSERTS: print(c, s_, d)
