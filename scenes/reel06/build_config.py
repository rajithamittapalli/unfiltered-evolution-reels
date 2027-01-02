# Reel 06 "Diet lo pelli": builds config/reel06_shots.json. All cue times are written in the ORIGINAL
# voice file's seconds (read off its pauses) and mapped here to the tight voice, plus the 0.2 s offset.
import json
R = '/home/user'; V = json.load(open(f'{R}/config/reel06_voice_map.json')); OFF = 0.2
def M(t):
    rem = 0.0
    for s, e in V['gaps']:
        a, b = s + V['keep'] / 2, e - V['keep'] / 2
        if t >= b: rem += b - a
        elif t > a: rem += t - a
    return round((t - rem) / V['tempo'] + OFF, 2)
G = '#CEA56D'; Wt = '#FFFFFF'
def cap(lines, at, y=350, size=78): return {'y': y, 'size': size, 'line_at': [M(a) for a in at], 'lines': lines}
sh = []
def add(i, t0, t1, scene, expr, pose, full, day=None, caption=None, sfx=None, **kw):
    d = dict(id=i, t0=M(t0) if t0 else 0.0, t1=M(t1), scene=scene, expr=expr, pose=pose, full=full, fx=kw.pop('fx', []),
             sfx=[{'file': f, 'at': M(a)} for f, a in (sfx or [])])
    for k in ('keys',):
        if k in kw: kw[k] = [dict(x, at=M(x['at'])) for x in kw[k]]
    for k in ('card_at', 'shake_at'):
        if k in kw: kw[k] = M(kw[k])
    if 'heap' in kw and isinstance(kw['heap'], dict): kw['heap'] = dict(kw['heap'], t0=M(kw['heap']['t0']), t1=M(kw['heap']['t1']))
    if 'dishes' in kw: kw['dishes'] = [dict(x, at=M(x['at'])) for x in kw['dishes']]
    if 'list' in kw: kw['list'] = dict(kw['list'], times=[M(a) for a in kw['list']['times']])
    if day: d['day'] = day
    if caption: d['caption'] = caption
    d.update(kw); sh.append(d)
W = 'whoosh.mp3'
ALL_DISHES = [{'kind': 'biryani', 'name': 'Biryani', 'at': 11.75}, {'kind': 'pulihora', 'name': 'పులిహోర', 'at': 12.55}, {'kind': 'bobbatlu', 'name': 'బొబ్బట్లు', 'at': 13.35}, {'kind': 'jamun', 'name': 'Gulab jamun', 'at': 14.1}]
SHOWN = [dict(x, at=0.0) for x in ALL_DISHES]
add('S1', 0, 3.36, 'room_day', 'determined', 'fists', 0.75, 'Diet mode ON 💪',
    cap([[['Diet లో ఉన్నా 🥗', Wt]], [['చాలా ', Wt], ['strong', G], [' గా ఉన్నా! 💪', Wt]]], [0.05, 1.41]), [('chime_smartwatch.mp3', 0.05)])
add('S2', 3.36, 7.1, 'room_day', 'suspicious', 'down', 0.75, None,
    cap([[['అప్పుడే… 😳', Wt]], [['పెళ్లి ', Wt], ['invitation', G], [' వచ్చింది! 💌', Wt]]], [3.97, 4.94]), [(W, 3.3), ('heartbeat_beeps.mp3', 6.55)],
    keys=[{'at': 4.94, 'expr': 'shock', 'pose': 'down'}], card_at=4.94, shake_at=6.55)
add('S3', 7.1, 10.57, 'hall', 'determined', 'fists', 0.75, 'పెళ్లి 💐',
    cap([[['పెళ్లికి entry 😎', Wt]], [['‘నేను just ', Wt], ['salad', G], [' మాత్రమే తింటా’ 🥗', Wt]]], [7.3, 8.51], size=70), [(W, 7.0)],
    keys=[{'at': 8.51, 'expr': 'smile', 'pose': 'down'}])
add('S4', 10.57, 15.93, 'buffet', 'shock', 'down', 0.75, 'Buffet 🍽️',
    cap([[['Buffet చూశా… 😍', Wt]], [['ఆహా… 🤤', G]]], [10.75, 14.85]), [(W, 10.45), ('sparkle_reveal.mp3', 11.75)],
    keys=[{'at': 12.0, 'expr': 'happy', 'pose': 'down'}], dishes=ALL_DISHES)
add('S5', 15.93, 18.8, 'buffet', 'eat', 'snack', 0.75, None,
    cap([[['‘Just ', Wt], ['taste', G], [' చేస్తున్నా అంతే’ 😋', Wt]]], [16.12], size=74), [(W, 15.8)], item='leg', dishes=SHOWN)
add('S6', 18.8, 23.39, 'buffet', 'eat', 'plate', 0.75, '5 minutes తర్వాత ⏱️',
    cap([[['5 minutes తర్వాత… ⏱️', Wt]], [['Plate full, ', Wt], ['mountain లా! 🏔️', G]]], [19.12, 21.9]), [(W, 18.7), ('sparkle_reveal.mp3', 21.9)],
    heap={'from': 1.0, 'to': 3.4, 't0': 19.3, 't1': 23.0}, dishes=SHOWN)
add('S7', 23.39, 25.73, 'hall', 'sad', 'plate', 0.75, 'Aunty 1 👵🏽',
    cap([[['‘ఏంటి ఇంత ', Wt], ['చిక్కిపోయావ్?', G], ['’', Wt]], [['‘ఇంకా ', Wt], ['తిను!', G], ['’ 🍛', Wt]]], [23.56, 24.97]), [(W, 23.3)],
    heap=3.4, aunty={'side': 'R', 'emoji': '👵🏽'})
add('S8', 25.73, 28.78, 'hall', 'suspicious', 'down', 0.75, 'Aunty 2 🧓🏽',
    cap([[['‘నీ ', Wt], ['పెళ్లి', G], [' ఎప్పుడు?’ 💍', Wt]], [['అది ఇంకా ', Wt], ['పెద్ద shock!', G], [' 😱', Wt]]], [25.87, 27.01]), [(W, 25.65), ('heartbeat_beeps.mp3', 27.01)],
    keys=[{'at': 27.01, 'expr': 'shock', 'pose': 'down'}], shake_at=27.01, aunty={'side': 'L', 'emoji': '🧓🏽'})
add('S9', 28.78, 32.12, 'sofa', 'sleepy', 'down', 0.95, '11 PM 🛋️',
    cap([[['ఇంటికి వచ్చాక… 😵‍💫', Wt]], [['Diet ', Wt], ['రేపటి నుంచి', G], [' 😅', Wt]]], [29.67, 30.77]), [(W, 28.7)],
    keys=[{'at': 30.77, 'expr': 'smile', 'pose': 'down'}])
add('S10', 32.12, 36.17, 'room_day', 'shy', 'shy', 0.7, None,
    cap([[['కానీ నిజం చెప్పాలంటే… 🙈', Wt]], [['నేను నేర్చుకున్న ', Wt], ['trick', G], [' ఒక్కటే 💡', Wt]]], [32.33, 34.52], y=340, size=72), [(W, 32.0)],
    keys=[{'at': 34.52, 'expr': 'smile', 'pose': 'down'}])
add('S11', 36.17, 39.46, 'hall', 'smile', 'plate', 0.6, 'Wedding trick 💡', None, [(W, 36.05)], heap=0.6, plate_s=0.72,
    list={'y': 1180, 'check': True, 'items': ['చిన్న plate 🍽️', 'ఒక్క sweet 🍬', 'ముందు 1 glass నీళ్లు 💧'], 'times': [36.33, 37.24, 38.1]})
add('S12', 39.46, 42.55, 'hall', 'joy', 'cheer', 0.3, None,
    cap([[['Function కూడా ', Wt], ['enjoy', G], [' చేశా 🎉', Wt]], [['Diet కూడా ', Wt], ['save', G], [' చేశా! 💜', Wt]]], [39.6, 41.05]), [('sparkle_reveal.mp3', 39.6)], fx=['sparkles'])
e0 = M(42.55); rel = lambda x: round(M(x) - e0, 2); total = round(M(47.88) + 1.4, 2)
add('END', 42.55, 47.88, 'hall', 'joy', 'cheer', 0.3, None, None, [('sparkle_reveal.mp3', 45.94)], fx=['sparkles'],
    end={'lines': [
        {'at': rel(42.67), 'y': 760, 'size': 62, 'parts': [['పెళ్లిలో diet break చేసే', Wt]]},
        {'at': rel(43.45), 'y': 880, 'size': 86, 'pop': True, 'parts': [['friend ని ', Wt], ['TAG', G], [' చెయ్యి 😂', Wt]]},
        {'at': rel(44.6), 'y': 1000, 'size': 54, 'parts': [['🔁 Share చెయ్యి', G]]},
        {'at': rel(45.94), 'y': 1150, 'size': 72, 'pop': True, 'parts': [['Follow ', Wt], ['చెయ్యటం మర్చిపోకు', G]]},
        {'at': rel(46.9), 'y': 1265, 'size': 96, 'pop': True, 'parts': [['బిగిలు! 😎💜', Wt]]},
        {'at': rel(47.1), 'y': 1390, 'size': 46, 'parts': [['@the.unfiltered.evolution', Wt]]}]})
sh[-1]['t1'] = total
json.dump({'_about': "Reel 06 'Diet lo pelli' (wedding while dieting): the code-drawn anime lady acting out the creator's voiceover. Voice: audio/reel06_voice_tight.wav from 0.2 s (scenes/reel06/tighten_voice.py). Cue times were read from the original file's pauses and mapped to the tight file (scenes/reel06/build_config.py).",
           'meta': {'fps': 30, 'total_s': total, 'end_card_from_s': e0, 'voice': 'audio/reel06_voice_tight.wav', 'voice_offset_s': OFF}, 'shots': sh},
          open(f'{R}/config/reel06_shots.json', 'w'), ensure_ascii=False, indent=1)
print(len(sh), 'shots, total', total, 's; S4 dishes at', [d['at'] for d in sh[3]['dishes']])
