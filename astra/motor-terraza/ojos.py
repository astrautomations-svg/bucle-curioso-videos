"""ojos.py <reel...> : ojos cerrados por fotograma en base.mov -> <reel>/ojos.json"""
import sys, json, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/ojos/fl.task'), output_face_blendshapes=True, num_faces=1))
FC = json.load(open('caras.json'))
for k in sys.argv[1:]:
    c = cv2.VideoCapture(f'{k}/base.mov'); x, y, w = FC[k]; o = []
    while True:
        ok, f = c.read()
        if not ok: break
        a, b = max(0, x - 300), max(0, y - 320); g = f[b:b + 640, a:a + 600, ::-1].copy()
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=g)).face_blendshapes
        o.append(-1 if not r else round(min(q.score for q in r[0] if q.category_name.startswith('eyeBlink')), 2))
    json.dump(o, open(f'{k}/ojos.json', 'w'))
    t = 0; P = []
    for p, s, e, n in json.load(open(f'{k}/plan_final.json')): d = round(e * 30) - round(s * 30); P.append((t, t + d, n)); t += d
    run = []; i = 0
    while i < len(o):
        if o[i] > .45:
            j = i
            while j < len(o) and o[j] > .45: j += 1
            q = [z for z in P if z[0] <= i < z[1]][0]; run.append(f"{q[2]}@{i/30:.2f}x{j-i}{' FIN' if j >= q[1] - 1 else ''}{' INI' if i <= q[0] + 1 else ''}{' ULTIMO' if j >= len(o)-1 else ''}"); i = j
        else: i += 1
    print(k, len(o), t, 'sincara', o.count(-1), '|', ' · '.join(run), flush=True)
