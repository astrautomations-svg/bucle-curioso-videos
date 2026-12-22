import sys, json, subprocess, os
D = sys.argv[1]; src = f'{D}/src.mp4'; FZ = float(sys.argv[2]) if len(sys.argv) > 2 else 0.17
FPS = 30; LOOK = 'hqdn3d=2:1.5:4:4,eq=contrast=1.07:brightness=0.025:saturation=1.06,colorbalance=rs=0.035:gs=0.01:bs=-0.035,unsharp=5:5:0.5'
plan = json.load(open(f'{D}/plan_final.json')); os.makedirs(f'{D}/seg5', exist_ok=True)
files = []; prev = None
for i, (p, s, e, n) in enumerate(plan):
    s2 = round(s * FPS) / FPS; e2 = round(e * FPS) / FPS; nf = int(round((e2 - s2) * FPS)); d = nf / FPS
    o = f'{D}/seg5/{i:02d}.mov'; src = f'{D}/src.mp4'
    if s >= 1000: src = f'{D}/src2.mp4'; s2 -= 1000   # trozo prestado de otro bruto (tiempo + 1000)
    a_part = ['-ss', f'{s2:.4f}', '-t', f'{d:.4f}', '-i', src]
    if d < 0.4 and prev:
        vf = f'[0:v]trim=start_frame=0:end_frame=1,setpts=PTS-STARTPTS,loop=loop={nf}:size=1,trim=end_frame={nf},setpts=N/{FPS}/TB,format=yuv420p[v]'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.04', '-i', prev, *a_part, '-filter_complex', vf, '-map', '[v]', '-map', '1:a']
    else:
        keep = max(1, nf - int(round(FZ * FPS)))
        vf = (f'[0:v]fps={FPS},{LOOK},hflip,trim=end_frame={keep},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop={nf - keep},'
              f'trim=end_frame={nf},setpts=N/{FPS}/TB,format=yuv420p[v]')
        cmd = ['ffmpeg', '-v', 'error', '-y', *a_part, '-filter_complex', vf, '-map', '[v]', '-map', '0:a']
    cmd += ['-af', f'afade=t=in:d=0.012,afade=t=out:st={d - 0.015:.4f}:d=0.015', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-r', str(FPS),
            '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', '-t', f'{d:.4f}', o]
    subprocess.run(cmd, check=True); files.append(o); prev = o
open(f'{D}/seg5/list.txt', 'w').write('\n'.join(f"file '{os.path.abspath(x)}'" for x in files))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{D}/seg5/list.txt', '-c', 'copy', f'{D}/base.mov'], check=True)
print(D, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,duration,width,height', '-of', 'csv=p=0', f'{D}/base.mov'], capture_output=True, text=True).stdout.replace('\n', ' '))
