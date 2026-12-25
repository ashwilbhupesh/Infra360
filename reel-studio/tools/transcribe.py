#!/usr/bin/env python3
"""Offline Hinglish/Hindi transcription (Whisper turbo via sherpa-onnx) with silence-aligned segments.

  transcribe.py <run> [--lang hi]
      reads rec/voice16k.wav, writes rec/transcript.json  [{"i","s","e","t"}]  and prints it.
      Segments are cut at pauses (so timings are real), long stretches are split at the finest pause
      (Whisper truncates long chunks otherwise).

  transcribe.py group <run> "0-1|2|3-5|..." [--text "line 0 text||line 1 text||..."]
      builds rec/phrases.json: one phrase per script line, each with "parts" = its transcript segments.
      Use --text to replace Whisper's spelling with the clean Roman-Hinglish script line
      (the line is re-split over the parts proportionally to their original length, keep words close).

Model: $REEL_MODEL or ~/.cache/reel-studio/sherpa-onnx-whisper-turbo  (tools/setup.sh downloads it)
"""
import argparse, json, os, re, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runs")
MODEL = os.environ.get("REEL_MODEL", os.path.expanduser("~/.cache/reel-studio/sherpa-onnx-whisper-turbo"))


_DB = {}
def sil(wav, rel, d):
    """Pauses = 50 ms RMS windows quieter than (room noise floor + rel dB), lasting >= d s.
    Adaptive: ffmpeg silencedetect works on sample peaks with a fixed level and misses pauses in noisy rooms."""
    import numpy as np, soundfile as sf
    if wav not in _DB:
        a, sr = sf.read(wav, dtype="float32")
        w = int(sr * .05); n = len(a) // w
        _DB[wav] = 20 * np.log10(np.sqrt((a[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    db = _DB[wav]; thr = np.percentile(db, 10) + rel
    q = db < thr; out = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * .05 >= d: out.append((i * .05, j * .05))
            i = j
        else: i += 1
    return out


def segments(wav, total):
    coarse = sil(wav, 7, .30)
    fine = sil(wav, 9, .15)
    mids = sorted(set([round((a + b) / 2, 3) for a, b in coarse]))
    fmids = sorted(set([round((a + b) / 2, 3) for a, b in fine]))
    cuts = [m for m in mids if .3 < m < total - .3]
    # split anything longer than 14 s at the fine pause closest to its middle (repeat)
    changed = True
    while changed:
        changed = False
        b = [0] + cuts + [total]
        for s, e in zip(b, b[1:]):
            if e - s > 4.5:
                cand = [m for m in fmids if s + 2 < m < e - 2]
                if cand:
                    cuts.append(min(cand, key=lambda m: abs(m - (s + e) / 2)))
                    cuts.sort()
                    changed = True
                    break
    # speech-trimmed bounds: start each segment where its leading silence ends
    b = [0] + cuts + [total]
    segs = []
    for s, e in zip(b, b[1:]):
        ss, ee = s, e
        for a, z in sorted(coarse + fine):
            if a <= ss + .01 < z:
                ss = min(z, e)
        for a, z in sorted(coarse + fine, reverse=True):
            if a < ee - .01 <= z:
                ee = max(a, ss)
        if ee - ss < .22:          # too short to be a word: Whisper hallucinates on these
            continue
        segs.append((round(max(s, ss - .05), 3), round(min(e, ee + .05), 3), s, e))
    return segs


def run_asr(R, lang):
    import numpy as np, sherpa_onnx, soundfile as sf
    wav = f"{R}/rec/voice16k.wav"
    a, sr = sf.read(wav, dtype="float32")
    total = len(a) / sr
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=f"{MODEL}/turbo-encoder.int8.onnx", decoder=f"{MODEL}/turbo-decoder.int8.onnx",
        tokens=f"{MODEL}/turbo-tokens.txt", language=lang, task="transcribe", num_threads=4, tail_paddings=3000)
    out = []
    for i, (s, e, cs, ce) in enumerate(segments(wav, total)):
        seg = np.concatenate([a[int(cs * sr):int(ce * sr)], np.zeros(int(4 * sr), dtype="float32")])
        st = rec.create_stream()
        try:
            st.set_option("max_tokens_per_second", "25")   # default 6 truncates Devanagari
        except Exception:
            pass
        st.accept_waveform(sr, seg)
        rec.decode_stream(st)
        t = st.result.text.strip()
        w = t.split()
        if len(w) >= 4 and len(set(w)) <= 2:   # repetition = hallucination on a short word
            t = "[?] " + w[0]
        out.append({"i": len(out), "s": s, "e": e, "t": t})
        print(f"[{len(out)-1:2d}] {s:6.2f}-{e:6.2f}  {t}", flush=True)
    json.dump(out, open(f"{R}/rec/transcript.json", "w"), ensure_ascii=False, indent=1)
    print(f"-> {R}/rec/transcript.json ({len(out)} segments, {total:.1f}s)")


def group(R, spec, text):
    T = json.load(open(f"{R}/rec/transcript.json"))
    lines = [x.strip() for x in text.split("||")] if text else None
    P = []
    for li, g in enumerate(spec.split("|")):
        a, _, b = g.partition("-")
        idx = list(range(int(a), int(b or a) + 1))
        parts = [{"s": T[i]["s"], "e": T[i]["e"], "t": T[i]["t"]} for i in idx]
        if lines:
            words = lines[li].split()
            lens = [max(1, len(p["t"])) for p in parts]
            tot = sum(lens)
            k = 0
            for j, p in enumerate(parts):
                n = len(words) - k if j == len(parts) - 1 else max(1, round(len(words) * lens[j] / tot))
                p["t"] = " ".join(words[k:k + n])
                k += n
        P.append({"s": parts[0]["s"], "e": parts[-1]["e"], "t": " ".join(p["t"] for p in parts), "parts": parts})
    json.dump(P, open(f"{R}/rec/phrases.json", "w"), ensure_ascii=False, indent=1)
    for i, p in enumerate(P):
        print(f"L{i:<2} {p['s']:6.2f}-{p['e']:6.2f}  {p['t']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a")
    ap.add_argument("b", nargs="?")
    ap.add_argument("c", nargs="?")
    ap.add_argument("--lang", default="hi")
    ap.add_argument("--text", default=None)
    x = ap.parse_args()
    if x.a == "group":
        group(os.path.join(ROOT, x.b), x.c, x.text)
    else:
        run_asr(os.path.join(ROOT, x.a), x.lang)
