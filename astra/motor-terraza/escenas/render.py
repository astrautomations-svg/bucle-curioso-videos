"""render.py <reel> <ini> <fin> <salida.mov> | render.py <reel> foto t1 t2 ...  (la escena es escenas/<reel>.html; tiempos del montaje)"""
import sys, json, subprocess, base64, os
from playwright.sync_api import sync_playwright
E = '/home/claude/terraza/escenas'; k = sys.argv[1]
def pagina(b):
    pg = b.new_page(viewport=dict(width=1080, height=1920)); pg.on('pageerror', lambda e: print('ERROR', e)); pg.on('console', lambda m: print('log', m.text) if m.type == 'error' else None)
    html = f'<!doctype html><html lang=es><meta charset=utf8><link rel=stylesheet href=base.css><body><div id=s></div><script>window.DATA={open(f"{E}/{k}.json").read()}</script><script src=gsap.min.js></script><script src=lib.js></script><script>{open(f"{E}/{k}.js").read()}\nfin()</script>'
    open(f'{E}/_{k}.html', 'w').write(html); pg.goto(f'file://{E}/_{k}.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.evaluate('window.LISTO?window.LISTO.then(()=>1):1')
    json.dump(pg.evaluate('window.SONIDOS'), open(f'{E}/{k}_fx.json', 'w')); return pg, pg.context.new_cdp_session(pg)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files', '--force-color-profile=srgb']); pg, c = pagina(b)
    c.send('Emulation.setDefaultBackgroundColorOverride', dict(color=dict(r=0, g=0, b=0, a=0)))
    foto = lambda t: (pg.evaluate(f'irA({t})'), base64.b64decode(c.send('Page.captureScreenshot', dict(format='png', optimizeForSpeed=True))['data']))[1]
    if sys.argv[2] == 'foto':
        for t in sys.argv[3:]: open(f'{E}/f_{k}_{float(t):05.2f}.png', 'wb').write(foto(float(t)))
    else:
        a, z, o = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-', '-c:v', 'qtrle', '-pix_fmt', 'argb', o], stdin=subprocess.PIPE)
        for i in range(round(a * 30), round(z * 30)): f.stdin.write(foto(i / 30))
        f.stdin.close(); f.wait(); print(k, o, 'ok')
