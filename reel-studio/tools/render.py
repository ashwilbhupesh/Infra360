#!/usr/bin/env python3
"""Render + deliver.  render.py <run> --name Zameen_10_Checks [--dest ../video/<slug>] [--draft] [--snap 1,5.5,20]

  --snap t1,t2,..   only take HyperFrames snapshots (fast preview) into <run>/snap/, no render
  default           render proj/ -> raw.mp4, then encode <name>_FINAL.mp4 (-14 LUFS) and <name>_FINAL_1.1x.mp4
"""
import argparse, os, subprocess, sys, shutil
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runs")
HF = os.environ.get("HYPERFRAMES", "npx -y hyperframes@0.8.221")

def sh(c, cwd=None):
    r = subprocess.run(c, shell=True, cwd=cwd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"FAILED: {c}\n{(r.stdout + r.stderr)[-3000:]}")
    return r.stdout + r.stderr

def dur(p): return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{p}"').strip())

ap = argparse.ArgumentParser(); ap.add_argument("run"); ap.add_argument("--name", default="Reel")
ap.add_argument("--dest", default=None); ap.add_argument("--draft", action="store_true"); ap.add_argument("--snap", default=None)
a = ap.parse_args(); R = os.path.join(ROOT, a.run)
if a.snap:
    shutil.rmtree(f"{R}/snap", ignore_errors=True)
    sh(f"{HF} snapshot --at {a.snap} --no-end -o ../snap", cwd=f"{R}/proj")
    print("\n".join(sorted(f"{R}/snap/{f}" for f in os.listdir(f"{R}/snap") if f.startswith("contact")))); sys.exit()
q = "draft" if a.draft else "standard"
log = sh(f"{HF} render -q {q} -f 30 -w 2 -o ../raw.mp4", cwd=f"{R}/proj")
D = a.dest or f"{R}/out"; os.makedirs(D, exist_ok=True)
F1, F2 = f"{D}/{a.name}_FINAL.mp4", f"{D}/{a.name}_FINAL_1.1x.mp4"
enc = "-c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -ar 48000 -c:a aac -b:a 192k -movflags +faststart"
sh(f'ffmpeg -y -loglevel error -i "{R}/raw.mp4" -af loudnorm=I=-14:TP=-1.5 {enc} "{F1}"')
sh(f'ffmpeg -y -loglevel error -i "{R}/raw.mp4" -filter_complex "[0:v]setpts=PTS/1.1[v];[0:a]atempo=1.1,loudnorm=I=-14:TP=-1.5[a]" -map "[v]" -map "[a]" -r 30 {enc} "{F2}"')
for f in (F1, F2): print(f"{f}  {dur(f):.2f}s  {os.path.getsize(f) / 1e6:.1f} MB")
