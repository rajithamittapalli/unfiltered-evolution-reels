# Mixes Reel 02 audio: voice + ducked music + SFX cues from config/reel02_shots.json,
# normalised to -14 LUFS / -1 dBTP (two-pass loudnorm), then muxed with the rendered video.
# Usage: python scenes/reel02/mix_audio.py renders/reel02_video_silent.mp4 final/reel02_dance_tech.mp4
import json, subprocess, sys, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cfg = json.load(open(f'{R}/config/reel02_shots.json', encoding='utf-8')); T = cfg['meta']['total_s']
cues = [(c['file'], c['at']) for s in cfg['shots'] for c in s.get('sfx', [])] + [('sparkle_reveal.mp3', cfg['meta']['end_card_from_s'])]
ins = ['-i', f'{R}/audio/voice.mp3', '-i', f'{R}/audio/bgm.mp3']
for f, _ in cues: ins += ['-i', f'{R}/audio/sfx/{f}']
st = 'aformat=sample_rates=44100:channel_layouts=stereo'
cut = cfg['meta'].get('voice_cut_s')   # voice stops here (the end card takes over)
vtrim = f'atrim=0:{cut},afade=t=out:st={cut - 0.06}:d=0.06,' if cut else ''
g = [f'[0]{st},{vtrim}apad,atrim=0:{T},asplit[v1][v2]',
     f'[1]{st},volume=0.6,apad,atrim=0:{T}[bg]',
     '[bg][v2]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[bgd]']   # music dips under the voice
for k, (f, at) in enumerate(cues):
    ms = int(at * 1000); g.append(f'[{k + 2}]{st},volume=0.45,adelay={ms}|{ms}[s{k}]')
g.append('[v1][bgd]' + ''.join(f'[s{k}]' for k in range(len(cues))) + f'amix=inputs={len(cues) + 2}:normalize=0,afade=t=out:st={T - 1.2}:d=1.2[mix]')
fc = ';'.join(g)
def run(extra, out_args):
    return subprocess.run(['ffmpeg', '-v', 'info', '-y', *ins, '-filter_complex', fc + extra, *out_args], capture_output=True, text=True)
p1 = run(';[mix]loudnorm=I=-14:TP=-1:LRA=11:print_format=json[o]', ['-map', '[o]', '-f', 'null', '-'])
m = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', p1.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
wav = f'{R}/audio/reel02_mix.wav'
p2 = run(f';[mix]{ln},aresample=44100[o]', ['-map', '[o]', '-c:a', 'pcm_s16le', wav]); assert p2.returncode == 0, p2.stderr[-800:]
os.makedirs(os.path.dirname(sys.argv[2]), exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[1], '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100',
                '-shortest', '-movflags', '+faststart', sys.argv[2]], check=True)
print('mixed', len(cues), 'sfx cues; first pass', m['input_i'], 'LUFS ->', sys.argv[2])
