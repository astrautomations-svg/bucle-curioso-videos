"""Genera 2027-01-guiones-enero.pdf (formato imprimible naranja) a partir de 2027-01-guiones-enero.py."""
import importlib.util, os, html, asyncio
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('g', os.path.join(HERE, '2027-01-guiones-enero.py')); g = importlib.util.module_from_spec(s); s.loader.exec_module(g)
LOGO = 'file:///home/claude/bucle-curioso-videos/astra/historias/motor/res/astra_logo.png'
LET = 'file:///tmp/claude-0/-home-claude/a906aaeb-b6fe-583b-92b9-177d69f08f0d/scratchpad/tarjeta/src/astra_letras_navy.png'
e = html.escape

css = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Montserrat,sans-serif;color:#2A1A0E}
.cover{width:210mm;height:297mm;padding:16mm 17mm;background:linear-gradient(160deg,#FF8A1F,#F25C05);color:#fff;page-break-after:always}
.brand{display:inline-flex;align-items:center;gap:6px;background:#fff;border-radius:10px;padding:6px 12px}
.brand img.l{height:22px}.brand img.w{height:12px}
h1{font-size:40px;line-height:1.02;margin:12mm 0 6px;font-weight:800;letter-spacing:-1px}
.sub{font-size:13px;font-weight:600;opacity:.95;max-width:150mm;line-height:1.45;margin:8px 0 14px}
table.idx{width:100%;border-collapse:collapse;font-size:10.5px}
table.idx th{text-align:left;font-size:8.5px;letter-spacing:1.5px;text-transform:uppercase;opacity:.85;padding:0 4px 5px}
table.idx td{padding:3.3px 4px;border-top:1px solid rgba(255,255,255,.35);font-weight:600;vertical-align:middle}
td.n{font-weight:800;width:22px}td.d{width:68px;opacity:.9;white-space:nowrap}td.s{opacity:.85;width:54px}
.box{display:inline-block;width:11px;height:11px;border:1.6px solid #fff;border-radius:3px;vertical-align:middle}
td.c{width:52px;text-align:center}
.page{width:210mm;height:297mm;padding:12mm 14mm 14mm;page-break-after:always;position:relative;display:flex;flex-direction:column;gap:7mm}
.card{border:1.5px solid #FFD2AE;background:#FFF8F2;border-radius:14px;padding:11px 12px 12px}
.hd{display:flex;gap:10px;align-items:flex-start}
.num{background:#F2620A;color:#fff;font-weight:800;font-size:15px;border-radius:9px;min-width:38px;height:38px;display:flex;align-items:center;justify-content:center}
.tt{flex:1}.tt h2{margin:1px 0 5px;font-size:15.5px;font-weight:800;line-height:1.15}
.tags span{display:inline-block;font-size:8.5px;font-weight:700;background:#FFE1C8;color:#B4470A;border-radius:20px;padding:2px 8px;margin:0 4px 3px 0}
.chk{font-size:9px;font-weight:700;color:#B4470A;display:flex;flex-direction:column;gap:4px;align-items:flex-start;white-space:nowrap}
.chk i{display:inline-block;width:12px;height:12px;border:1.6px solid #F2620A;border-radius:3px;vertical-align:middle;margin-right:4px;background:#fff}
.nota{font-size:9px;font-weight:700;color:#8A3205;background:#FFE9D6;border-radius:8px;padding:5px 8px;margin-top:7px}
table.g{width:100%;border-collapse:separate;border-spacing:0 4px;margin-top:6px;font-size:9.6px}
table.g th{text-align:left;font-size:7.5px;letter-spacing:1.4px;color:#B4470A;text-transform:uppercase;padding:0 6px}
table.g td{background:#fff;padding:6px 7px;vertical-align:top;line-height:1.35}
table.g td.t{background:#F2620A;color:#fff;font-weight:800;width:44px;border-radius:7px 0 0 7px}
table.g td.dice{font-weight:700;width:58%}
table.g td.ve{color:#5A4334;border-radius:0 7px 7px 0}
.foot{position:absolute;left:14mm;right:14mm;bottom:7mm;display:flex;justify-content:space-between;font-size:8px;color:#B08C72;font-weight:600;border-top:1px solid #FFE1C8;padding-top:5px}
"""
def card(r):
    n, t, sec, sitio, cta, nota, filas, dia = r
    rows = ''.join(f'<tr><td class="t">{e(a)}</td><td class="dice">{e(b)}</td><td class="ve">{e(c)}</td></tr>' for a, b, c in filas)
    nt = f'<div class="nota">⚠ {e(nota)}</div>' if nota else ''
    return f'''<div class="card"><div class="hd"><div class="num">{n}</div><div class="tt"><h2>{e(t)}</h2><div class="tags"><span>Sale: {e(dia)}</span><span>{e(sec)}</span><span>Grabar en: {e(sitio)}</span><span>CTA: {e(cta)}</span></div></div>
<div class="chk"><span><i></i>Grabado</span><span><i></i>Editado</span></div></div>{nt}
<table class="g"><tr><th>Tiempo</th><th>Lo que dices</th><th>Lo que se ve</th></tr>{rows}</table></div>'''
idx = ''.join(f'<tr><td class="n">{r[0]}</td><td class="d">{e(r[7])}</td><td>{e(r[1])}</td><td class="s">{e(r[3])}</td><td class="c"><span class="box"></span></td><td class="c"><span class="box"></span></td></tr>' for r in g.R)
cover = f'''<div class="cover"><div class="brand"><img class="l" src="{LOGO}"><img class="w" src="{LET}"></div>
<h1>Del 24 de diciembre<br>al 30 de enero.</h1><div class="sub">33 reels, de lunes a sábado (los domingos va carrusel): cierran diciembre y cubren todo enero. Se alternan técnicos e informativos. Empiezas y acabas tú a cámara; el medio es voz en off sobre las pantallas, que monto yo. Tacha cada uno cuando lo grabes y cuando esté editado.</div>
<table class="idx"><tr><th>#</th><th>Sale</th><th>Guion</th><th>Dónde</th><th style="text-align:center">Grabado</th><th style="text-align:center">Editado</th></tr>{idx}</table></div>'''
pages = []
for i in range(0, len(g.R), 2):
    pg = i // 2 + 2
    pages.append(f'<div class="page">{"".join(card(r) for r in g.R[i:i+2])}<div class="foot"><span>Guiones · 24 dic – 30 ene · @astra.automations</span><span>{pg}</span></div></div>')
doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet"><style>{css}</style></head><body>{cover}{"".join(pages)}</body></html>'
open(os.path.join(HERE, 'enero.html'), 'w').write(doc)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + os.path.join(HERE, 'enero.html')); await pg.wait_for_timeout(2500)
        await pg.pdf(path=os.path.join(HERE, '2027-01-guiones-enero.pdf'), format='A4', print_background=True, prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
print('ok', len(g.R))
