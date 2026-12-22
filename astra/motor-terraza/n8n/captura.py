import json,sys,secrets,os
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/n8nreal');import flujo
R='/home/claude/n8nreal'; k=sys.argv[1]
pf=R+'/datos/clave.txt'
if not os.path.exists(pf): open(pf,'w').write('A1'+secrets.token_hex(8))
pw=open(pf).read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport=dict(width=1240,height=900),device_scale_factor=2.5);u='http://127.0.0.1:5678'
    d=dict(email='demo@local.test',firstName='Demo',lastName='Local',password=pw)
    r=c.request.post(u+'/rest/owner/setup',data=d)
    if not r.ok: r=c.request.post(u+'/rest/login',data=dict(emailOrLdapLoginId=d['email'],password=pw))
    print('login',r.status)
    pg=c.new_page();pg.on('console',lambda m:print(m.text) if m.text.startswith('EN') else None);pg.goto(u+'/home/workflows');pg.wait_for_timeout(2500);bid=pg.evaluate("localStorage.getItem('n8n-browserId')")
    r=c.request.post(u+'/rest/workflows',data=getattr(flujo,k),headers={'browser-id':bid or ''});print(r.status,r.text()[:200] if not r.ok else '')
    pg.goto(u+'/workflow/'+r.json()['data']['id']);pg.wait_for_timeout(5000)
    JS=open(R+'/inyecta.js').read(); pg.evaluate(JS)
    pg.add_style_tag(content="[class*=banner],.n8n-banner{display:none!important}[data-test-id=canvas-controls],[data-test-id=canvas-controls-buttons]{}")
    N=[x['name'] for x in getattr(flujo,k)['nodes']]
    print(pg.evaluate("Object.keys(window.WS).filter(x=>/xecut/i.test(x)).join(' ')"))
    print(pg.evaluate("Object.keys(window.WST).join(' ')"))
    pasos=json.loads(sys.argv[2]) if len(sys.argv)>2 else [[[],[]]]
    os.makedirs(R+'/cap_'+k,exist_ok=True);cv=pg.locator('[data-test-id=canvas-wrapper]').first
    pg.locator('[data-test-id=zoom-to-fit]').first.click();pg.mouse.move(600,75);pg.wait_for_timeout(900)
    pos=pg.evaluate("[...document.querySelectorAll('[data-test-id=canvas-node]')].map(e=>{const r=e.getBoundingClientRect();return [e.dataset.nodeName||e.innerText.split('\\n')[0],r.x,r.y,r.width,r.height]})");json.dump(pos,open(R+f'/cap_{k}/pos.json','w'));print(pos)
    pg.add_style_tag(content='[data-test-id=execute-workflow-button],[class*=executeButtons],[data-test-id=canvas-controls],[class*=canvasControls],.vue-flow__controls,[class*=nodeButtonsWrapper],[class*=node-buttons-wrapper],[class*=wrapper] [data-test-id=node-creator-plus-button],[data-test-id=add-sticky-button],[data-test-id=canvas-handle-plus-wrapper],[data-test-id=toggle-focus-panel-button]{visibility:hidden!important}')
    for i,(hechos,corre) in enumerate(pasos):
        pg.evaluate('([h,c])=>poner(h,c)',[hechos,corre]);pg.wait_for_timeout(250)
        for j in range(1):
            pg.evaluate("f=>document.getAnimations().forEach(a=>{const d=a.effect.getComputedTiming().duration;if(a.effect.getComputedTiming().iterations===Infinity){a.pause();a.currentTime=d*f}})",j/8)
            pg.screenshot(path=R+f'/cap_{k}/{i:02d}_{j}.png')
    b.close()
