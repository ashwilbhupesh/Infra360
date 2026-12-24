#!/usr/bin/env bash
# One-time setup for a fresh machine/container. Idempotent.
set -e
command -v ffmpeg >/dev/null || { echo "installing ffmpeg"; (apt-get update -qq && apt-get install -y -qq ffmpeg) >/dev/null; }
python3 -c "import sherpa_onnx, soundfile, numpy" 2>/dev/null || pip install -q sherpa-onnx soundfile numpy
M="${REEL_MODEL:-$HOME/.cache/reel-studio/sherpa-onnx-whisper-turbo}"
if [ ! -f "$M/turbo-encoder.int8.onnx" ]; then
  mkdir -p "$(dirname "$M")"; cd "$(dirname "$M")"
  echo "downloading Whisper turbo (~1 GB)"
  curl -sL -o t.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-turbo.tar.bz2
  tar xjf t.tar.bz2 && rm t.tar.bz2
fi
command -v npx >/dev/null || { echo "need node/npx for HyperFrames"; exit 1; }
echo "reel-studio ready (model: $M)"
