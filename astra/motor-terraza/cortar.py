import json, sys, wave, numpy as np
D = sys.argv[1]
words = json.load(open(f'{D}/t.json'))['words']
w = wave.open(f'{D}/p.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = 160; n = len(a) // hop; R = 20 * np.log10(np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-12)
TH, EDGE, MINSIL, KB, KA = -36, -48, 0.16, 0.06, 0.04
segs = json.load(open(f'{D}/segs.json')); out = []
for a0, lw, name in segs:
    nxt = [x['t'] for x in words if x['t'] > lw + 0.01]; cap = (nxt[0] - 0.03) if nxt else lw + 1
    s, e = a0 - 0.10, min(lw + 0.9, cap)
    i0 = int((s - 0.25) * 100); i1 = int((e + 0.3) * 100); i0 = max(0, i0); seg = R[i0:i1]
    sm = np.convolve(seg, np.ones(3) / 3, 'same'); j0 = int(s * 100) - i0; j1 = int(e * 100) - i0
    v = np.where(sm[j0:j1] > EDGE)[0]
    if len(v) == 0: continue
    A = j0 + v[0]; B = j0 + v[-1]
    st = (i0 + A) / 100 - 0.04; en = min((i0 + B) / 100 + 0.08, cap + 0.02)
    vo = sm > TH; cuts = []; k = A
    while k < B:
        if not vo[k]:
            m = k
            while m < B and not vo[m]: m += 1
            if (m - k) / 100 >= MINSIL: cuts.append(((i0 + k) / 100 + KB, (i0 + m) / 100 - KA))
            k = m
        else: k += 1
    pts = [st] + [x for c in cuts for x in c] + [en]
    for x, y in zip(pts[::2], pts[1::2]):
        if y - x > 0.2:
            if out and out[-1][3] == name and x - out[-1][2] < 0.18: out[-1][2] = round(y, 3)
            else: out.append([1, round(x, 3), round(y, 3), name])
json.dump(out, open(f'{D}/plan_final.json', 'w'))
print(D, len(out), 'trozos; total', round(sum(y - x for _, x, y, _ in out), 2), 's')
