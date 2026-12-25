#!/usr/bin/env python3
"""Footage tools for the Editor agent. All media work is ffmpeg; timings stay frame-exact at 30 fps.

  footage.py probe   <video>
  footage.py corners <video> <out.jpg>                 sheet of top/bottom strips at 3 times -> spot watermarks
  footage.py frames  <video> <out.jpg> [--start 0 --count 30]   numbered frame sheet -> pick an eyes-open first frame
  footage.py clean   <in> <out> [--crop-bottom N] [--crop-top N] [--first-frame K --replace 6]
        crop watermark (keeps 9:16 by trimming sides), scale 1080x1920 CFR 30, and replace the
        first --replace frames with frame K (so the reel never opens on closed eyes)
  footage.py split   <clean.mp4> <run>                 -> proj/assets/talk.mp4 (muted, CFR30, GOP30),
                                                          proj/assets/voice.mp3 (cleaned, -14 LUFS), rec/voice16k.wav
  footage.py tighten <run> [--pad .07 --noise 7 (dB over floor; <=0 = absolute) --min .22]   cut every pause down to ~2*pad, remap rec/phrases.json
  footage.py cut     <run> <start> <end>                remove a span (e.g. a line the user wants gone), remap phrases
"""
import argparse, json, math, os, re, shutil, subprocess, sys

F = 30
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runs")


def sh(cmd, quiet=True):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"FAILED: {cmd}\n{r.stderr[-2000:]}")
    return r.stdout + r.stderr


def dur(p):
    return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{p}"').strip())


def probe(p):
    o = sh(f'ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames:format=duration -of json "{p}"')
    j = json.loads(o)
    print(json.dumps(j, indent=1))


def corners(p, out):
    d = dur(p)
    parts = []
    for i, t in enumerate([d * .2, d * .5, d * .8]):
        sh(f'ffmpeg -y -loglevel error -ss {t:.2f} -i "{p}" -frames:v 1 -update 1 -vf "scale=1080:-2" /tmp/_c{i}.png')
        parts.append(f"/tmp/_c{i}.png")
    # top 260px and bottom 260px strips of each sample, stacked
    filt = ";".join(f"[{i}:v]split[a{i}][b{i}];[a{i}]crop=iw:260:0:0[t{i}];[b{i}]crop=iw:260:0:ih-260[u{i}]" for i in range(3))
    filt += ";" + "".join(f"[t{i}][u{i}]" for i in range(3)) + "vstack=inputs=6,drawgrid=w=iw/10:h=260:color=red@0.4"
    sh(f'ffmpeg -y -loglevel error {" ".join("-i " + x for x in parts)} -filter_complex "{filt}" -update 1 -frames:v 1 "{out}"')
    print(f"{out}: rows = top/bottom strips at 20/50/80%, red grid every 10% width / strip")


def frames(p, out, start, count):
    cols = 6
    rows = math.ceil(count / cols)
    sh(f'ffmpeg -y -loglevel error -i "{p}" -vf "select=gte(n\\,{start}),scale=240:-2,'
       f'drawtext=text=%{{n}}:x=8:y=8:fontsize=34:fontcolor=yellow:box=1:boxcolor=black@0.6,tile={cols}x{rows}" '
       f'-frames:v 1 -update 1 "{out}"')
    print(f"{out}: frames {start}..{start + count - 1} (number = frame index from {start})")


def clean(inp, out, cb, ct, ff, rep):
    j = json.loads(sh(f'ffprobe -v error -select_streams v -show_entries stream=width,height -of json "{inp}"'))
    w, h = j["streams"][0]["width"], j["streams"][0]["height"]
    hh = h - cb - ct
    ww = round(hh * 9 / 16 / 2) * 2
    if ww > w:
        ww = w
        hh = round(w * 16 / 9 / 2) * 2
    x = (w - ww) // 2
    crop = f"crop={ww}:{hh}:{x}:{ct},scale=1080:1920:flags=lanczos,setsar=1,fps={F}"
    if ff is not None and rep > 0:
        vf = (f"[0:v]{crop},split[a][b];[a]trim=start_frame={ff}:end_frame={ff + 1},setpts=PTS-STARTPTS,"
              f"loop=loop={rep - 1}:size=1[h];[b]trim=start_frame={rep},setpts=PTS-STARTPTS[r];[h][r]concat=n=2:v=1:a=0[v]")
        sh(f'ffmpeg -y -loglevel error -i "{inp}" -filter_complex "{vf}" -map "[v]" -map 0:a? -c:v libx264 -crf 17 -preset medium '
           f'-pix_fmt yuv420p -c:a copy "{out}"')
    else:
        sh(f'ffmpeg -y -loglevel error -i "{inp}" -vf "{crop}" -map 0:v -map 0:a? -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a copy "{out}"')
    print(f"{out}: crop {ww}x{hh} @ x={x},y={ct} -> 1080x1920 {F}fps; first {rep if ff is not None else 0} frames <- frame {ff}; {dur(out):.2f}s")


def split(clean_mp4, run):
    R = os.path.join(ROOT, run)
    os.makedirs(f"{R}/proj/assets", exist_ok=True)
    os.makedirs(f"{R}/rec", exist_ok=True)
    sh(f'ffmpeg -y -loglevel error -i "{clean_mp4}" -an -vf fps={F} -c:v libx264 -crf 17 -g {F} -preset medium -pix_fmt yuv420p "{R}/proj/assets/talk.mp4"')
    sh(f'ffmpeg -y -loglevel error -i "{clean_mp4}" -vn -af "highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a libmp3lame -b:a 256k "{R}/proj/assets/voice.mp3"')
    sh(f'ffmpeg -y -loglevel error -i "{R}/proj/assets/voice.mp3" -ac 1 -ar 16000 "{R}/rec/voice16k.wav"')
    print(f"talk.mp4 {dur(R + '/proj/assets/talk.mp4'):.2f}s  voice.mp3 {dur(R + '/proj/assets/voice.mp3'):.2f}s")


def silences(wav, noise, mind):
    """Pauses from 50 ms RMS windows. noise > 0 = dB above the room's noise floor (adaptive, default 7);
    noise <= 0 = absolute dBFS. RMS, not ffmpeg silencedetect: that uses sample peaks and misses pauses in noisy rooms."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, dtype="float32"); w = 800; n = len(a) // w
    db = 20 * np.log10(np.sqrt((a[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    thr = np.percentile(db, 10) + noise if noise > 0 else noise
    q = db < thr; out = []; i = 0
    while i < n:
        if q[i]:
            j = i
            while j < n and q[j]: j += 1
            if (j - i) * .05 >= mind: out.append((round(i * .05, 3), round(j * .05, 3)))
            i = j
        else: i += 1
    return out

def apply_cuts(run, cuts, tag):
    """cuts: list of (a,b) seconds on the frame grid, sorted, non-overlapping. Cuts media + remaps phrases."""
    R = os.path.join(ROOT, run)
    A = f"{R}/proj/assets"
    nf = int(round(dur(f"{A}/talk.mp4") * F))
    D = nf / F
    keep, p = [], 0.0
    for a, b in cuts:
        keep.append((p, a))
        p = b
    keep.append((p, D))
    vexpr = "+".join(f"between(n,{round(a * F)},{round(b * F) - 1})" for a, b in keep if b > a)
    aexpr = "+".join(f"between(t,{a:.5f},{b - 1e-5:.5f})" for a, b in keep if b > a)
    bk = f"{R}/rec/pre-{tag}"
    os.makedirs(bk, exist_ok=True)
    for f in ("talk.mp4", "voice.mp3"):
        shutil.copy(f"{A}/{f}", f"{bk}/{f}")
    if os.path.exists(f"{R}/rec/phrases.json"):
        shutil.copy(f"{R}/rec/phrases.json", f"{bk}/phrases.json")
    open(f"{R}/rec/_v.txt", "w").write(f"select='{vexpr}',setpts=N/{F}/TB")
    open(f"{R}/rec/_a.txt", "w").write(f"aselect='{aexpr}',asetpts=N/SR/TB")
    sh(f'ffmpeg -y -loglevel error -i "{bk}/talk.mp4" -filter_script:v "{R}/rec/_v.txt" -an -c:v libx264 -crf 17 -g {F} -preset veryfast -pix_fmt yuv420p "{A}/talk.mp4"')
    sh(f'ffmpeg -y -loglevel error -i "{bk}/voice.mp3" -filter_script:a "{R}/rec/_a.txt" -c:a libmp3lame -b:a 256k "{A}/voice.mp3"')
    sh(f'ffmpeg -y -loglevel error -i "{A}/voice.mp3" -ac 1 -ar 16000 "{R}/rec/voice16k.wav"')

    def M(t):
        r = 0.0
        for a, b in cuts:
            if t >= b:
                r += b - a
            elif t > a:
                return round(a - r, 3)
        return round(t - r, 3)

    for fn in ("phrases.json", "transcript.json"):
        p = f"{R}/rec/{fn}"
        if os.path.exists(p):
            P = json.load(open(p))
            for ph in P:
                ph["s"], ph["e"] = M(ph["s"]), M(ph["e"])
                for q in ph.get("parts", []):
                    q["s"], q["e"] = M(q["s"]), M(q["e"])
            json.dump(P, open(p, "w"), ensure_ascii=False, indent=1)
    removed = sum(b - a for a, b in cuts)
    print(f"{len(cuts)} cuts, removed {removed:.2f}s -> talk {dur(A + '/talk.mp4'):.2f}s voice {dur(A + '/voice.mp3'):.2f}s "
          f"(backup in rec/pre-{tag}/)")


def tighten(run, pad, noise, mind):
    R = os.path.join(ROOT, run)
    sil = silences(f"{R}/proj/assets/voice.mp3", noise, mind)
    cuts = []
    for a, b in sil:
        a2, b2 = math.ceil((a + pad) * F) / F, math.floor((b - pad) * F) / F
        if b2 - a2 >= 2 / F and a2 > .3:
            cuts.append((a2, b2))
    apply_cuts(run, cuts, "tighten")


def cut(run, a, b):
    apply_cuts(run, [(round(a * F) / F, round(b * F) / F)], f"cut-{a:.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--crop-bottom", type=int, default=0)
    ap.add_argument("--crop-top", type=int, default=0)
    ap.add_argument("--first-frame", type=int, default=None)
    ap.add_argument("--replace", type=int, default=6)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=30)
    ap.add_argument("--pad", type=float, default=.07)
    ap.add_argument("--noise", type=float, default=7)
    ap.add_argument("--min", type=float, default=.22)
    a = ap.parse_args()
    x = a.args
    {"probe": lambda: probe(x[0]),
     "corners": lambda: corners(x[0], x[1]),
     "frames": lambda: frames(x[0], x[1], a.start, a.count),
     "clean": lambda: clean(x[0], x[1], a.crop_bottom, a.crop_top, a.first_frame, a.replace),
     "split": lambda: split(x[0], x[1]),
     "tighten": lambda: tighten(x[0], a.pad, a.noise, a.min),
     "cut": lambda: cut(x[0], float(x[1]), float(x[2])),
     }.get(a.cmd, lambda: sys.exit(__doc__))()
