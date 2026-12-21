import subprocess, sys, json
K = sys.argv[1]; D = f'/home/claude/terraza/{K}'; S = '/home/claude/reels-diarios/sonidos'; SPEED = 1.1
import os
fx = json.load(open(f'{D}/fx.json'))
def sf(n):
    for ext in ('.wav', '.mp3'):
        if os.path.exists(f'{S}/{n}{ext}'): return f'{S}/{n}{ext}'
VOICE = ('highpass=f=85,afftdn=nr=10:nf=-50,equalizer=f=120:t=q:w=1:g=1.5,equalizer=f=280:t=q:w=1.2:g=-3,'
         'equalizer=f=3200:t=q:w=1.5:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.4,'
         'acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=3,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000')
inp = ['-i', f'{D}/base.mov', '-i', f'{D}/video.mp4']; fl = [f'[0:a]{VOICE}[v]']; mix = ['[v]']
for i, (n, t, g) in enumerate(fx):
    inp += ['-i', sf(n)]; d = max(0, int(t * 1000))
    fl.append(f'[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:1.2,afade=t=out:st=0.9:d=0.3,volume={g},adelay={d}|{d}[s{i}]'); mix.append(f'[s{i}]')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{D}/base.mov'], capture_output=True, text=True).stdout)
fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first,atempo={SPEED},afade=t=out:st={dur/SPEED-0.12:.3f}:d=0.12,alimiter=limit=0.85:level=false[a]')
fl.append(f'[1:v]setpts=PTS/{SPEED},fps=30,format=yuv420p[vo]')
os.makedirs('/home/claude/terraza/salida', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'/home/claude/terraza/salida/reel-{K}.mp4'], check=True)
print(K, 'mezclado')
