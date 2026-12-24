import cv2,json,re,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
RES=re.search(r"RES = f?'(.*?)'",open('comp.py').read()).group(1) if re.search(r"RES = f?'(.*?)'",open('comp.py').read()) else None
F=lambda w,s:ImageFont.truetype(f'{RES}/Montserrat-{w}.ttf',s)
P=dict(cuidar=(814,'NADIE MANDÓ','ESTE MENSAJE','El seguimiento de una operación'),vale=(638,'¿«VALE»','A QUÉ?','Contestar es fácil. Entender, no'),movil=(774,'EL MÓVIL','DEL NEGOCIO','De mano en mano, como siempre'),
programa=(288,'¿CAMBIAR DE','PROGRAMA?','No hace falta'),honesto=(718,'SÍ, SOY','UNA IA','Y lo decimos a propósito'),publicar=(696,'YA NO GRABA','Y PUBLICA','Dos minutos con el café'),
expediente=(186,'TODO TU CASO','EN UN ENLACE','Sin perseguir papeles'),permisos=(156,'ELLA NO','PUEDE LEERLO','Y está hecho a propósito'),vuelve=(639,'SE VAN','EN SILENCIO','Tus clientes, un año después'),
examen=(66,'ESTOY DE','EXÁMENES','Y mis clientes ni se enteran'),talla=(75,'¿TENÉIS','MI TALLA?','Primer día de rebajas'),hoja=(771,'SE BORRA','EN 24 HORAS','La hoja de un obrador'),
pedido=(72,'«BORRA','LO DE HOY»','Un pedido, por WhatsApp'),papel=(48,'FIRMA AQUÍ','Y AQUÍ','Antes de la primera cita'))
C=json.load(open('/tmp/cand.json'))
SRC=dict(movil=('movil',3284),vale=('vale',1500),honesto=('honesto',2348),cuidar=('vale',1184),examen=('examen',3456),publicar=('publicar',3396),pedido=('pedido',2160),papel=('papel',1592))   # cara relajada, de la grabación entera
def fit(t,w,s,m):
    while F(w,s).getlength(t)>m:s-=2
    return F(w,s)
for i,(k,(j,a,b,c)) in enumerate(P.items(),1):
    v=cv2.VideoCapture(f'{k}/base.mov');v.set(1,j);f=v.read()[1]
    if k in SRC:
        a0,j=SRC[k];v=cv2.VideoCapture(f'{a0}/src.mp4');v.set(1,j);f=cv2.resize(cv2.flip(v.read()[1],1),(1080,1920));h=next(q['h'] for q in json.load(open(f'/tmp/c2_{a0}.json')) if q['i']==j)
    else: h=[q for n,q in C[k] if n==j][0]
    x,y0,y1=h[0]*1080,h[1]*1920,h[2]*1920
    pelo=y0-(y1-y0)*.42;z=max(1.42,850/pelo);g=2.8 if k in('vuelve','hoja','pedido','papel') else 3.6
    M=cv2.getRotationMatrix2D((x,(y0+y1)/2),g,z);M[0,2]+=540-x;M[1,2]+=0
    cy=(y0+y1)/2;pn=cy-(cy-pelo)*z;M[1,2]+=800-pn      # el pelo queda siempre por debajo del texto
    f=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    B=cv2.GaussianBlur(cv2.resize(f,(270,480)),(0,0),9);B=cv2.resize(B,(1080,1920))
    m=np.clip((760-np.arange(1920))/230,0,1)[:,None,None];d=(f*(1-m)+B*.42*m);d=np.clip((d-128)*1.06+132,0,255)
    vi=1-.25*np.clip((np.arange(1920)-1500)/420,0,1)[:,None,None];im=Image.fromarray((d*vi).astype(np.uint8)[:,:,::-1]).convert('RGBA')
    S=Image.new('RGBA',im.size,(0,0,0,0));D=ImageDraw.Draw(S);T=Image.new('RGBA',im.size,(0,0,0,0));E=ImageDraw.Draw(T)
    f1=fit(a,900,128,860);D.text((540,378),a,font=f1,fill=(0,0,0,230),anchor='mm');E.text((540,370),a,font=f1,fill='white',anchor='mm')
    f2=fit(b,900,112,800);w=int(f2.getlength(b))+70;bx=Image.new('RGBA',(w,158));gx=np.linspace(0,1,w)[None,:,None]*.6+np.linspace(0,1,158)[:,None,None]*.4
    ar=np.dstack([(np.array([2,158,252])*(1-gx)+np.array([2,20,235])*gx),np.zeros((158,w,1))]).astype(np.uint8);mk=Image.new('L',(w*2,316),0);ImageDraw.Draw(mk).rounded_rectangle((0,0,w*2-1,315),60,fill=255);ar[...,3]=np.array(mk.resize((w,158),Image.LANCZOS))
    bx=Image.fromarray(ar,'RGBA');q=ImageDraw.Draw(bx);q.rounded_rectangle((2,2,w-3,155),28,outline=(255,255,255,120),width=3);q.text((w//2,77),b,font=f2,fill='white',anchor='mm');bx=bx.rotate(3,expand=True,resample=Image.BICUBIC)
    p=(540-bx.width//2,528-bx.height//2);S.paste((0,0,0,170),(p[0],p[1]+12),bx.getchannel('A'));T.alpha_composite(bx,p)
    f3=F(800,38);w3=f3.getlength(c)/2+36;E.rounded_rectangle((540-w3,636,540+w3,712),38,fill=(18,22,34,215),outline=(255,255,255,120),width=2);E.text((540,673),c,font=f3,fill='white',anchor='mm')
    im.alpha_composite(S.filter(ImageFilter.GaussianBlur(14)));im.alpha_composite(T);im.convert('RGB').save(f'entrega7/portada-{k}.jpg',quality=93)
t=[cv2.resize(cv2.imread(f'entrega7/portada-{k}.jpg'),(330,587)) for k in P];cv2.imwrite('/tmp/ojos/portadas.jpg',np.vstack([np.hstack(t[:7]),np.hstack(t[7:])]))
