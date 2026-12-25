# Technical notes (Designer and Validator read this): hard-won fixes

## HyperFrames

Pinned version: `npx -y hyperframes@0.8.221`.

- **Rendering:** use `tools/render.py`. A render takes about 6 min for a 90 s reel at `-q standard -w 2`.
- **Recording layer:** the `<video id="talk">` element MUST have `muted`, and `voice.mp3` is a separate
  `<audio>`.
  - Otherwise the render fails with `ASSET_MEDIA_TYPE_MISMATCH (expected: audio)`.
  - Use **mp3** for the voice, not wav or m4a.
- **Talk video encoding:** encode `talk.mp4` with `-g 30` (a keyframe every second).
  - Sparse keyframes make seeking slow and can desync.
- **Previews:** take snapshots before every render with `render.py <run> --snap 2,5.5,...` and look at the
  contact sheets.

## GSAP 3

- The timeline is `window.__timelines["main"]`.
- **Every `fromTo` needs `immediateRender:false`.** Otherwise later states leak to t=0.
- **There are no className tweens.** Tween backgroundColor/boxShadow explicitly.
- **Name clashes:** a CSS class name reused across graphics, for example `.ck`, makes elements inherit
  `opacity:0` from another rule.
  - Use unique class names per graphic, or scope them (`.slr .sck`).
- **Punchline divs:** append them OUTSIDE the per-point `.pt` container. Otherwise they inherit that
  container's fade-out.
- **Python f-strings:** inside build.py f-strings, GSAP objects need doubled braces `{{ }}`.
  - Watch for this when generating JS lines programmatically.
- **Loop variables:** don't shadow the path variable `P` with a loop variable. It broke the invest build.

## Timing model (templates)

- `rec/phrases.json` holds one phrase per script line, as `{s, e, t, parts:[{s, e, t}]}`.
  - `S(k)` and `E(k)` are the line's start and end.
  - `wt(k, "word", n)` is the time of the n-th occurrence of a word, interpolated inside its part.
- **Without a recording,** `LINES` give text-only timing (`len/15 + .2` s per line), which is good for a
  preview before recording.
- **Timing source:** `footage.py tighten` and `cut` remap phrases.json automatically. Never hand-shift times.
- **Line indices:** a line removed by `cut` should stay in phrases.json as a zero-length phrase, so that
  line indices don't shift.
  - Then remove anything anchored to it, such as the board fill and the share card in the hook.

## ffmpeg

- **Single frame:** to extract one frame, use `-frames:v 1 -update 1`. Otherwise you get "Cannot write more
  than one file".
- **1.1× version:** use `setpts=PTS/1.1` + `atempo=1.1`, then loudnorm again.
- **Cutting:** cut video by frame index (`between(n,…)`) and audio by time, both on the 1/30 s grid. This
  keeps lip sync exact.
