#!/bin/bash
# one-time per cloud session: Blender (bpy), TTS, audio libs, Kokoro model, Poppins font check
set -e
pip install --break-system-packages -q bpy kokoro-onnx soundfile librosa scipy 2>&1 | grep -v -i warn | tail -2 || true
mkdir -p ~/kokoro && cd ~/kokoro
[ -f kokoro-v1.0.onnx ] || curl -sL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f voices-v1.0.bin ] || curl -sL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
python3 -c "import bpy; print('blender', bpy.app.version_string)"
fc-list | grep -qi poppins && echo "font ok" || echo "WARNING: Poppins font missing (captions fall back)"
