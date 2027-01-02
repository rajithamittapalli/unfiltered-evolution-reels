# Reel 12 "Day 5": builds config/reel12_shots.json. All cue times are written in the ORIGINAL
# voice file's seconds (read off its pauses) and mapped here to the tight voice, plus the 0.2 s offset.
import json
R = '/home/user'; V = json.load(open(f'{R}/config/reel12_voice_map.json')); OFF = 0.2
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
    if 'scale_mv' in kw: kw['scale_mv'] = {'t0': M(kw['scale_mv']['t0']), 't1': M(kw['scale_mv']['t1'])}
    for k in ('card_at', 'shake_at', 'flash_at', 'right_at', 'door_at', 'dial_at', 'pizza_at'):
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
add('S1', 0, 2.55, 'photo', 'smile', 'down', 0.5, 'Day 5 🎉',
    cap([[['DAY 5! ', G], ['🎉', Wt]], [['Weekend', G], [' వచ్చేసింది!', Wt]]], [0.05, 1.1], y=1500, size=84), [('chime_smartwatch.mp3', 0.05)], fx=['sparkles'])
add('S2', 2.55, 7.13, 'room_day', 'happy', 'phone', 0.5, None,
    cap([[['Friends call చేశారు: ‘ఈ రోజు ', Wt], ['outing!', G], ['’ 🎉', Wt]], [['Pizza 🍕 burger 🍔 ice cream 🍦!', Wt]]], [2.72, 5.22], size=64), [(W, 2.5), ('chime_smartwatch.mp3', 2.72)],
    phone={'emoji': '🎉', 'text': 'FRIENDS', 'c0': '#C77DFF', 'c1': '#7B2CBF'},
    props=[{'emoji': '🍕', 'at': 5.22, 'x': 190, 'y': 1350, 'size': 150}, {'emoji': '🍔', 'at': 5.7, 'x': 190, 'y': 1560, 'size': 150}, {'emoji': '🍦', 'at': 6.2, 'x': 900, 'y': 1620, 'size': 150}])
add('S3', 7.13, 10.05, 'room_day', 'shock', 'down', 0.5, 'Day 5 😰',
    cap([[['నా diet… నా walk…', Wt]], [['నా ', Wt], ['Day 5!', G], [' 😰', Wt]]], [7.81, 9.12], size=82), [(W, 7.0), ('heartbeat_beeps.mp3', 7.32)], shake_at=7.32)
add('S4', 10.05, 13.83, 'cafe', 'smile', 'down', 0.5, None,
    cap([[['Restaurant', G], [' లో కూర్చున్నా…', Wt]], [['Pizza cheese ఇలా ', Wt], ['సాగిపోతోంది…', G], [' 🧀😳', Wt]]], [10.25, 12.24], size=72), [(W, 10.0), ('sparkle_reveal.mp3', 12.24)],
    pizza_at=12.24, keys=[{'at': 12.24, 'expr': 'shock', 'pose': 'down'}])
add('S5', 13.83, 22.52, 'cafe', 'eat', 'down', 0.5, None,
    cap([[['Friend: ‘', Wt], ['ఒక్క slice', G], [' ఏ గా…’', Wt]], [['‘నువ్వు diet లో ఉన్నావ్ అని ', Wt], ['ఎవరికీ తెలియదు!', G], ['’ 🤭', Wt]]], [13.97, 15.9], size=62), [(W, 13.8)],
    pizza_at=10.0, aunty={'side': 'L', 'emoji': '🙋🏽‍♀️', 'item': '🍕', 'say': 'ఒక్కటే!'}, keys=[{'at': 19.33, 'expr': 'suspicious', 'pose': 'down'}])
add('S6', 22.52, 27.25, 'cafe', 'determined', 'fists', 0.5, None,
    cap([[['Waiter', G], [' ని పిలిచి…', Wt]], [['Grilled chicken 🍗 salad 🥗 lime soda 🍋!', Wt]]], [22.71, 24.1], size=60), [(W, 22.4), ('sparkle_reveal.mp3', 24.1)],
    props=[{'emoji': '🍗', 'at': 24.6, 'x': 260, 'y': 1690, 'size': 170}, {'emoji': '🥗', 'at': 25.4, 'x': 540, 'y': 1700, 'size': 170}, {'emoji': '🍋', 'at': 26.2, 'x': 820, 'y': 1690, 'size': 150}])
add('S7', 27.25, 32.41, 'cafe', 'joy', 'cheer', 0.5, None,
    cap([[['Friends అందరూ నా వైపు ఇలా చూశారు! 😲', Wt]], [['‘నువ్వు ', Wt], ['మారిపోయావ్', G], [' రా!’ 😎', Wt]]], [28.09, 30.88], size=62), [(W, 27.1), ('heartbeat_beeps.mp3', 28.09)],
    props=[{'emoji': '😲', 'at': 28.09, 'x': 130, 'y': 1250, 'size': 190}, {'emoji': '😲', 'at': 28.4, 'x': 950, 'y': 1250, 'size': 190}, {'emoji': '🍗', 'at': 27.25, 'x': 260, 'y': 1690, 'size': 170}, {'emoji': '🥗', 'at': 27.25, 'x': 540, 'y': 1700, 'size': 170}, {'emoji': '🍋', 'at': 27.25, 'x': 820, 'y': 1690, 'size': 150}])
add('S8', 32.41, 38.6, 'cafe', 'suspicious', 'down', 0.5, 'Dessert time 🍦',
    cap([[['కానీ ', Wt], ['dessert', G], [' time కి…', Wt]], [['ఒక్క spoon ice cream తీసుకున్నా! 🍦😂', Wt]]], [32.6, 34.88], size=64), [(W, 32.3), ('sparkle_reveal.mp3', 34.88), ('heartbeat_beeps.mp3', 37.09)],
    keys=[{'at': 34.88, 'expr': 'joy', 'pose': 'down'}], stamp={'at': 37.09, 'text': '1 SPOON ONLY!', 'y': 1400},
    props=[{'emoji': '🍦', 'at': 34.88, 'x': 540, 'y': 1660, 'size': 190}])
add('S9', 38.6, 44.33, 'terrace', 'smile', 'down', 0.5, 'నిజం 💡',
    cap([[['Diet అంటే ', Wt], ['friends ని వదిలేయడం', G], [' కాదు 💜', Wt]], [['బయటికి వెళ్లు, ', Wt], ['enjoy', G], [' చెయ్యి! 🎉', Wt]]], [39.95, 42.59], size=66), [(W, 38.5)],
    keys=[{'at': 42.59, 'expr': 'happy', 'pose': 'down'}])
add('S10', 44.33, 49.65, 'terrace', 'joy', 'cheer', 0.5, 'Weekend rules 🎉', None, [(W, 44.2)],
    list={'y': 1180, 'check': True, 'items': ['Plate నువ్వే choose 🍽️', 'ఒక్క spoon తో ఏం కాదు 🥄', 'రేపు మళ్లీ walk 🚶‍♀️'], 'times': [44.47, 46.21, 47.79]})
add('S11', 49.65, 54.1, 'photo', 'smile', 'down', 0.5, None,
    cap([[['నేను కూడా ', Wt], ['friends తో', G], [' బయటికి వెళ్తూనే…', Wt]], [['82 → 50 kg', G], [' కి వచ్చా! 💜', Wt]]], [49.82, 51.9], y=1560, size=70), [('sparkle_reveal.mp3', 51.9)],
    fx=['sparkles'], props=[{'emoji': '🏆', 'at': 51.9, 'x': 540, 'y': 1300, 'size': 200}])
e0 = M(54.1); rel = lambda x: round(M(x) - e0, 2); total = round(M(60.76) + 1.4, 2)
add('END', 54.1, 60.76, 'photo', 'smile', 'down', 0.5, None, None, [('sparkle_reveal.mp3', 58.8)], fx=['sparkles'],
    end={'lines': [
        {'at': rel(54.24), 'y': 740, 'size': 76, 'pop': True, 'parts': [['నీ ', Wt], ['weekend plan', G], [' ఏంటి? 🎉', Wt]]},
        {'at': rel(55.68), 'y': 870, 'size': 62, 'parts': [['Comment లో ', Wt], ['"DAY 5"', G], [' type చెయ్యి 👇', Wt]]},
        {'at': rel(57.1), 'y': 990, 'size': 54, 'parts': [['🔁 Share చెయ్యి', G]]},
        {'at': rel(58.8), 'y': 1150, 'size': 72, 'pop': True, 'parts': [['Follow ', Wt], ['చెయ్యటం మర్చిపోకు', G]]},
        {'at': rel(59.8), 'y': 1265, 'size': 96, 'pop': True, 'parts': [['బిగిలు! 😎💜', Wt]]},
        {'at': rel(60.0), 'y': 1390, 'size': 46, 'parts': [['@the.unfiltered.evolution', Wt]]}]})
sh[-1]['t1'] = total
json.dump({'_about': "Reel 12 'Day 5': the creator's anime mirror-selfie image (assets/characters/day2_mirror_selfie.jpg, kept out of the repo) in the photo shots, and the code-drawn 'stripes' girl in the acting shots. Voice: audio/reel12_voice_tight.wav from 0.2 s. Cue times read from the original file's pauses and mapped to the tight file.",
           'meta': {'fps': 30, 'total_s': total, 'end_card_from_s': e0, 'voice': 'audio/reel12_voice_tight.wav', 'voice_offset_s': OFF, 'char': 'stripes'}, 'shots': sh},
          open(f'{R}/config/reel12_shots.json', 'w'), ensure_ascii=False, indent=1)
print(len(sh), 'shots, total', total, 's')
