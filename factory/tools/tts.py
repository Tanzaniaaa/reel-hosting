"""lines.txt (id|voice|speed|text); add +bold to a voice (e.g. am_fenrir+bold) for the series treatment (lower, fuller, compressed). -> vo/<id>.wav.
SERIES NARRATOR = bm_lewis 1.05, no +bold (Case Files, owner's choice 2026-12-04 evening; replaced am_eric+bold). Never change it unless the owner asks.
Quotes: bm_george 0.9 (men), bf_emma 0.9 (women)."""
import sys, os, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from kokoro_onnx import Kokoro
M = os.environ.get('KOKORO_DIR', os.path.expanduser('~/kokoro'))
K = Kokoro(f'{M}/kokoro-v1.0.onnx', f'{M}/voices-v1.0.bin')
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); tot = 0
for ln in open(src):
    if not ln.strip(): continue
    k, v, sp, txt = ln.rstrip('\n').split('|')
    fx = v.endswith('+bold'); v = v.replace('+bold', '')
    a, sr = K.create(txt, voice=v, speed=float(sp), lang='en-gb' if v.startswith('b') else 'en-us')
    if fx:
        from voicefx import bold; a = bold(a, sr)
    sf.write(f'{out}/{k}.wav', a, sr); tot += len(a)/sr
print('voice total', round(tot, 1), 's')
