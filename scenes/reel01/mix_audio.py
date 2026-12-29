# Reel 01 audio: Reel 02's instrumental (audio/bgm.mp3) sped from 120 to 125 BPM so its beat lands on
# every cut, shaped to the script's music brief, plus SFX; two-pass loudnorm to -14 LUFS / -1 dBTP.
# Usage: python scenes/reel01/mix_audio.py renders/reel01_video_silent.mp4 final/reel01_day1_vs_365.mp4
import json, subprocess, sys, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
meta = json.load(open(f'{R}/script/day1_vs_365.shots.json', encoding='utf-8'))['meta']; T = meta['total_s']
# music gain in dB, held from each time to the next: quiet intro, lift at S04, dip for the night shot,
# drive through the montage, peak on the reveal downbeat (14.40), fade across the end card.
env = [(0, -12), (5.28, -3), (7.2, -9), (9.6, -2), (14.4, 0)]
vol = '0'
for t, db in env: vol = f'if(gte(t,{t}),{10 ** (db / 20):.4f},{vol})'
vol = f'({vol})*if(gte(t,19.2),max(0,1-(t-19.2)/3.8),1)'
cues = [('chime_smartwatch.mp3', 4.40), ('whoosh.mp3', 5.11), ('whoosh.mp3', 9.43), ('whoosh.mp3', 12.31),
        ('whoosh.mp3', 13.27), ('sparkle_reveal.mp3', 14.40)]
ins = ['-i', f'{R}/audio/bgm.mp3']
for f, _ in cues: ins += ['-i', f'{R}/audio/sfx/{f}']
st = 'aformat=sample_rates=44100:channel_layouts=stereo'
g = [f"[0]{st},atempo=1.0416667,apad,atrim=0:{T},asetpts=PTS-STARTPTS,volume='{vol}':eval=frame[m]"]
for k, (f, at) in enumerate(cues):
    ms = int(at * 1000); g.append(f'[{k + 1}]{st},volume=0.5,adelay={ms}|{ms}[s{k}]')
g.append('[m]' + ''.join(f'[s{k}]' for k in range(len(cues))) + f'amix=inputs={len(cues) + 1}:normalize=0,atrim=0:{T}[mix]')
fc = ';'.join(g)
def run(extra, out_args):
    return subprocess.run(['ffmpeg', '-v', 'info', '-y', *ins, '-filter_complex', fc + extra, *out_args], capture_output=True, text=True)
p1 = run(';[mix]loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json[o]', ['-map', '[o]', '-f', 'null', '-'])
m = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', p1.stderr)[-1])
ln = (f"loudnorm=I=-14:TP=-2.2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
wav = f'{R}/audio/reel01_mix.wav'
p2 = run(f';[mix]{ln},aresample=44100[o]', ['-map', '[o]', '-c:a', 'pcm_s16le', wav]); assert p2.returncode == 0, p2.stderr[-800:]
os.makedirs(os.path.dirname(sys.argv[2]), exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[1], '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                '-ar', '44100', '-shortest', '-movflags', '+faststart', sys.argv[2]], check=True)
print('mixed', len(cues), 'sfx cues ->', sys.argv[2])
