# Cuts a ~15 s version of Reel 02 from the full render: picks whole spoken phrases (times from
# audio/word_timings.json) plus the end card, keeps the music continuous under the cuts, adds a whoosh
# on each cut, and normalises to -14 LUFS. Usage: python scenes/reel02/make_short.py
import json, subprocess, re, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEG = [(1.00, 6.60, 'hook: -32 kg without gym, dance + tech'),
       (12.85, 15.33, 'my phone became my coach'),
       (20.65, 22.32, '20 minutes a day'),
       (35.95, 39.50, 'data does not lie, start today'),
       (40.94, 42.94, 'end card: follow')]
VID, VOICE, OUT = f'{R}/renders/reel02_video_silent.mp4', f'{R}/audio/voice.mp3', f'{R}/final/reel02_short15.mp4'
T = round(sum(b - a for a, b, _ in SEG), 3)
cuts, t = [], 0.0
for a, b, _ in SEG[:-1]: t += b - a; cuts.append(round(t, 3))
st = 'aformat=sample_rates=44100:channel_layouts=stereo'
g, vs, ns = [], [], []
for k, (a, b, _) in enumerate(SEG):
    g.append(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{k}]')
    g.append(f'[1:a]{st},atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b - a - 0.02}:d=0.02[n{k}]')
    vs.append(f'[v{k}]'); ns.append(f'[n{k}]')
g.append(''.join(vs) + f'concat=n={len(SEG)}:v=1:a=0[vout]')
g.append(''.join(ns) + f'concat=n={len(SEG)}:v=0:a=1,asplit[vo1][vo2]')
g.append(f'[2:a]{st},volume=0.6,atrim=0:{T},afade=t=out:st={T - 1.0}:d=1.0[bg]')
g.append('[bg][vo2]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[bgd]')
sfx = [(f'{R}/audio/sfx/whoosh.mp3', c - 0.15) for c in cuts[:-1]] + [(f'{R}/audio/sfx/sparkle_reveal.mp3', cuts[-1])]
ins = ['-i', VID, '-i', VOICE, '-i', f'{R}/audio/bgm.mp3']
for k, (f, at) in enumerate(sfx):
    ins += ['-i', f]; ms = int(at * 1000); g.append(f'[{k + 3}:a]{st},volume=0.45,adelay={ms}|{ms}[s{k}]')
g.append('[vo1][bgd]' + ''.join(f'[s{k}]' for k in range(len(sfx))) + f'amix=inputs={len(sfx) + 2}:normalize=0,atrim=0:{T}[mix]')
fc = ';'.join(g)
def run(extra, outa):
    return subprocess.run(['ffmpeg', '-v', 'info', '-y', *ins, '-filter_complex', fc + extra, *outa], capture_output=True, text=True)
p1 = run(';[mix]loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json[a]', ['-map', '[vout]', '-map', '[a]', '-f', 'null', '-'])
m = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', p1.stderr)[-1])
ln = (f"loudnorm=I=-14:TP=-2.2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
p2 = run(f';[mix]{ln},aresample=44100[a]', ['-map', '[vout]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
         '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT])
assert p2.returncode == 0, p2.stderr[-1200:]
print(json.dumps({'out': OUT, 'seconds': T, 'cuts_at': cuts}))
