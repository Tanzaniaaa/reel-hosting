"""carousel.py slides.json outdir  ->  outdir/slide_01.jpg ... (1080x1350, Instagram portrait carousel, Case Files look)

slides.json:
{ "case": "056", "handle": "@tinyblockworld",
  "slides": [
    {"bg": "frames/f_0040.jpg", "kicker": "CASE FILE #056", "head": "46,000 miles alone. Then gone.", "body": [], "chip": null},
    {"bg": "frames/f_0700.jpg", "kicker": "WHAT WE KNOW", "head": "...", "body": ["line", "line"], "chip": "CONFIRMED"},
    ...
  ] }
Slide 1 = the hook over the strongest frame (says "SWIPE"); middle slides = facts / timeline / evidence / theories (chip = label);
last slide = the open question + "Sources in the caption" + "Follow for a new case every day".
Avoid the arrow glyph (Poppins lacks it): write "to". Backgrounds are frames from the rendered reel (frames/f_XXXX.jpg); they're cropped to 4:5, darkened and tinted to the house look.
"""
import json, sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

W, H = 1080, 1350
FD = '/usr/share/fonts/truetype/google-fonts/'
def font(name, size):
    for p in (FD + name, os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts', name)):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    try: return ImageFont.truetype('DejaVuSans-Bold.ttf' if 'Bold' in name else 'DejaVuSans.ttf', size)
    except Exception: return ImageFont.load_default()
AMBER = (248, 184, 64); WHITE = (242, 242, 242); GREY = (176, 184, 192)
CHIP = {'CONFIRMED': (240, 200, 96), 'OFFICIAL FINDING': (240, 200, 96), 'WITNESS CLAIM': (144, 200, 240), 'THEORY': (248, 184, 64),
        'LEGEND': (200, 160, 224), 'UNVERIFIED': (240, 128, 128), 'OPEN QUESTION': (216, 60, 50)}

def background(path):
    im = Image.open(path).convert('RGB') if path and os.path.exists(path) else Image.new('RGB', (1080, 1920), (14, 16, 22))
    w, h = im.size; s = max(W/w, H/h); im = im.resize((round(w*s), round(h*s)), Image.LANCZOS)
    w, h = im.size; top = max(0, int((h - H)*0.38)); im = im.crop(((w - W)//2, top, (w - W)//2 + W, top + H))
    im = ImageEnhance.Color(im).enhance(0.75); im = ImageEnhance.Contrast(im).enhance(1.12)
    tint = Image.new('RGB', (W, H), (10, 22, 30)); im = Image.blend(im, tint, 0.18)
    grad = Image.new('L', (W, H), 0); g = ImageDraw.Draw(grad)
    for y in range(H):
        u = y/H; a = int(255*min(1, max(0, (u - 0.35)/0.5))**1.3*0.88) + (int(90*(1 - u/0.25)) if u < 0.25 else 0)
        g.line([(0, y), (W, y)], fill=min(255, a))
    im = Image.composite(Image.new('RGB', (W, H), (6, 7, 10)), im, grad)
    vig = Image.new('L', (W, H), 0); ImageDraw.Draw(vig).ellipse((-W*0.25, -H*0.2, W*1.25, H*1.2), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(120))
    return Image.composite(im, Image.new('RGB', (W, H), (0, 0, 0)), vig)

def wrap(d, text, f, maxw):
    out = []
    for para in text.split('\n'):
        words = para.split(); cur = ''
        for w_ in words:
            t = (cur + ' ' + w_).strip()
            if d.textlength(t, font=f) <= maxw: cur = t
            else: out.append(cur); cur = w_
        out.append(cur)
    return out

def render(sl, i, n, case, handle, outdir):
    im = background(sl.get('bg')); d = ImageDraw.Draw(im)
    fk, fh, fb, fs = font('Poppins-Medium.ttf', 34), font('Poppins-Bold.ttf', 74 if i == 0 else 62), font('Poppins-Regular.ttf', 40), font('Poppins-Medium.ttf', 28)
    d.text((70, 70), f'CASE FILE #{case}', font=fk, fill=AMBER)
    d.text((W - 70, 70), f'{i + 1}/{n}', font=fk, fill=GREY, anchor='ra')
    head = wrap(d, sl.get('head', ''), fh, W - 140); body = [l for b in sl.get('body', []) for l in wrap(d, b, fb, W - 160)]
    lh, lb = (88 if i == 0 else 76), 56
    y = H - 140 - len(body)*lb - (30 if body else 0) - len(head)*lh
    if sl.get('chip'):
        c = sl['chip']; tw = d.textlength(c, font=fs)
        d.rectangle((70, y - 70, 70 + tw + 36, y - 22), fill=CHIP.get(c, AMBER)); d.text((88, y - 66), c, font=fs, fill=(250, 250, 250) if c == 'OPEN QUESTION' else (16, 16, 16))
    elif sl.get('kicker'):
        d.text((70, y - 62), sl['kicker'].upper(), font=fk, fill=AMBER)
    for l in head:
        d.text((70, y), l, font=fh, fill=WHITE, stroke_width=2, stroke_fill=(0, 0, 0)); y += lh
    y += 30 if body else 0
    for l in body:
        bullet = l.startswith('• ')
        d.text((70 if not bullet else 70, y), l, font=fb, fill=(222, 226, 230)); y += lb
    foot = 'SWIPE  >>' if i == 0 else (handle + ' · Follow for a new case every day' if i == n - 1 else handle)
    d.text((70, H - 80), foot, font=fs, fill=AMBER if i in (0, n - 1) else GREY)
    p = os.path.join(outdir, f'slide_{i + 1:02d}.jpg'); im.save(p, quality=92); return p

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    S = cfg['slides']
    for i, sl in enumerate(S): print(render(sl, i, len(S), cfg.get('case', '000'), cfg.get('handle', '@tinyblockworld'), out))
