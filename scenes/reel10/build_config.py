# Reel 10 "Day 3": builds config/reel10_shots.json. All cue times are written in the ORIGINAL
# voice file's seconds (read off its pauses) and mapped here to the tight voice, plus the 0.2 s offset.
import json
R = '/home/user'; V = json.load(open(f'{R}/config/reel10_voice_map.json')); OFF = 0.2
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
    if 'stamp' in kw: kw['stamp'] = dict(kw['stamp'], at=M(kw['stamp']['at']))
    for k in ('card_at', 'shake_at', 'flash_at', 'right_at'):
        if k in kw: kw[k] = M(kw[k])
    if 'heap' in kw and isinstance(kw['heap'], dict): kw['heap'] = dict(kw['heap'], t0=M(kw['heap']['t0']), t1=M(kw['heap']['t1']))
    if 'clock' in kw: kw['clock'] = [dict(x, at=M(x['at'])) for x in kw['clock']]
    if 'full_anim' in kw: kw['full_anim'] = dict(kw['full_anim'], t0=M(kw['full_anim']['t0']), t1=M(kw['full_anim']['t1']))
    if 'daybadge' in kw: kw['daybadge'] = dict(kw['daybadge'], t0=M(kw['daybadge']['t0']), t1=M(kw['daybadge']['t1']))
    if 'counter' in kw: kw['counter'] = {'times': [M(a) for a in kw['counter']['times']]}
    if 'props' in kw: kw['props'] = [dict(x, at=M(x['at']), **({'until': M(x['until'])} if 'until' in x else {}), **({'move': dict(x['move'], t0=M(x['move']['t0']), t1=M(x['move']['t1']))} if 'move' in x else {})) for x in kw['props']]
    if 'dial_at' in kw: kw['dial_at'] = M(kw['dial_at'])
    if 'dishes' in kw: kw['dishes'] = [dict(x, at=M(x['at'])) for x in kw['dishes']]
    if 'list' in kw: kw['list'] = dict(kw['list'], times=[M(a) for a in kw['list']['times']])
    if day: d['day'] = day
    if caption: d['caption'] = caption
    d.update(kw); sh.append(d)
W = 'whoosh.mp3'
add('S1', 0, 2.88, 'photo', 'smile', 'down', 0.5, 'Day 3 ✨',
    cap([[['DAY 3! ', G], ['✨', Wt]], [['కాళ్ల pain ', Wt], ['కొంచెం తగ్గింది', G], [' 😌', Wt]]], [0.05, 1.23], y=1500, size=80), [('chime_smartwatch.mp3', 0.05)], fx=['sparkles'])
add('S2', 2.88, 6.88, 'alarm_dawn', 'sleepy', 'down', 0.5, 'Day 3 · 5:00 AM',
    cap([[['ఈ రోజు alarm కి ', Wt], ['ఒక్కటే', G], [' snooze 😴', Wt]], [['Progress! ', G], ['😂', Wt]]], [3.0, 5.92], size=78), [(W, 2.8), ('heartbeat_beeps.mp3', 3.0), ('sparkle_reveal.mp3', 5.92)],
    keys=[{'at': 5.92, 'expr': 'joy', 'pose': 'cheer'}], shake_at=3.0, clock=[{'at': 0, 'txt': '5:00'}, {'at': 4.6, 'txt': '5:10'}])
add('S3', 6.88, 11.12, 'terrace', 'determined', 'fists', 0.5, None,
    cap([[['Walk కి వెళ్లా… 🏃‍♀️', Wt]], [['5 కాదు, ', Wt], ['10 minutes', G], [' నడిచా! 💪', Wt]]], [7.06, 8.29], size=80), [(W, 6.8), ('sparkle_reveal.mp3', 9.9)],
    keys=[{'at': 9.9, 'expr': 'joy', 'pose': 'cheer'}], props=[{'emoji': '🔟', 'at': 9.9, 'x': 860, 'y': 1520, 'size': 170}])
add('S4', 11.12, 14.24, 'terrace', 'joy', 'cheer', 0.5, None,
    cap([[['పక్కన uncle ని కూడా', Wt]], [['overtake', G], [' చేశా! 😎', Wt]]], [11.28, 12.3], size=82), [(W, 11.0), (W, 11.6)],
    props=[{'emoji': '👴🏽', 'at': 11.2, 'y': 1430, 'size': 240, 'move': {'x0': 700, 'x1': -250, 't0': 11.2, 't1': 13.6}}, {'emoji': '🏆', 'at': 12.8, 'x': 860, 'y': 1400, 'size': 160}])
add('S5', 14.24, 19.1, 'kitchen_midnight', 'suspicious', 'down', 0.5, 'Evening · 7:30 PM',
    cap([[['కానీ ', Wt], ['evening', G], [' అయ్యేసరికి…', Wt]], [['Fridge లో ', Wt], ['chocolate', G], [' నన్ను చూస్తోంది! 👀', Wt]]], [14.51, 17.02], size=70), [(W, 14.1), ('heartbeat_beeps.mp3', 16.5)],
    keys=[{'at': 16.5, 'expr': 'shock', 'pose': 'down'}], wallclock='7:30',
    props=[{'emoji': '🍫', 'at': 17.02, 'x': 205, 'y': 1180, 'size': 170}, {'emoji': '😉', 'at': 17.8, 'x': 310, 'y': 1060, 'size': 100}])
add('S6', 19.1, 22.97, 'kitchen_midnight', 'eat', 'down', 0.5, None,
    cap([[['‘ఒక్క piece తింటే ', Wt], ['ఏమీ కాదు', G], ['…’', Wt]], [['అని నా మనసు చెప్పింది 😈', Wt]]], [19.61, 21.6], size=74), [(W, 19.0)], wallclock='7:31',
    props=[{'emoji': '🍫', 'at': 19.1, 'x': 205, 'y': 1180, 'size': 170}, {'emoji': '😈', 'at': 21.6, 'x': 880, 'y': 1000, 'size': 150}])
add('S7', 22.97, 27.23, 'kitchen_midnight', 'determined', 'down', 0.5, None,
    cap([[['Fridge open చేశా…', Wt]], [['Water bottle', G], [' తీశా! 💧😂', Wt]]], [23.22, 25.01], size=82), [(W, 22.9), ('sparkle_reveal.mp3', 25.01)],
    keys=[{'at': 25.01, 'expr': 'joy', 'pose': 'snack'}], item='bottle', wallclock='7:32',
    props=[{'emoji': '🍫', 'at': 22.97, 'x': 205, 'y': 1180, 'size': 170, 'until': 25.0}, {'emoji': '😭', 'at': 25.4, 'x': 205, 'y': 1180, 'size': 150}])
add('S8', 27.23, 31.81, 'room_day', 'sad', 'down', 0.5, None,
    cap([[['ఇంట్లో అందరూ: ‘ఏంటి, ', Wt], ['diet', G], [' ఆ?’ 🙄', Wt]], [['‘', Wt], ['మూడు రోజులు', G], [' కూడా ఉండవు!’', Wt]]], [27.41, 29.91], size=66), [(W, 27.1)],
    aunty={'side': 'L', 'emoji': '👵🏽', 'item': '🤭', 'say': 'Diet ఆ?'}, keys=[{'at': 29.91, 'expr': 'suspicious', 'pose': 'down'}])
add('S9', 31.81, 33.88, 'room_day', 'determined', 'fists', 0.5, None,
    cap([[['ఆ మాట కూడా', Wt]], [['motivation', G], [' అయ్యింది! 🔥', Wt]]], [32.04, 32.7], size=84), [(W, 31.7)])
add('S10', 33.88, 41.14, 'terrace', 'smile', 'down', 0.5, 'నిజం 💡',
    cap([[['Day 3 కి ', Wt], ['body అలవాటు', G], [' పడుతుంది', Wt]], [['Craving వస్తుంది… కానీ ', Wt], ['వెళ్లిపోతుంది', G], [' 👋', Wt]]], [35.88, 38.19], size=70), [(W, 33.8)],
    keys=[{'at': 38.19, 'expr': 'happy', 'pose': 'down'}])
add('S11', 41.14, 45.82, 'terrace', 'joy', 'cheer', 0.5, 'చిన్న win 🎉', None, [(W, 41.0)],
    list={'y': 1180, 'check': True, 'items': ['Win ని celebrate చెయ్యి 🎉', '10 min walk', 'ఒక్క “NO” 🍫'], 'times': [41.35, 43.47, 44.6]})
add('S12', 45.82, 49.63, 'photo', 'smile', 'down', 0.5, None,
    cap([[['చిన్న ', Wt], ['wins', G], [' కలిస్తేనే…', Wt]], [['82 → 50 kg! ', G], ['💜', Wt]]], [45.99, 47.7], y=1560, size=78), [('sparkle_reveal.mp3', 47.7)],
    fx=['sparkles'], props=[{'emoji': '🏆', 'at': 47.7, 'x': 540, 'y': 1300, 'size': 200}])
e0 = M(49.63); rel = lambda x: round(M(x) - e0, 2); total = round(M(56.03) + 1.4, 2)
add('END', 49.63, 56.03, 'photo', 'smile', 'down', 0.5, None, None, [('sparkle_reveal.mp3', 54.15)], fx=['sparkles'],
    end={'lines': [
        {'at': rel(49.79), 'y': 740, 'size': 78, 'pop': True, 'parts': [['నీ ', Wt], ['Day 3 win', G], [' ఏంటి? 🏆', Wt]]},
        {'at': rel(51.24), 'y': 870, 'size': 62, 'parts': [['Comment లో ', Wt], ['"DAY 3"', G], [' type చెయ్యి 👇', Wt]]},
        {'at': rel(52.6), 'y': 990, 'size': 54, 'parts': [['🔁 Share చెయ్యి', G]]},
        {'at': rel(54.15), 'y': 1150, 'size': 72, 'pop': True, 'parts': [['Follow ', Wt], ['చెయ్యటం మర్చిపోకు', G]]},
        {'at': rel(55.2), 'y': 1265, 'size': 96, 'pop': True, 'parts': [['బిగిలు! 😎💜', Wt]]},
        {'at': rel(55.4), 'y': 1390, 'size': 46, 'parts': [['@the.unfiltered.evolution', Wt]]}]})
sh[-1]['t1'] = total
json.dump({'_about': "Reel 10 'Day 3': the creator's anime mirror-selfie image (assets/characters/day2_mirror_selfie.jpg, kept out of the repo) in the photo shots, and the code-drawn 'stripes' girl in the acting shots. Voice: audio/reel10_voice_tight.wav from 0.2 s. Cue times read from the original file's pauses and mapped to the tight file.",
           'meta': {'fps': 30, 'total_s': total, 'end_card_from_s': e0, 'voice': 'audio/reel10_voice_tight.wav', 'voice_offset_s': OFF, 'char': 'stripes'}, 'shots': sh},
          open(f'{R}/config/reel10_shots.json', 'w'), ensure_ascii=False, indent=1)
print(len(sh), 'shots, total', total, 's')
