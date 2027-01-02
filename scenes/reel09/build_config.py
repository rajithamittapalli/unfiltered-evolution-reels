# Reel 09 "Day 2": builds config/reel09_shots.json. All cue times are written in the ORIGINAL
# voice file's seconds (read off its pauses) and mapped here to the tight voice, plus the 0.2 s offset.
import json
R = '/home/user'; V = json.load(open(f'{R}/config/reel09_voice_map.json')); OFF = 0.2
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
add('S1', 0, 3.23, 'photo', 'smile', 'down', 0.5, 'Day 2 ✨',
    cap([[['DAY 2! ', G], ['✨', Wt]], [['నిన్న ', Wt], ['Day 1', G], [' complete చేశా! ✅', Wt]]], [0.05, 1.31], y=1500, size=80), [('chime_smartwatch.mp3', 0.05)], fx=['sparkles'])
add('S2', 3.23, 5.97, 'room_day', 'determined', 'fists', 0.5, None,
    cap([[['ఈ రోజు ఇంకా ', Wt], ['strong', G], [' గా', Wt]], [['start చేస్తా! 💪', Wt]]], [3.44, 4.6], size=84), [(W, 3.1)])
add('S3', 5.97, 10.77, 'alarm_dawn', 'determined', 'down', 0.5, 'Day 2 · 7:00 AM',
    cap([[['కానీ bed నుంచి లేవగానే…', Wt]], [['కాళ్లు ', Wt], ['full pain!', G], [' 😫', Wt]]], [6.24, 9.14], size=78), [(W, 5.85), ('heartbeat_beeps.mp3', 8.55)],
    keys=[{'at': 6.9, 'expr': 'shock', 'pose': 'down'}, {'at': 9.14, 'expr': 'cry', 'pose': 'down'}], shake_at=8.55, clock=[{'at': 0, 'txt': '7:00'}],
    props=[{'emoji': '💥', 'at': 9.14, 'x': 300, 'y': 1620, 'size': 150}, {'emoji': '💥', 'at': 9.3, 'x': 780, 'y': 1640, 'size': 150}])
add('S4', 10.77, 14.38, 'stairs', 'sad', 'down', 0.5, None,
    cap([[['Stairs దిగాలంటే… 😂', Wt]], [['Baby', G], [' లా ఒక్కో step! 👶', Wt]]], [11.6, 12.9], size=80), [(W, 10.65)],
    props=[{'emoji': '👶', 'at': 12.9, 'x': 860, 'y': 1500, 'size': 180}])
add('S5', 14.38, 16.49, 'photo', 'smile', 'down', 0.5, None,
    cap([[['Mirror ముందు ', Wt], ['selfie', G], [' తీశా 🤳', Wt]]], [14.6], y=1560, size=78), [('sparkle_reveal.mp3', 15.6)], flash_at=15.6)
add('S6', 16.49, 20.21, 'compare', 'smile', 'down', 0.5, None,
    cap([[['నిన్న photo… ', Wt], ['ఈ రోజు photo…', G], [' 🤔', Wt]]], [16.75], size=70), [(W, 16.4), ('heartbeat_beeps.mp3', 19.0)],
    right_at=17.88, stamp={'at': 19.0, 'text': 'SAME TO SAME! 😂'})
add('S7', 20.21, 23.41, 'rain_cry', 'sad', 'down', 0.5, None,
    cap([[['Motivation', G], [' ఎక్కడ పోయిందో', Wt]], [['తెలియదు 😞', Wt]]], [20.44, 21.5], size=80), [(W, 20.1)], mood='low', keys=[{'at': 22.86, 'expr': 'cry', 'pose': 'wipe'}])
add('S8', 23.41, 28.89, 'room_day', 'suspicious', 'phone', 0.5, 'Friend calling 📞',
    cap([[['‘ఈ రోజు ', Wt], ['skip', G], [' చెయ్, రేపు చేద్దాం’', Wt]], [['చాలా ', Wt], ['tempting', G], [' గా ఉంది! 😏', Wt]]], [24.95, 27.4], size=70), [(W, 23.3), ('chime_smartwatch.mp3', 23.74)],
    keys=[{'at': 26.83, 'expr': 'happy', 'pose': 'phone'}], phone={'emoji': '📞', 'text': 'FRIEND', 'c0': '#7CD992', 'c1': '#2E9E58'})
add('S9', 28.89, 30.91, 'room_day', 'smile', 'shy', 0.5, None,
    cap([[['కానీ ఒక ', Wt], ['నిజం', G], [' చెప్పనా? 🤫', Wt]]], [29.13], size=84), [(W, 28.8)], keys=[{'at': 30.0, 'expr': 'smile', 'pose': 'down'}])
add('S10', 30.91, 36.13, 'terrace', 'determined', 'fists', 0.5, 'నిజం 💡', None, [(W, 30.8)],
    list={'y': 1180, 'check': False, 'items': ['Day 1 = easy 😌', 'అందరూ start చేస్తారు 🏁', 'Day 2 = అసలు test! 🔥'], 'times': [31.14, 32.55, 33.99]})
add('S11', 36.13, 41.72, 'terrace', 'smile', 'down', 0.5, None,
    cap([[['Pain అంటే ', Wt], ['body మారుతోంది', G], [' 💪', Wt]], [['Slow గా అయినా, చిన్న walk అయినా… ', Wt], ['చాలు!', G]]], [36.33, 38.71], size=68), [(W, 36.0)])
add('S12', 41.72, 46.7, 'photo', 'smile', 'down', 0.5, None,
    cap([[['నేను ', Wt], ['Day 2', G], [' కి వెళ్లా కాబట్టే…', Wt]], [['ఈ రోజు ', Wt], ['Day 365', G], [' చూశా! 💜', Wt]]], [41.87, 43.91], y=1560, size=72), [('sparkle_reveal.mp3', 43.91)],
    fx=['sparkles'], daybadge={'from': 2, 'to': 365, 't0': 43.91, 't1': 45.9, 'y': 1290})
e0 = M(46.7); rel = lambda x: round(M(x) - e0, 2); total = round(M(53.12) + 1.4, 2)
add('END', 46.7, 53.12, 'photo', 'smile', 'down', 0.5, None, None, [('sparkle_reveal.mp3', 51.0)], fx=['sparkles'],
    end={'lines': [
        {'at': rel(46.86), 'y': 740, 'size': 78, 'pop': True, 'parts': [['నువ్వు ', Wt], ['Day 2', G], [' కి వచ్చావా? 🤔', Wt]]},
        {'at': rel(48.44), 'y': 870, 'size': 62, 'parts': [['Comment లో ', Wt], ['"DAY 2"', G], [' type చెయ్యి 👇', Wt]]},
        {'at': rel(50.0), 'y': 990, 'size': 54, 'parts': [['🔁 Share చెయ్యి', G]]},
        {'at': rel(51.0), 'y': 1150, 'size': 72, 'pop': True, 'parts': [['Follow ', Wt], ['చెయ్యటం మర్చిపోకు', G]]},
        {'at': rel(52.2), 'y': 1265, 'size': 96, 'pop': True, 'parts': [['బిగిలు! 😎💜', Wt]]},
        {'at': rel(52.4), 'y': 1390, 'size': 46, 'parts': [['@the.unfiltered.evolution', Wt]]}]})
sh[-1]['t1'] = total
json.dump({'_about': "Reel 09 'Day 2': the creator's anime mirror-selfie image (assets/characters/day2_mirror_selfie.jpg, kept out of the repo) in the photo shots, and the code-drawn 'stripes' girl (the same look, in a striped cardigan) in the acting shots. Voice: audio/reel09_voice_tight.wav from 0.2 s. Cue times read from the original file's pauses and mapped to the tight file.",
           'meta': {'fps': 30, 'total_s': total, 'end_card_from_s': e0, 'voice': 'audio/reel09_voice_tight.wav', 'voice_offset_s': OFF, 'char': 'stripes'}, 'shots': sh},
          open(f'{R}/config/reel09_shots.json', 'w'), ensure_ascii=False, indent=1)
print(len(sh), 'shots, total', total, 's')
