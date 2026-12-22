import sys,subprocess,json
from PIL import Image,ImageDraw
import cv2
# por reel: final de cada pantalla + mitad de tramos con cambio + CTA + seguir
k=sys.argv[1]; sys.argv=['x',k]
exec(open('comp.py').read().split("def frames(path):")[0])
ts=[]
for n in dict.fromkeys(p['n'] for p in PIEZAS):
    if n in VO:
        p=[q for q in PIEZAS if q['n']==n][0]; L=fondos(p); E=[x[0] for x in L[1:]]+[pend(n)]
        for (a,_),b in zip(L,E): ts+= [b-0.25] if b-a<3.5 else [b-0.25]
    else: ts.append((pstart(n)+pend(n))/2)
for e in EL:
    if e.get('cta'): ts.append(e['t0']+0.75)
c=cv2.VideoCapture(f'{D}/base.mov'); ims=[]
for t in sorted(set(round(x,2) for x in ts)):
    c.set(1,int(t*30)); ok,f=c.read(); im=Image.fromarray(render(f[...,::-1],t)).resize((360,640),Image.LANCZOS); ImageDraw.Draw(im).text((8,8),f'{K} {t:.1f}',fill='red',font=F(800,22)); ims.append(im)
n=len(ims); S=Image.new('RGB',(360*min(n,6),640*((n+5)//6)))
for i,im in enumerate(ims): S.paste(im,(i%6*360,i//6*640))
S.save(f'rev/{k}.jpg',quality=85); print(k,n)
