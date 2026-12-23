import os
"""comp.py <reel> [t1 t2 ...]  -> render (sin args) o fotogramas de prueba.
Lee <reel>/plan_final.json, base.mov, cfg de reels.py y las palabras de la fuente."""
import json, subprocess, sys, math, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
import reels

K = sys.argv[1]; D = f'/home/claude/terraza/{K}'; CFG = reels.R[K]
RES = '/home/claude/bucle-curioso-videos/astra/historias/motor/res'
W, H, FPS = 1080, 1920, 30
AZ1, AZ2 = (2, 158, 252), (2, 20, 235); AMA = (255, 214, 10); VERDE = (34, 197, 94); ROJO = (239, 68, 68)

def F(w, s): return ImageFont.truetype(f'{RES}/Montserrat-{w}.ttf', s)
@lru_cache(None)
def OSW(s):
    f = ImageFont.truetype(f'{RES}/Oswald.ttf', s)
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    return f

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

# ---------- tiempos ----------
plan = json.load(open(f'{D}/plan_final.json'))
PIEZAS = []; t = 0
for p, s, e, n in plan:
    s2 = round(s * FPS) / FPS; e2 = round(e * FPS) / FPS; d = round((e2 - s2) * FPS) / FPS
    PIEZAS.append(dict(n=n, s=s2, e=e2, t0=t, t1=t + d)); t += d
DUR = t
VO = set(CFG.get('vo', []))
def pieza(t):
    for i, p in enumerate(PIEZAS):
        if p['t0'] - 1e-6 <= t < p['t1']: return i, p
    return len(PIEZAS) - 1, PIEZAS[-1]

# palabras de la fuente -> línea de tiempo del montaje
src_words = json.load(open(CFG['words']))['words']
WORDS = []
for p in PIEZAS:
    man = CFG.get('manual', {}).get(p['n'])
    if man and p['n'] not in [q['n'] for q in PIEZAS if q is not p and q['t0'] < p['t0']]:
        ws = man.split(); tot = sum(PIEZAS[j]['t1'] - PIEZAS[j]['t0'] for j in range(len(PIEZAS)) if PIEZAS[j]['n'] == p['n'])
        a = p['t0'] + 0.08; step = (tot - 0.25) / len(ws)
        for i, w in enumerate(ws): WORDS.append(dict(w=w, t=a + i * step))
        continue
    if man: continue
    for w in src_words:
        if p['s'] - CFG.get('slack', 0.45) <= w['t'] < p['e'] - 0.05 and not any(abs(x['src'] - w['t']) < 1e-6 for x in WORDS if 'src' in x):
            WORDS.append(dict(w=w['w'], t=max(p['t0'] + 0.02, p['t0'] + (w['t'] + 0.2 - p['s'])), src=w['t']))
fix = CFG.get('fix', {})
for w in WORDS: w['w'] = fix.get(w['w'], w['w'])
for tt, old, new in CFG.get('edit', []):   # correcciones puntuales: (segundo, palabra, nueva) ; '' la quita, lista = varias
    w = min((x for x in WORDS if x['w'].lower().strip('.,¿?¡!:«»"') == old), key=lambda x: abs(x['t'] - tt)); assert abs(w['t'] - tt) < 0.8, (K, old)
    if isinstance(new, str): w['w'] = new
    else:
        j = WORDS.index(w); WORDS[j:j + 1] = [dict(w=n, t=w['t'] + dt) for n, dt in new]
WORDS = [w for w in WORDS if w['w']]
for i, w in enumerate(WORDS): w['end'] = WORDS[i + 1]['t'] if i + 1 < len(WORDS) else DUR
def norm(s): return s.lower().strip('.,¿?¡!:«»"')
def T(key, occ=1, piece=None):
    """tiempo de la palabra (en el montaje)"""
    c = 0
    for w in WORDS:
        if piece and pieza(w['t'])[1]['n'] != piece: continue
        if norm(w['w']).startswith(norm(key)):
            c += 1
            if c == occ: return w['t']
    raise KeyError(f'{K}: no encuentro «{key}»')

# ---------- sprites ----------
def text_img(txt, font, fill=(255, 255, 255, 255), stroke=0, sf=(0, 0, 0, 255)):
    l, tp, r, b = font.getbbox(txt, stroke_width=stroke)
    im = Image.new('RGBA', (r - l + 8, b - tp + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - tp), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)
    return im
def shadow(im, blur=12, off=(0, 8), alpha=0.45, pad=40):
    w, h = im.size; out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 255)); sh.putalpha(im.split()[3].point(lambda v: int(v * alpha)))
    out.alpha_composite(sh, (pad + off[0], pad + off[1])); out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(im, (pad, pad)); return out
def NP(im): return np.array(im, dtype=np.float32)
def grad(w, h, c1=AZ1, c2=AZ2):
    x = np.linspace(0, 1, w)[None, :, None]; y = np.linspace(0, 1, h)[:, None, None]; k = clamp(1) * (0.7 * x + 0.3 * y)
    a = np.array(c1)[None, None] * (1 - k) + np.array(c2)[None, None] * k
    return Image.fromarray(np.uint8(np.broadcast_to(a, (h, w, 3))))
def wrap(txt, font, maxw):
    out = []; cur = ''
    for w in txt.split():
        c2 = (cur + ' ' + w).strip()
        if font.getlength(c2) > maxw and cur: out.append(cur); cur = w
        else: cur = c2
    if cur: out.append(cur)
    return out
def check_icon(s, col=VERDE, cross=False):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s * 2 - 1, s * 2 - 1), fill=col + (255,))
    if cross: d.line((s * .6, s * .6, s * 1.4, s * 1.4), fill='white', width=max(3, s // 4)); d.line((s * 1.4, s * .6, s * .6, s * 1.4), fill='white', width=max(3, s // 4))
    else: d.line((s * .55, s * 1.02, s * .88, s * 1.35, s * 1.48, s * .68), fill='white', width=max(3, s // 4), joint='curve')
    return im.resize((s, s), Image.LANCZOS)
LOGO = Image.open(f'{RES}/astra_logo.png').convert('RGBA')
def logo_circle(s):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse((0, 0, s * 2 - 1, s * 2 - 1), fill='white')
    lg = LOGO.copy(); lg.thumbnail((int(s * 1.35), int(s * 1.35)), Image.LANCZOS); im.alpha_composite(lg, ((s * 2 - lg.size[0]) // 2, (s * 2 - lg.size[1]) // 2))
    return im.resize((s, s), Image.LANCZOS)

# --- tarjetas (todas blancas, estilo informe) ---
def card(kind, d, w=900):
    """devuelve RGBA con sombra"""
    if kind == 'bubble':   # d: txt, side 'in'/'out', who, hora
        f = F(600, 40); lines = wrap(d['txt'], f, w - 220)
        bw = min(w - 120, int(max([f.getlength(l) for l in lines] + [F(800, 30).getlength(d.get('who', '')) + 10])) + 70, ); bw = max(bw, 260); bh = 40 + 52 * len(lines) + (44 if d.get('who') else 0) + 30
        im = Image.new('RGBA', (w, bh), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        x0 = 0 if d.get('side', 'in') == 'in' else w - bw
        col = (255, 255, 255, 255) if d.get('side', 'in') == 'in' else (217, 253, 211, 255)
        dr.rounded_rectangle((x0, 0, x0 + bw, bh), 34, fill=col)
        y = 24
        if d.get('who'): dr.text((x0 + 34, y), d['who'], font=F(800, 30), fill=(2, 120, 230)); y += 44
        for l in lines: dr.text((x0 + 34, y), l, font=f, fill=(20, 20, 25)); y += 52
        dr.text((x0 + bw - 30, bh - 18), d.get('hora', '10:02'), font=F(600, 24), fill=(130, 130, 140), anchor='rs')
        return shadow(im, 14, (0, 8), 0.35)
    if kind == 'row':      # d: ini, title, sub, right, mark ('ok'|'x'|None), col
        h = 140; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=(255, 255, 255, 255))
        if d.get('logo'): im.alpha_composite(logo_circle(84), (28, 28)); dr.ellipse((28, 28, 112, 112), outline=(225, 228, 235), width=3)
        else:
            c = d.get('col', (230, 236, 250)); dr.ellipse((28, 28, 112, 112), fill=c)
            dr.text((70, 70), d.get('ini', '·'), font=F(800, 40), fill=(30, 40, 70), anchor='mm')
        dr.text((138, 30 if d.get('sub') else 46), d['title'], font=F(800, 38), fill=(15, 18, 30))
        if d.get('sub'): dr.text((138, 80), d['sub'], font=F(600, 28), fill=(110, 115, 130))
        x1 = w - 34
        if d.get('mark'): im.alpha_composite(check_icon(58, VERDE if d['mark'] == 'ok' else ROJO, d['mark'] == 'x'), (x1 - 58, 41)); x1 -= 74
        if d.get('right'): dr.text((x1, 70), d['right'], font=F(800, 32), fill=d.get('rcol', (2, 110, 230)), anchor='rm')
        return shadow(im, 14, (0, 8), 0.35)
    if kind == 'pill':     # d: txt, style 'blue'|'white'|'red', mark
        f = F(900, d.get('size', 50)); tw = f.getlength(d['txt']); mk = 70 if d.get('mark') else 0
        bw = int(tw + 90 + mk); bh = int(d.get('size', 50) * 1.9)
        if d.get('style', 'blue') == 'blue':
            g = grad(bw, bh).convert('RGBA'); m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), bh // 2, fill=255); g.putalpha(m); im = g
            fc = (255, 255, 255)
        else:
            im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); fc = (15, 18, 30) if d['style'] == 'white' else (255, 255, 255)
            ImageDraw.Draw(im).rounded_rectangle((0, 0, bw - 1, bh - 1), bh // 2, fill=(255, 255, 255, 255) if d['style'] == 'white' else ROJO + (255,))
        dr = ImageDraw.Draw(im); dr.text((45, bh // 2), d['txt'], font=f, fill=fc, anchor='lm')
        if d.get('mark'): im.alpha_composite(check_icon(54, VERDE if d['mark'] == 'ok' else ROJO, d['mark'] == 'x'), (int(45 + tw + 18), (bh - 54) // 2))
        return shadow(im, 14, (0, 8), 0.35)
    if kind == 'big':      # gran número / frase en blanco sobre la pantalla
        f = F(900, d.get('size', 120)); lines = d['txt'].split('\n')
        ims = [text_img(l, f, fill=d.get('col', (255, 255, 255)) + (255,)) for l in lines]
        w2 = max(i.size[0] for i in ims); h2 = sum(i.size[1] for i in ims) + 10 * len(ims)
        im = Image.new('RGBA', (w2, h2), (0, 0, 0, 0)); y = 0
        for i in ims: im.alpha_composite(i, ((w2 - i.size[0]) // 2, y)); y += i.size[1] + 10
        return shadow(im, 16, (0, 8), 0.4)
    if kind == 'file':     # d: name, size
        h = 110; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=(255, 255, 255, 255))
        dr.rounded_rectangle((26, 18, 86, 92), 10, fill=(239, 68, 68)); dr.text((56, 56), 'PDF', font=F(800, 20), fill='white', anchor='mm')
        dr.text((110, 30), d['name'], font=F(700, 34), fill=(15, 18, 30)); dr.text((w - 32, 55), d['size'], font=F(600, 28), fill=(110, 115, 130), anchor='rm')
        return shadow(im, 12, (0, 6), 0.3)
    raise ValueError(kind)

MAYUS = {'ia': 'IA', 'whatsapp': 'WhatsApp', 'navidad': 'Navidad'}
AZT = (2, 62, 214); NAVY = (12, 20, 48)
@lru_cache(None)
def title_spr(txt, size=82, claro=False):
    f = OSW(size); lines = wrap(txt.upper(), f, 960)
    ims = [text_img(l, f, fill=(AZT if claro else AMA) + (255,)) for l in lines]
    w2 = max(i.size[0] for i in ims); h2 = sum(i.size[1] for i in ims) + 8 * len(ims)
    im = Image.new('RGBA', (w2, h2), (0, 0, 0, 0)); y = 0
    for i in ims: im.alpha_composite(i, ((w2 - i.size[0]) // 2, y)); y += i.size[1] + 8
    return NP(shadow(im, 12, (0, 6), 0.12 if claro else 0.5))

# ---------- compositing ----------
def paste(fr, spr, cx, cy, sc=1., al=1.):
    if al <= 0.003 or sc <= 0.01: return
    h, w = spr.shape[:2]
    M = np.array([[sc, 0, cx - w * sc / 2], [0, sc, cy - h * sc / 2]], np.float32)
    x0 = int(max(0, cx - w * sc / 2 - 2)); y0 = int(max(0, cy - h * sc / 2 - 2)); x1 = int(min(W, cx + w * sc / 2 + 2)); y1 = int(min(H, cy + h * sc / 2 + 2))
    if x1 <= x0 or y1 <= y0: return
    M[0, 2] -= x0; M[1, 2] -= y0
    wp = cv2.warpAffine(spr, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = wp[..., 3:4] / 255. * al; reg = fr[y0:y1, x0:x1]; reg[:] = reg * (1 - a) + wp[..., :3] * a

def glass_pill(fr, cx, cy, w, h, al, age):
    """cristal: desenfoque + tinte + borde + destello"""
    x0, y0 = int(cx - w / 2), int(cy - h / 2); x1, y1 = x0 + int(w), y0 + int(h)
    x0c, y0c, x1c, y1c = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1c <= x0c or y1c <= y0c or al <= 0: return
    reg = fr[y0c:y1c, x0c:x1c]
    sm = cv2.GaussianBlur(cv2.resize(reg, (max(1, reg.shape[1] // 4), max(1, reg.shape[0] // 4))), (0, 0), 4)
    bl = cv2.resize(sm, (reg.shape[1], reg.shape[0]))
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.rectangle(m, (0, 0), (x1 - x0 - 1, y1 - y0 - 1), 255, -1)
    m = rr(x1 - x0, y1 - y0, int(h // 2))[y0c - y0:y1c - y0, x0c - x0:x1c - x0][..., None]
    g = bl * 0.62 + 255 * 0.14 + np.linspace(30, 0, y1c - y0c)[:, None, None]
    k = eio((age - 0.05) / 0.75)
    if 0 < k < 1:
        yy, xx = np.mgrid[y0c - y0:y1c - y0, x0c - x0:x1c - x0].astype(np.float32)
        band = np.exp(-(((xx + 0.55 * yy) - (-0.3 * w + 1.7 * w * k)) / 60) ** 2)[..., None] * 0.5
        g = g + (255 - g) * band
    a = m * al; reg[:] = reg * (1 - a) + np.clip(g, 0, 255) * a
@lru_cache(None)
def rr(w, h, r):
    im = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(im).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    return np.array(im.resize((w, h), Image.LANCZOS), dtype=np.float32) / 255.

# ---------- fondo de pantalla (azul Astra oscuro, con luz que se mueve) ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
BG0 = np.stack([2 + 0 * xx, 10 + 20 * (1 - yy / H), 60 + 70 * (1 - yy / H)], -1)
def fondo(t):
    cx = 540 + 260 * math.sin(t * 0.5); cy = 520 + 120 * math.cos(t * 0.4)
    l = np.exp(-(((xx - cx) / 620) ** 2 + ((yy - cy) / 760) ** 2))[..., None]
    return np.clip(BG0 + l * np.array([2, 70, 150])[None, None] * 0.7, 0, 255)
FONDO_CACHE = {}
def fondo_q(t):
    k = round(t * 6) / 6
    if k not in FONDO_CACHE:
        if len(FONDO_CACHE) > 40: FONDO_CACHE.clear()
        FONDO_CACHE[k] = fondo(k).astype(np.float32)
    return FONDO_CACHE[k].copy()

# ---------- fondos variados: 'azul', 'cuadros' (blanco), 'humo', 'humoclaro' o un clip de stock/ ----------
CLAROS = {'cuadros', 'humoclaro'}
_g = np.full((H + 90, W + 90, 3), (250, 251, 254), np.uint8)
for v in range(0, H + 91, 90): cv2.line(_g, (0, v), (W + 90, v), (218, 227, 244), 2)
for v in range(0, W + 91, 90): cv2.line(_g, (v, 0), (v, H + 90), (218, 227, 244), 2)
_gl = (0.30 * np.exp(-(((xx - 1000) / 520) ** 2 + ((yy - 120) / 520) ** 2)) + 0.26 * np.exp(-(((xx - 60) / 520) ** 2 + ((yy - 1800) / 560) ** 2)))[..., None]
def cuadros(t):
    o = int(t * 16) % 90; f = _g[o:o + H, o:o + W].astype(np.float32); return f * (1 - _gl) + np.array([70, 140, 255], np.float32) * _gl
VEL = (0.50 + 0.10 * np.clip(1 - np.abs(yy - 1000) / 700, 0, 1))[..., None]
class Clip:
    def __init__(s, n): s.c = cv2.VideoCapture(f'/home/claude/terraza/stock/n_{n}.mp4'); s.n = int(s.c.get(7)); s.i = -1; s.f = None
    def at(s, t):
        k = int(round(t * 30)) % (2 * s.n - 2); k = k if k < s.n else 2 * s.n - 2 - k
        if k != s.i:
            if k != s.i + 1: s.c.set(1, k)
            ok, f = s.c.read()
            if ok: s.f = f[..., ::-1].astype(np.float32); s.i = k
        return s.f
CLIPS = {}
def clip(n, t):
    if n not in CLIPS: CLIPS[n] = Clip(n)
    return CLIPS[n].at(t)
def pinta(n, t):
    if n == 'azul': return fondo_q(t)
    if n == 'cuadros': return cuadros(t)
    if n == 'humo':
        l = cv2.cvtColor(clip('humo3', t), cv2.COLOR_RGB2GRAY)[..., None] / 255.; return np.clip(BG0 * 0.55 + l * np.array([70, 150, 255]) * 0.85, 0, 255).astype(np.float32)
    if n == 'humoclaro':
        l = cv2.cvtColor(clip('humo3', t), cv2.COLOR_RGB2GRAY)[..., None] / 255.; return np.clip(np.array([250, 251, 254]) - l * np.array([190, 110, 12]) * 0.75, 0, 255).astype(np.float32)
    return clip(n, t) * VEL + np.array([2, 10, 34], np.float32)
def fondos(p):   # [(desde, nombre)...] de la pantalla p
    b = CFG['screens'].get(p['n'], {}).get('bg', 'azul'); a = min(q['t0'] for q in PIEZAS if q['n'] == p['n'])
    if isinstance(b, str): return [(a, b)]
    return [(a if w is None else T(w, 1, p['n']) - 0.15, n) for w, n in b]
def fondo_de(p, t):
    L = fondos(p); i = max(k for k, (a, n) in enumerate(L) if a <= t + 1e-6); a, n = L[i]; f = pinta(n, t - a)
    k = eio((t - a) / 0.3)
    if i and k < 1: f = pinta(L[i - 1][1], t - L[i - 1][0]) * (1 - k) + f * k
    return f, n in CLAROS

# ---------- encuadre ----------
FACE = json.load(open('/home/claude/terraza/caras.json'))[K]
CENTROS = json.load(open(f'/home/claude/terraza/{K}/centros.json'))   # x de la cara en cada trozo
GIRO = {'vuelve': 2.8, 'hoja': 2.8, 'pedido': 2.8, 'papel': 2.8}.get(K, 3.6)   # la cámara estaba inclinada
def quietos():   # fotogramas en los que el trozo acaba parpadeando -> último fotograma con los ojos abiertos
    o = json.load(open(f'/home/claude/terraza/{K}/ojos.json')); h = {}; t = 0
    for p, a, b, n in json.load(open(f'{D}/plan_final.json')):
        d = round(b * 30) - round(a * 30); j = t + d - 1
        if n not in VO and o[j] > 0.3:
            while o[j] > 0.13: j -= 1
            j -= 1
            for q in range(j + 1, t + d): h[q] = j
        t += d
    return h
HOLD = quietos()
ZOOMS = [(1.42, 0.355), (1.58, 0.345)]
FACE_PIECES = [p for p in PIEZAS if p['n'] not in VO]
ZST = []
for p in FACE_PIECES:
    if not ZST or p['t0'] - ZST[-1] >= 0.6: ZST.append(p['t0'])
def zoom_at(t):
    i = max([k for k, s in enumerate(ZST) if s <= t + 1e-6] or [0])
    cur = ZOOMS[i % 2]; prev = ZOOMS[(i - 1) % 2] if i > 0 else (1.2, 0.40)
    dur = 1.1 if i == 0 else 0.5
    k = eio((t - ZST[i]) / dur)
    z = prev[0] + (cur[0] - prev[0]) * k; hf = prev[1] + (cur[1] - prev[1]) * k
    return z * (1 + 0.012 * clamp((t - ZST[i]) / 4)), hf
VIG = (1 - 0.28 * np.clip(((xx - 540) / 760) ** 2 + ((yy - 900) / 1150) ** 2, 0, 1))[..., None]
def crop(img, t):
    z, hf = zoom_at(t); cw, ch = W / z, H / z
    fx = CENTROS[pieza(t)[0]]; mx = min(60, (W - cw) / 2)
    y0 = clamp(FACE[1] - hf * ch, min(30, (H - ch) / 2), H - ch - min(30, (H - ch) / 2)); x0 = clamp(fx - cw / 2, mx, W - cw - mx)
    G = np.vstack([cv2.getRotationMatrix2D((float(fx), float(FACE[1])), GIRO, 1), [0, 0, 1]])
    M = (np.array([[z, 0, -x0 * z], [0, z, -y0 * z], [0, 0, 1]]) @ G)[:2].astype(np.float32)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) * VIG

# ---------- subtítulos ----------
FUNC = {'de', 'la', 'los', 'las', 'el', 'que', 'a', 'y', 'en', 'tu', 'tus', 'un', 'una', 'me', 'te', 'se', 'mi', 'no', 'es', 'lo', 'por', 'para', 'del', 'si', 'al', 'su', 'sus', 'con'}
groups = []; cur = []
for w in WORDS:
    if cur and len(' '.join(norm(x['w']) for x in cur + [w])) > 21: groups.append(cur); cur = []
    cur.append(w); txt = ' '.join(norm(x['w']) for x in cur); last = norm(w['w'])
    brk = w['w'][-1] in '.,?:' or ((len(cur) >= 2 or len(txt) >= 11) and last not in FUNC) or len(cur) >= 3 or len(txt) >= 16
    nxt_gap = False
    if brk: groups.append(cur); cur = []
if cur: groups.append(cur)
SUBS = []
for i, g in enumerate(groups):
    a = g[0]['t'] - 0.03; b = groups[i + 1][0]['t'] - 0.03 if i + 1 < len(groups) else DUR
    SUBS.append((a, min(b, g[-1]['t'] + 0.9), ' '.join(norm(x['w']) for x in g)))
SUBF = F(800, 70)
KEYS = set(norm(x) for x in CFG.get('keys', []))
@lru_cache(None)
def sub_spr(txt, claro=False):
    parts = txt.split(); ims = []; asc = SUBF.getmetrics()[0] + 14; hh = asc + SUBF.getmetrics()[1] + 10
    for p in parts:
        k = norm(p) in KEYS; col = ((AZT if k else NAVY) if claro else (AMA if k else (255, 255, 255))) + (255,)
        p = MAYUS.get(norm(p), p); l, _, r, _ = SUBF.getbbox(p, stroke_width=4, anchor='ls')
        q = Image.new('RGBA', (r - l + 4, hh), (0, 0, 0, 0))   # todas las palabras sobre la misma línea base
        ImageDraw.Draw(q).text((2 - l, asc), p, font=SUBF, fill=col, stroke_width=4, stroke_fill=(255, 255, 255, 255) if claro else (10, 10, 20, 255), anchor='ls'); ims.append(q)
    w2 = sum(i.size[0] for i in ims) + 12 * (len(ims) - 1); im = Image.new('RGBA', (w2, hh), (0, 0, 0, 0)); x = 0
    for i in ims: im.alpha_composite(i, (x, 0)); x += i.size[0] + 12
    if w2 > 980: im = im.resize((980, int(hh * 980 / w2)), Image.LANCZOS)
    return NP(shadow(im, 10, (0, 5), 0.12 if claro else 0.55, 24))

# ---------- comentario de Instagram (CTA) y Seguir ----------
def cta_spr(word, s=1.0):
    f1, f2 = F(700, int(44 * s)), F(900, int(104 * s))
    a, b = text_img('Comenta la palabra', f1), text_img(word, f2)
    w = max(a.size[0], b.size[0]); im = Image.new('RGBA', (w, a.size[1] + b.size[1] + 18), (0, 0, 0, 0))
    im.alpha_composite(a, ((w - a.size[0]) // 2, 0)); im.alpha_composite(b, ((w - b.size[0]) // 2, a.size[1] + 18))
    return NP(shadow(im, 9, (0, 4), 0.55, 24))
@lru_cache(4)
def lente(w, h, r):
    """máscara, desplazamiento de borde y brillo del cristal"""
    m = rr(w, h, r); d = cv2.distanceTransform((np.pad(m, 1) > 0.5).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]
    e = np.clip(1 - d / 46, 0, 1) ** 2; sm = cv2.GaussianBlur(np.minimum(d, 46), (0, 0), 5)
    gx = cv2.Sobel(sm, cv2.CV_32F, 1, 0) / 8; gy = cv2.Sobel(sm, cv2.CV_32F, 0, 1) / 8
    rim = np.exp(-((d - 2.5) / 2.2) ** 2); luz = np.clip(0.45 + 0.75 * (gx + gy) * 0.7, 0.12, 1)
    lu2 = np.clip(-(gx + gy) * 0.7, 0, 1) * 0.5
    return m[..., None], gx * e * 58, gy * e * 58, (rim * np.maximum(luz, lu2))[..., None], (e * 0.16)[..., None]
def liquido(fr, cx, cy, w, h, al, age):
    w, h = int(w), int(h); x0, y0 = int(cx - w / 2), int(cy - h / 2)
    if al <= 0 or w < 60 or h < 60 or x0 < 0 or y0 < 0 or x0 + w > W or y0 + h > H: return
    sh = np.zeros((h + 120, w + 120), np.float32); sh[60:60 + h, 60:60 + w] = rr(w, h, min(h // 2, 78)); sh = cv2.GaussianBlur(sh, (0, 0), 20)[..., None] * 0.34 * al
    X0, Y0, X1, Y1 = max(0, x0 - 60), max(0, y0 - 48), min(W, x0 + w + 60), min(H, y0 + h + 72)
    q = sh[Y0 - (y0 - 48):Y1 - (y0 - 48), X0 - (x0 - 60):X1 - (x0 - 60)]; src = fr.copy(); fr[Y0:Y1, X0:X1] *= (1 - q)
    m, dx, dy, rim, ed = lente(w, h, min(h // 2, 78)); gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = cv2.remap(src, gx + x0 + dx, gy + y0 + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    g = cv2.GaussianBlur(g, (0, 0), 5); g = g * 0.62 + np.array([10, 52, 150]) * 0.24 + 255 * 0.05
    g = g + (255 - g) * ed; k = eio((age - 0.1) / 0.9)
    if 0 < k < 1: g = g + (255 - g) * (np.exp(-(((gx + 0.55 * gy) - (-0.3 * w + 1.7 * w * k)) / 60) ** 2)[..., None] * 0.45)
    g = g + (255 - g) * rim * 0.95
    a = m * al; reg = fr[y0:y0 + h, x0:x0 + w]; reg[:] = reg * (1 - a) + np.clip(g, 0, 255) * a
def follow_spr(state):
    im = Image.new('RGBA', (860, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 859, 229), 44, fill=(255, 255, 255, 250))
    im.alpha_composite(logo_circle(150), (34, 40)); d.ellipse((34, 40, 184, 190), outline=(225, 225, 225), width=3)
    d.text((210, 46), 'astra.automations', font=F(800, 42), fill=(15, 15, 15))
    bx = 210 + F(800, 42).getlength('astra.automations') + 12
    d.ellipse((bx, 54, bx + 34, 88), fill=(0, 149, 246)); d.line((bx + 9, 71, bx + 15, 78, bx + 26, 63), fill='white', width=4)
    d.text((210, 100), 'Astra Automations', font=F(600, 32), fill=(110, 110, 110))
    if state == 0: d.rounded_rectangle((210, 150, 520, 206), 16, fill=(0, 149, 246)); d.text((365, 178), 'Seguir', font=F(700, 32), fill='white', anchor='mm')
    else: d.rounded_rectangle((210, 150, 520, 206), 16, fill=(239, 239, 239)); d.text((365, 178), 'Siguiendo', font=F(700, 32), fill=(15, 15, 15), anchor='mm')
    return NP(shadow(im, 14, (0, 8), 0.4))

# ---------- elementos del reel ----------
EL = []   # dicts: t0, t1, spr, x, y, kind('card'|'title'|'glass'), sfx
def add(t0, t1, spr, y, x=W / 2, glass=False, sfx='toque', vol=0.35, screen=None):
    EL.append(dict(t0=t0, t1=t1, spr=spr, x=x, y=y, glass=glass, sfx=sfx, vol=vol, screen=screen))
def pend(name):
    return max(p['t1'] for p in PIEZAS if p['n'] == name)
def pstart(name):
    return min(p['t0'] for p in PIEZAS if p['n'] == name)
reels.build(sys.modules[__name__])

CTA = CFG.get('cta')
if CTA:
    tc = T(CTA.get('at', 'comenta'), 1, CTA.get('piece')); CSPR = cta_spr(CTA['word'])
    if CTA.get('w'): CSPR = cta_spr(CTA['word'], min(1.3, (CTA['w'] - 110) / CSPR.shape[1]))
    if CTA.get('abajo'): CTA['y'] = CTA['abajo'] - (CSPR.shape[0] + 26) / 2
    tce = CTA.get('t1') or (T('síguenos') - 0.1 if any(norm(w['w']) == 'síguenos' for w in WORDS) else DUR)
    EL.append(dict(t0=tc - 0.05, t1=tce, spr=CSPR, x=CTA.get('x', W / 2), y=CTA.get('y', 1290), bw=CTA.get('w'), glass=True, sfx='toque', vol=0.4, cta=True))
SIG = [w['t'] for w in WORDS if norm(w['w']) == 'síguenos']
F0, F1 = follow_spr(0), follow_spr(1)

def in_cta(t): return any(e.get('cta') and e['t0'] <= t <= e['t1'] for e in EL)
def draw_el(fr, t, onscreen):
    for e in EL:
        if not (e['t0'] <= t <= e['t1'] + 0.2): continue
        if e.get('screen') is not None and e['screen'] != onscreen: continue
        k = back((t - e['t0']) / 0.35); a = clamp((t - e['t0']) / 0.12) * clamp((e['t1'] + 0.2 - t) / 0.2)
        y = e['y'] + 40 * (1 - eo((t - e['t0']) / 0.35))
        sc = max(0.01, 0.88 + 0.12 * k)
        if e['glass']:
            liquido(fr, e['x'], y, (e.get('bw') or max(e['spr'].shape[1], 520) + 70) * sc, (e['spr'].shape[0] + 26) * sc, a, t - e['t0'])
        paste(fr, e['spr'], e['x'], y, sc, a)
    if SIG:
        ts = SIG[0] - 0.05; tap = ts + 0.75
        if t >= ts:
            k = back((t - ts) / 0.4); a = clamp((t - ts) / 0.15)
            yv = 400 - 60 * (1 - eo((t - ts) / 0.4))
            paste(fr, F1 if t >= tap + 0.2 else F0, W / 2, yv, max(0.01, 0.9 + 0.1 * k), a)
            if tap <= t <= tap + 0.5:
                kk = (t - tap) / 0.5; ov = fr.copy(); cv2.circle(ov, (W // 2 - 65, int(yv + 63)), int(18 + 40 * kk), (255, 255, 255), -1, cv2.LINE_AA)
                al = 0.45 * (1 - kk); fr[:] = fr * (1 - al) + ov * al

def render(raw, t):
    i, p = pieza(t); onscreen = p['n'] in VO; claro = False
    if onscreen:
        fr, claro = fondo_de(p, t)
        # entrada de la pantalla
        ka = eo((t - p['t0']) / 0.14) if (i == 0 or PIEZAS[i - 1]['n'] not in VO) else 1
        if ka < 1 and i: fr = crop(ANTES.get(i, raw), p['t0'] - 1 / FPS) * (1 - ka) + fr * ka   # se funde con el último plano bueno, nunca con el trozo en el que lee
        st = CFG['screens'].get(p['n'])
        if st and st.get('title'):
            ts = [q['t0'] for q in PIEZAS if q['n'] == p['n']][0]
            sp = title_spr(st['title'], 82, claro); k = eo((t - ts - 0.05) / 0.3)
            paste(fr, sp, W / 2, st.get('ty', 330) + 30 * (1 - k), 1, k)
    else:
        fr = crop(raw, t)
    pon_escenas(fr, t)
    draw_el(fr, t, onscreen)
    if not in_cta(t):
        for a, b, txt in SUBS:
            if a <= t < b:
                paste(fr, sub_spr(txt, claro), W / 2, 1520 if onscreen else 1480, 1, 1); break
    return np.clip(fr, 0, 255).astype(np.uint8)

ANTES = {}
class Escena:   # animación con transparencia hecha en escenas/ (escenas/render.py)
    def __init__(s, a, b, f): s.a, s.b, s.f, s.p, s.i, s.im = a, b, f, None, -1, None
    def en(s, t):
        i = round(t * FPS) - round(s.a * FPS)
        if i < 0 or t >= s.b - 1e-6: return None
        if s.p is None or i < s.i:
            s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{i / FPS:.4f}', '-i', s.f, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE); s.i = i - 1
        while s.i < i:
            b = s.p.stdout.read(W * H * 4); s.i += 1
            if len(b) == W * H * 4: s.im = np.frombuffer(b, np.uint8).reshape(H, W, 4)
        return s.im
ESC = [Escena(a, b, f'/home/claude/terraza/escenas/{K}_{i}.mov') for i, (a, b) in enumerate(CFG.get('escenas', []))]
json.dump(dict(words=[dict(w=w['w'], t=round(w['t'], 3), p=pieza(w['t'])[1]['n']) for w in WORDS], piezas=[[p['n'], round(p['t0'], 3), round(p['t1'], 3)] for p in PIEZAS]), open(f'/home/claude/terraza/escenas/{K}.json', 'w'), ensure_ascii=False)
def pon_escenas(fr, t):
    for e in ESC:
        im = e.en(t)
        if im is None: continue
        ys = np.flatnonzero(im[..., 3].any(1))
        if not len(ys): continue
        y0, y1 = ys[0], ys[-1] + 1; q = im[y0:y1]; a = q[..., 3:4].astype(np.float32) / 255
        fr[y0:y1] = fr[y0:y1] * (1 - a) + q[..., :3].astype(np.float32) * a

BR = {}
def tapa_brazo(i, raw):   # 'brazo': fotograma en que empieza a levantarlo; de cuello para abajo se queda el cuerpo quieto, con un desenfoque suave en la zona del gesto
    b = CFG.get('brazo')
    if not b or i < b: return raw
    if 'f' not in BR:
        BR['f'] = raw.astype(np.float32); y, x = np.mgrid[0:H, 0:W].astype(np.float32); y0 = FACE[1] + CFG.get('cuello', 200)
        BR['m'] = np.clip((y - y0) / 70, 0, 1)[..., None]
        z = (np.clip((x - 690) / 160, 0, 1) * np.clip((y - y0 - 150) / 160, 0, 1))[..., None]; BR['b'] = BR['f'] * (1 - z) + cv2.GaussianBlur(BR['f'], (0, 0), 9) * z
    k = min(1, (i - b + 1) / 4); q = BR['f'] * (1 - k) + BR['b'] * k
    return np.uint8(raw * (1 - BR['m']) + q * BR['m'])

def frames(path):
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        b = pr.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)

# efectos de sonido
FX = []
for e in EL:
    if e.get('sfx'): FX.append((e['sfx'], round(e['t0'], 3), e.get('vol', 0.35)))
for i, p in enumerate(PIEZAS):
    if p['n'] in VO and (i == 0 or PIEZAS[i - 1]['n'] not in VO): FX.append(('aire', round(p['t0'], 3), 0.18))
if SIG: FX.append(('clic', round(SIG[0] - 0.05 + 0.75, 3), 0.5))
FX.sort(key=lambda x: x[1]); FX2 = []
for f in FX:
    if FX2 and f[1] - FX2[-1][1] < 0.25 and f[0] != 'aviso': continue
    FX2.append(f)
if os.path.exists(f'/home/claude/terraza/escenas/{K}_fx.json') and ESC: FX2 += [tuple(x) for x in json.load(open(f'/home/claude/terraza/escenas/{K}_fx.json'))]
json.dump(FX2, open(f'{D}/fx.json', 'w'))

if __name__ == '__main__':
    if len(sys.argv) > 2:
        for t in [float(x) for x in sys.argv[2:]]:
            pr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', f'{D}/base.mov', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
            Image.fromarray(render(np.frombuffer(pr.stdout, np.uint8).reshape(H, W, 3), t)).resize((540, 960)).save(f'{D}/p_{t:05.2f}.jpg')
    else:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', f'{D}/video.mp4'], stdin=subprocess.PIPE)
        ult = {}
        for i, raw in enumerate(frames(f'{D}/base.mov')):
            if i in HOLD.values(): ult[i] = raw
            raw = tapa_brazo(i, ult.get(HOLD.get(i), raw))
            j = pieza(i / FPS)[0]
            if PIEZAS[j]['n'] not in VO: ANTES[j + 1] = raw
            enc.stdin.write(render(raw, i / FPS).tobytes())
        enc.stdin.close(); enc.wait(); print(K, 'ok', round(DUR, 2), 'cta', round(tc, 2) if CTA else None)
