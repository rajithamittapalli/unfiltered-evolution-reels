# Reel 06: shortens every pause in the creator's voiceover to 0.2 s, then speeds it up 1.15x.
# Writes audio/reel06_voice_tight.wav and prints the pause list, so build_config.py can map
# a time in the original file to the same word in the tight file exactly.
import subprocess, re, json, numpy as np, sys
R = '/home/user'; SRC = f'{R}/audio/reel06_voice.mp3'; SR = 44100; TEMPO = 1.15; KEEP = 0.2
log = subprocess.run(['ffmpeg', '-hide_banner', '-i', SRC, '-af', 'silencedetect=noise=-35dB:d=0.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]; en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', log)]
gaps = [(s, e) for s, e in zip(st, en) if e - s > KEEP]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, dtype=np.float32)
keep = np.ones(len(x), bool)
for s, e in gaps: keep[int((s + KEEP / 2) * SR):int((e - KEEP / 2) * SR)] = False
y = x[keep]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={TEMPO}', '-ar', str(SR), f'{R}/audio/reel06_voice_tight.wav'], input=y.tobytes(), check=True)
json.dump({'tempo': TEMPO, 'keep': KEEP, 'gaps': gaps, 'orig_s': len(x) / SR, 'tight_s': len(y) / SR / TEMPO}, open(f'{R}/config/reel06_voice_map.json', 'w'), indent=1)
print(f'{len(gaps)} pauses shortened: {len(x)/SR:.2f} s -> {len(y)/SR/TEMPO:.2f} s')
