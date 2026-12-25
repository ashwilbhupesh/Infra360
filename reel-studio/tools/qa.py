#!/usr/bin/env python3
"""Validator checks.  qa.py <run> [--video path/to/FINAL.mp4] [--every 1.5]

Automatic checks (PASS/FAIL lines), then frame sheets of the final video every --every seconds
(<run>/qa/sheet-*.jpg) for the Validator to LOOK at against memory/brand.md.
"""
import argparse, glob, json, os, re, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runs")
def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True); return r.stdout + r.stderr
def dur(p):
    try: return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{p}"').strip())
    except ValueError: return None
ap = argparse.ArgumentParser(); ap.add_argument("run"); ap.add_argument("--video"); ap.add_argument("--every", type=float, default=1.5)
a = ap.parse_args(); R = os.path.join(ROOT, a.run); bad = 0
def chk(ok, msg):
    global bad; bad += (not ok); print(("PASS " if ok else "FAIL ") + msg)
V = a.video or (sorted(glob.glob(f"{R}/out/*_FINAL.mp4")) or [f"{R}/raw.mp4"])[0]
chk(os.path.exists(V), f"video exists: {V}")
A = f"{R}/proj/assets"
if os.path.exists(f"{A}/talk.mp4") and os.path.exists(f"{A}/voice.mp3"):
    t, v = dur(f"{A}/talk.mp4"), dur(f"{A}/voice.mp3"); chk(abs(t - v) < .25, f"talk vs voice length {t:.2f} / {v:.2f}s (drift < .25s)")
if os.path.exists(f"{R}/rec/phrases.json"):
    P = json.load(open(f"{R}/rec/phrases.json"))
    gaps = [(i, round(P[i + 1]["s"] - P[i]["e"], 2)) for i in range(len(P) - 1) if P[i + 1]["s"] - P[i]["e"] > .45]
    chk(not gaps, f"no dead air between lines > .45s {gaps if gaps else ''}")
    if os.path.exists(V): chk(dur(V) >= P[-1]["e"] + .1, f"video ({dur(V):.2f}s) outlasts last word ({P[-1]['e']:.2f}s)")
if os.path.exists(V):
    d = dur(V); chk(d <= 90, f"duration {d:.1f}s (<= 90s for reels)")
    lu = re.findall(r"I:\s+(-?[\d.]+) LUFS", sh(f'ffmpeg -i "{V}" -af ebur128 -f null -'))
    if lu: chk(-16 <= float(lu[-1]) <= -12, f"loudness {lu[-1]} LUFS (target -14)")
    st = sh(f'ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate -of csv=p=0 "{V}"').strip()
    chk(st.startswith("1080,1920"), f"format {st} (1080x1920)")
    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", sh(f'ffmpeg -i "{V}" -vf blackdetect=d=0.4:pix_th=0.06 -an -f null -'))
    chk(not bl, f"no black frames >0.4s {bl if bl else ''}")
    os.makedirs(f"{R}/qa", exist_ok=True); [os.remove(f) for f in glob.glob(f"{R}/qa/sheet-*.jpg")]
    open(f"{R}/qa/_vf.txt", "w").write(f"fps=1/{a.every},scale=216:-2,drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x3")
    sh(f'ffmpeg -y -loglevel error -i "{V}" -filter_script:v "{R}/qa/_vf.txt" "{R}/qa/sheet-%02d.jpg"')
    print("SHEETS (look at every one):"); [print("  " + f) for f in sorted(glob.glob(f"{R}/qa/sheet-*.jpg"))]
print(f"\n{'ALL AUTO CHECKS PASS' if not bad else str(bad) + ' AUTO CHECK(S) FAILED'}")
sys.exit(1 if bad else 0)
