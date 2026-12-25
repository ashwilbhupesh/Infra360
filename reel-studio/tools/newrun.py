#!/usr/bin/env python3
"""Scaffold a run.  newrun.py <slug> --recording <file.mp4> --template checklist|versus --brief "what the reel is"

Creates runs/<slug>/ = shared workspace for all agents:
  rec/source.mp4      the user's recording (untouched)
  proj/assets/        fonts, gsap, music bed, sfx (img/ is filled by the researcher)
  build.py            copied from templates/<template>/build.py (the designer rewrites it)
  state.json, events.jsonl   via bus.py
"""
import argparse, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, ".."); ROOT = os.path.join(S, "runs")
ap = argparse.ArgumentParser(); ap.add_argument("slug"); ap.add_argument("--recording"); ap.add_argument("--template", default="checklist")
ap.add_argument("--brief", default=""); a = ap.parse_args()
R = os.path.join(ROOT, a.slug)
if os.path.exists(f"{R}/state.json"): sys.exit(f"run exists: {R}")
for d in ("rec", "proj/assets/img", "out", "qa"): os.makedirs(f"{R}/{d}", exist_ok=True)
shutil.copytree(f"{S}/templates/assets", f"{R}/proj/assets", dirs_exist_ok=True)
shutil.copy(f"{S}/templates/{a.template}/build.py", f"{R}/build.py")
if a.recording: shutil.copy(a.recording, f"{R}/rec/source.mp4")
subprocess.run([sys.executable, f"{H}/bus.py", "init", a.slug, "--brief", a.brief, "--template", a.template], check=True)
print(f"run ready: {R}")
