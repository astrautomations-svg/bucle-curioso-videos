"""centros.py <reel...> : x de la cara por trozo -> <reel>/centros.json"""
import json,cv2,sys,numpy as np,mediapipe as mp,reels
from mediapipe.tasks.python import vision,BaseOptions
lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/ojos/fl.task'),num_faces=1))
FC=json.load(open('caras.json'))
for k in sys.argv[1:]:
    x,y,w=FC[k];c=cv2.VideoCapture(f'{k}/base.mov');P=[];t=0;i=-1
    for p,s,e,n in json.load(open(f'{k}/plan_final.json')):
        d=round(e*30)-round(s*30);X=[]
        for j in range(d):
            c.grab()
            if n in reels.R[k]['vo'] or j%8!=4: continue
            ok,f=c.retrieve();a,b=max(0,x-300),max(0,y-320);g=f[b:b+640,a:a+600,::-1].copy()
            r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=g)).face_landmarks
            if r: X.append(a+(r[0][33].x+r[0][263].x)/2*g.shape[1])
        P.append(round(float(np.median(X))) if X else x);t+=d
    json.dump(P,open(f'{k}/centros.json','w'));print(k,x,P,flush=True)
