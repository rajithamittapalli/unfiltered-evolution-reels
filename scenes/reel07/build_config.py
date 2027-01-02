# Reel 07 "Sankranti ki diet lo unte": builds config/reel07_shots.json. All cue times are written in the ORIGINAL
# voice file's seconds (read off its pauses) and mapped here to the tight voice, plus the 0.2 s offset.
import json
R = '/home/user'; V = json.load(open(f'{R}/config/reel07_voice_map.json')); OFF = 0.2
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
    if 'counter' in kw: kw['counter'] = {'times': [M(a) for a in kw['counter']['times']]}
    if 'props' in kw: kw['props'] = [dict(x, at=M(x['at'])) for x in kw['props']]
    if 'dial_at' in kw: kw['dial_at'] = M(kw['dial_at'])
    if 'dishes' in kw: kw['dishes'] = [dict(x, at=M(x['at'])) for x in kw['dishes']]
    if 'list' in kw: kw['list'] = dict(kw['list'], times=[M(a) for a in kw['list']['times']])
    if day: d['day'] = day
    if caption: d['caption'] = caption
    d.update(kw); sh.append(d)
W = 'whoosh.mp3'
SW = [{'kind': 'ariselu', 'name': 'అరిసెలు', 'at': 6.7}, {'kind': 'sakinalu', 'name': 'సకినాలు', 'at': 7.35}, {'kind': 'bobbatlu', 'name': 'బొబ్బట్లు', 'at': 8.0}, {'kind': 'pootharekulu', 'name': 'పూతరేకులు', 'at': 8.6}]
SWS = [dict(x, at=0.0) for x in SW]
add('S1', 0, 1.85, 'room_day', 'determined', 'fists', 0.3, 'Sankranti 🪁',
    cap([[['Sankranti కి ', Wt], ['village', G], [' కి వెళ్తున్నా 🚌', Wt]]], [0.05], size=72), [('chime_smartwatch.mp3', 0.05)])
add('S1b', 1.85, 3.7, 'room_day', 'smile', 'fists', 0.3, 'Sankranti 🪁',
    cap([[['Diet box', G], [' కూడా pack చేశా! 🥗', Wt]]], [1.99], size=76), [], cont=True, props=[{'emoji': '🥗', 'at': 1.99, 'x': 800, 'y': 1420, 'size': 240}])
add('S2', 3.7, 9.55, 'village', 'suspicious', 'down', 0.3, 'ఊరిలో 🏡',
    cap([[['ఊరికి వెళ్లగానే… ', Wt], ['😳', Wt]], [['అమ్మమ్మ ', Wt], ['kitchen', G], [' లో…', Wt]]], [3.88, 5.64]), [(W, 3.6), ('heartbeat_beeps.mp3', 5.0), ('sparkle_reveal.mp3', 6.7)],
    keys=[{'at': 5.0, 'expr': 'shock', 'pose': 'down'}, {'at': 7.0, 'expr': 'happy', 'pose': 'down'}], shake_at=5.0, dishes=SW)
add('S3', 9.55, 12.74, 'village', 'sad', 'down', 0.3, 'అమ్మమ్మ 👵🏽',
    cap([[['‘ఏంటి అమ్మా, ఇంత ', Wt], ['చిక్కిపోయావ్?', G], ['’', Wt]], [['‘ఈ ', Wt], ['అరిసెలు', G], [' తిను!’ 🍪', Wt]]], [9.72, 11.88], size=72), [(W, 9.45)],
    aunty={'side': 'R', 'emoji': '👵🏽', 'item': '🍪', 'say': '!!'})
add('S4', 12.74, 18.04, 'village', 'sad', 'shy', 0.3, None,
    cap([[['‘వద్దు అమ్మమ్మ, నేను ', Wt], ['diet', G], [' లో ఉన్నా…’', Wt]], [['అమ్మమ్మ ', Wt], ['వినలేదు', G], [' 😂', Wt]]], [12.92, 16.39], size=68), [(W, 12.65), ('sparkle_reveal.mp3', 16.39)],
    keys=[{'at': 16.39, 'expr': 'shock', 'pose': 'plate'}], heap={'from': 1.0, 'to': 3.4, 't0': 16.5, 't1': 17.9}, aunty={'side': 'R', 'emoji': '👵🏽', 'item': '🍪', 'say': '😤'})
add('S5', 18.04, 21.72, 'village', 'eat', 'snack', 0.3, None,
    cap([[['‘ఒక్క ', Wt], ['అరిసె', G], [' మాత్రమే…’ 😋', Wt]], [['ఒక్కటి… రెండు… ', Wt], ['మూడు…', G], [' 🙈', Wt]]], [18.19, 20.0], size=74), [(W, 17.95)],
    item='ariselu', counter={'times': [20.0, 20.6, 21.02]}, dishes=SWS)
add('S6', 21.72, 27.84, 'kites', 'happy', 'snack', 0.3, 'సాయంత్రం 🪁',
    cap([[['Terrace పైన ', Wt], ['గాలిపటాలు', G], [' 🪁', Wt]], [['కానీ నా చేతిలో ', Wt], ['సకినాలు!', G], [' 😂', Wt]]], [23.3, 25.84], size=74), [(W, 21.6)],
    item='sakinalu', keys=[{'at': 25.84, 'expr': 'eat', 'pose': 'snack'}])
add('S7', 27.84, 31.35, 'scale', 'suspicious', 'down', 0.55, 'Sankranti తర్వాత',
    cap([[['తెలియకుండా ', Wt], ['3 రోజులు', G], ['… 📅', Wt]], [['3 కిలోలు!', G], [' 😱', Wt]]], [28.0, 29.91], size=80), [(W, 27.75), ('heartbeat_beeps.mp3', 29.91)],
    keys=[{'at': 29.91, 'expr': 'shock', 'pose': 'down'}], shake_at=29.91, dial_at=28.4, dial=[50, 53])
add('S8', 31.35, 34.39, 'room_day', 'shy', 'shy', 0.3, None,
    cap([[['కానీ ఈ సారి… 🙈', Wt]], [['ఒక ', Wt], ['trick', G], [' నేర్చుకున్నా 💡', Wt]]], [31.71, 33.0], y=340, size=76), [(W, 31.25)],
    keys=[{'at': 33.0, 'expr': 'smile', 'pose': 'down'}])
add('S9', 34.39, 38.56, 'village', 'smile', 'plate', 0.2, 'Festival trick 💡', None, [(W, 34.3)], heap=0.6, plate_s=0.72,
    list={'y': 1180, 'check': True, 'items': ['ఒక్క sweet మాత్రమే 🍬', 'తిన్నాక walk 🚶‍♀️', 'చాలా నీళ్లు 💧'], 'times': [34.58, 35.98, 37.3]})
add('S10', 38.56, 41.52, 'kites', 'joy', 'cheer', 0.05, None,
    cap([[['Festival కూడా ', Wt], ['enjoy', G], [' చేశా 🪁', Wt]], [['Diet కూడా ', Wt], ['save', G], [' చేశా! 💜', Wt]]], [38.72, 40.1]), [('sparkle_reveal.mp3', 38.72)], fx=['sparkles'])
e0 = M(41.52); rel = lambda x: round(M(x) - e0, 2); total = round(M(47.23) + 1.4, 2)
add('END', 41.52, 47.23, 'kites', 'joy', 'cheer', 0.05, None, None, [('sparkle_reveal.mp3', 45.22)], fx=['sparkles'],
    end={'lines': [
        {'at': rel(41.63), 'y': 760, 'size': 62, 'parts': [['Sankranti కి diet break చేసే', Wt]]},
        {'at': rel(42.7), 'y': 880, 'size': 86, 'pop': True, 'parts': [['friend ని ', Wt], ['TAG', G], [' చెయ్యి 😂', Wt]]},
        {'at': rel(44.0), 'y': 1000, 'size': 54, 'parts': [['🔁 Share చెయ్యి', G]]},
        {'at': rel(45.22), 'y': 1150, 'size': 72, 'pop': True, 'parts': [['Follow ', Wt], ['చెయ్యటం మర్చిపోకు', G]]},
        {'at': rel(46.35), 'y': 1265, 'size': 96, 'pop': True, 'parts': [['బిగిలు! 😎💜', Wt]]},
        {'at': rel(46.6), 'y': 1390, 'size': 46, 'parts': [['@the.unfiltered.evolution', Wt]]}]})
sh[-1]['t1'] = total
json.dump({'_about': "Reel 07 'Sankranti ki diet lo unte': the code-drawn anime lady acting out the creator's voiceover. Voice: audio/reel07_voice_tight.wav from 0.2 s (scenes/reel07/tighten_voice.py). Cue times were read from the original file's pauses and mapped to the tight file (scenes/reel07/build_config.py).",
           'meta': {'fps': 30, 'total_s': total, 'end_card_from_s': e0, 'voice': 'audio/reel07_voice_tight.wav', 'voice_offset_s': OFF}, 'shots': sh},
          open(f'{R}/config/reel07_shots.json', 'w'), ensure_ascii=False, indent=1)
print(len(sh), 'shots, total', total, 's')
