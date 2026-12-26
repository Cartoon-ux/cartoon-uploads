#!/bin/bash
# usage: bash setup.sh   (run inside the clone; about 5 minutes). Fetches voices and tools.
set -e; cd "$(dirname "$0")"; mkdir -p vo out aud log final
pip install --break-system-packages -q skia-python kokoro-onnx soundfile sherpa-onnx scipy 2>&1 | grep -i error || true
pip install --break-system-packages -q --no-deps tinysoundfont pretty_midi mido 2>&1 | grep -i error || true
pip install --break-system-packages -q torch torchaudio torchcodec coqui-tts "transformers<5.10" 2>&1 | grep -i error || true
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s voices.bin ] || curl -fsSL -o voices.bin $R/voices-v1.0.bin; [ -s kokoro.onnx ] || curl -fsSL -o kokoro.onnx $R/kokoro-v1.0.onnx
P=/home/claude/pa; mkdir -p $P; [ -s $P/pa/hifigan/best_model.pth ] || { curl -fsSL -o $P/pa.zip https://github.com/AI4Bharat/Indic-TTS/releases/download/v1-checkpoints-release/pa.zip; (cd $P && unzip -qo pa.zip && rm pa.zip); }
mkdir -p /tmp/asr; for m in base.en small; do ls /tmp/asr/*whisper-$m/*tokens.txt >/dev/null 2>&1 || curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-$m.tar.bz2 | tar xj -C /tmp/asr; done
F=/usr/share/sounds/sf2/TimGM6mb.sf2; [ -s $F ] || { mkdir -p /usr/share/sounds/sf2; cp "$(python3 -c 'import importlib.util,os;print(os.path.dirname(importlib.util.find_spec("pretty_midi").origin))')/TimGM6mb.sf2" $F; }
python3 -c "import skia,kokoro_onnx,tinysoundfont,TTS;print('studio ready')"
