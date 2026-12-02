"""lines.txt (id|voice|speed|text) -> vo/<id>.wav.  Narrator = am_puck 1.1 (the page's voice). Never change it.
Other voices: am_onyx 0.85 (old/deep man), af_sarah 0.9 (warm woman), af_bella 0.95 (too-sweet woman),
bf_emma 0.88 (grandma, British), am_echo 1.0 (man), af_nicole (soft girl)."""
import sys, os, soundfile as sf
from kokoro_onnx import Kokoro
M = os.environ.get('KOKORO_DIR', os.path.expanduser('~/kokoro'))
K = Kokoro(f'{M}/kokoro-v1.0.onnx', f'{M}/voices-v1.0.bin')
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); tot = 0
for ln in open(src):
    if not ln.strip(): continue
    k, v, sp, txt = ln.rstrip('\n').split('|')
    a, sr = K.create(txt, voice=v, speed=float(sp), lang='en-gb' if v.startswith('b') else 'en-us')
    sf.write(f'{out}/{k}.wav', a, sr); tot += len(a)/sr
print('voice total', round(tot, 1), 's')
