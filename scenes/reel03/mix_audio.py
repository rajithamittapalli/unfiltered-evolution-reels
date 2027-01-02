# Mixes Reel 03 audio: music + SFX cues from config/reel03_shots.json, and the user's voiceover if given
# (music ducks under it). Two-pass loudnorm: -14 LUFS with a voice, -18 LUFS as a music bed for recording over.
# Usage: python scenes/reel03/mix_audio.py renders/reel03_silent.mp4 final/reel03_music_bed.mp4 [voice.m4a] [voice_offset_s]
import json, subprocess, sys, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cfg = json.load(open(f'{R}/config/reel03_shots.json', encoding='utf-8')); T = cfg['meta']['total_s']
cues = [(c['file'], c['at']) for s in cfg['shots'] for c in s.get('sfx', [])]
voice = sys.argv[3] if len(sys.argv) > 3 else None; off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
ins = ['-i', f'{R}/audio/bgm.mp3'] + (['-i', voice] if voice else [])
for f, _ in cues: ins += ['-i', f'{R}/audio/sfx/{f}']
st = 'aformat=sample_rates=44100:channel_layouts=stereo'; k0 = 2 if voice else 1
g = [f'[0]{st},volume=0.6,apad,atrim=0:{T}[bg]']
if voice:
    ms = int(off * 1000)
    g += [f'[1]{st},highpass=f=80,adelay={ms}|{ms},apad,atrim=0:{T},asplit[v1][v2]', '[bg][v2]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[bgd]']
for k, (f, at) in enumerate(cues):
    ms = int(at * 1000); g.append(f'[{k + k0}]{st},volume=0.45,adelay={ms}|{ms}[s{k}]')
heads = ('[v1][bgd]' if voice else '[bg]') + ''.join(f'[s{k}]' for k in range(len(cues)))
g.append(f'{heads}amix=inputs={len(cues) + (2 if voice else 1)}:normalize=0,afade=t=out:st={T - 1.2}:d=1.2[mix]')
fc = ';'.join(g); I = -14 if voice else -18
def run(extra, out_args): return subprocess.run(['ffmpeg', '-v', 'info', '-y', *ins, '-filter_complex', fc + extra, *out_args], capture_output=True, text=True)
p1 = run(f';[mix]loudnorm=I={I}:TP=-2.2:LRA=11:print_format=json[o]', ['-map', '[o]', '-f', 'null', '-'])
m = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', p1.stderr)[-1])
ln = f"loudnorm=I={I}:TP=-2.2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
wav = f'{R}/audio/reel03_mix.wav'
p2 = run(f';[mix]{ln},aresample=44100[o]', ['-map', '[o]', '-c:a', 'pcm_s16le', wav]); assert p2.returncode == 0, p2.stderr[-800:]
os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[1], '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100',
                '-shortest', '-movflags', '+faststart', sys.argv[2]], check=True)
print('mixed', len(cues), 'sfx cues', 'with voice' if voice else 'music bed', '; first pass', m['input_i'], 'LUFS ->', sys.argv[2])
