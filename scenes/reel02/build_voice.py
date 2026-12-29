# Builds audio/voice.mp3 (voice with breathing gaps + intro) and audio/word_timings.json.
import json, subprocess, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = json.load(open(f'{R}/audio/voice_tts_alignment.json', encoding='utf-8'))
INTRO, GAPS = 1.0, [0.6, 0.6, 0.6, 0.6, 0.8]          # seconds of silence added before the voice and after paragraphs 1-5
W, P = A['words'], A['paragraph_starts'] + [len(A['words'])]
# cut points: midway between the last word of a paragraph and the first word of the next
cuts = [0.0] + [(W[P[i]-1][2] + W[P[i]][1]) / 2 for i in range(1, 6)] + [A['duration_s'] + 0.05]
filt, labels, out_words, shift = [], [], [], INTRO
filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{INTRO}[s0]"); labels.append('[s0]')
for i in range(6):
    filt.append(f"[0:a]atrim={cuts[i]:.3f}:{cuts[i+1]:.3f},asetpts=PTS-STARTPTS[p{i}]"); labels.append(f'[p{i}]')
    for k in range(P[i], P[i+1]):
        t, s, e = W[k]
        out_words.append({"i": k, "word": t, "start": round(s - cuts[i] + shift, 3), "end": round(e - cuts[i] + shift, 3), "para": i + 1})
    shift += cuts[i+1] - cuts[i]
    if i < 5:
        filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{GAPS[i]}[g{i}]"); labels.append(f'[g{i}]'); shift += GAPS[i]
filt.append(''.join(labels) + f"concat=n={len(labels)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11[out]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/audio/voice_raw_tts.mp3', '-filter_complex', ';'.join(filt),
                '-map', '[out]', '-ar', '44100', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '192k', f'{R}/audio/voice.mp3'], check=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{R}/audio/voice.mp3'], capture_output=True, text=True).stdout)
json.dump({"source": "ElevenLabs TTS character alignment (exact, not re-transcribed), shifted for the added gaps",
           "voice_file": "audio/voice.mp3", "duration_s": round(dur, 3), "intro_s": INTRO, "gaps_after_paragraph_s": GAPS,
           "words": out_words}, open(f'{R}/audio/word_timings.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('voice.mp3', round(dur, 2), 's; words', len(out_words), '; last word ends', out_words[-1]['end'])
for i in range(6): print(f" P{i+1}: {out_words[P[i]]['start']:.2f}-{out_words[P[i+1]-1]['end']:.2f}  {out_words[P[i]]['word']} ...")
