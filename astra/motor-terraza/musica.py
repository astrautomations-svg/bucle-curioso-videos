import subprocess,json,glob,re,sys,numpy as np
from scipy.signal import butter,sosfilt
sys.path.insert(0,'/tmp')
T='/home/claude/terraza/'
P=dict(cuidar=('The_Cran',0),vale=('Sunshine',0),movil=('BAND4BAND',0),programa=('Sprinter',0),honesto=('win_again',0),publicar=('fancy',0),expediente=('Future',0),permisos=('Feeling',0),vuelve=('Hold_On',1),examen=('DOJA_Uk',0),talla=('band_4_band',0),hoja=('Brilliant',1),pedido=('Bulin',1),papel=('A_Good',0))
db0=lambda z:20*np.log10(np.sqrt(np.mean(np.square(z)))+1e-6)
def pcm(f,ss=0,t=None):
    return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
for i,(k,(s,voz)) in enumerate(P.items(),1):
    if len(sys.argv)>1 and k!=sys.argv[1]: continue
    f=glob.glob(T+f'musica/{s}*.wav')[0];x=pcm(f);v=T+f'salida/reel-{k}.mp4'
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
    pz=json.load(open(T+f'escenas/{k}.json'))['piezas'];g=[p for p in pz if p[0]==pz[0][0]][-1][2]/1.1;g=min(max(g,1.8),6)
    b=sosfilt(butter(4,150,'low',fs=16000,output='sos'),x);E=20*np.log10(np.sqrt(np.array([np.mean(b[j*800:j*800+800]**2) for j in range(len(b)//800)]))+1e-4)
    top=min(len(E)-60,int((len(x)/16000-dur)*20)+int(g*20))
    sc=[(E[j:j+60].mean()-E[max(0,j-int(g*20)):j].mean()+.3*(E[j]-E[j-1]),j) for j in range(int(g*20)+1,min(top,1400))]
    d=max(sc)[1]*.05;ss=max(0,d-g)
    ss=dict(cuidar=6.0,talla=25.0,vale=21.0,programa=32.0,publicar=60.0,movil=60.0,papel=12.0).get(k,ss)
    if len(sys.argv)>2: ss=float(sys.argv[2])
    comp='highpass=f=45,equalizer=f=70:t=q:w=1:g=-5,dynaudnorm=f=150:g=5:p=0.4:r=0.12:m=6,' if k in('programa','publicar','movil') else ''
    I=-26 if voz else -24.5
    out=T+f'entrega7/{i:02d}-{k}-musica.mp4'
    fc=(f'[1:a]atrim=0:{dur:.3f},{comp}volume=GAINdB,aresample=48000,afade=t=in:d=0.25,afade=t=out:st={dur-.5:.3f}:d=0.5[m];[0:a]aformat=channel_layouts=stereo,asplit=2[v][q];'
        f'[m][q]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=400[d];[v][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=false[a]')
    o=pcm(v);fr=[db0(o[z:z+3200]) for z in range(0,len(o)-3200,3200)];hab=[z for z,e in enumerate(fr) if e>-22]
    def med(G):
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',v,'-ss',f'{ss:.3f}','-i',f,'-filter_complex',fc.replace('GAIN',f'{G:.2f}').split(';[v][d]')[0]+';[v]anullsink','-map','[d]','/tmp/d.wav'],check=True)
        m=pcm('/tmp/d.wav');return np.mean([db0(m[z*3200:z*3200+3200])-fr[z] for z in hab if (z+1)*3200<=len(m)])
    G=(-19 if voz else -17)-med(-20)-20;mv=med(G);m=pcm('/tmp/d.wav')
    fc=fc.replace('GAIN',f'{G:.2f}')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',v,'-ss',f'{ss:.3f}','-i',f,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out],check=True)
    n=pcm(out);o=pcm(v);L=min(len(m),len(o));fr=[db0(o[z:z+3200]) for z in range(0,L-3200,3200)];hab=[z for z,e in enumerate(fr) if e>-22]
    pk=np.abs(n).max();cola=[round(db0(n[-int(16000*z):][:1600])) for z in (.6,.3,.1)]
    mx=max(db0(m[z:z+3200]) for z in range(0,len(m)-3200,1600));db=db0;_=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-6)
    from tr import tr
    a=tr(v,0,dur,.91).lower().split();c=tr(out,0,dur,.91).lower().split()
    import difflib
    q=lambda w:[re.sub(r'\W','',z) for z in w];r=difflib.SequenceMatcher(None,q(a),q(c)).ratio()
    print(f'{i:02d} {k:10} {s:10} desde {ss:6.2f} golpe {g:.1f}s subida {max(sc)[0]:.0f}dB  voz {db(o[:L]):.0f} música {mv:+.0f} dB bajo la voz (máx {mx:.0f}), pico {pk:.2f} cola {cola}  se entiende {r:.2f}',flush=True)
