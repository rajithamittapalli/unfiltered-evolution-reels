# Reel 08 "Day 1": builds config/reel08_shots.json. All cue times are written in the ORIGINAL
# voice file's seconds (read off its pauses) and mapped here to the tight voice, plus the 0.2 s offset.
import json
R = '/home/user'; V = json.load(open(f'{R}/config/reel08_voice_map.json')); OFF = 0.2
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
add('S1', 0, 3.82, 'room_day', 'joy', 'cheer', 0.9, None,
    cap([[['DAY 1! ', G], ['🔥', Wt]], [['ఈ రోజు నుంచి నా ', Wt], ['fitness journey', G], [' start! 💪', Wt]]], [0.05, 1.35], size=76), [('chime_smartwatch.mp3', 0.05)], fx=['sparkles'])
add('S2', 3.82, 8.5, 'room_day', 'happy', 'down', 0.9, 'Shopping 🛍️',
    cap([[['New ', Wt], ['shoes', G], [' 👟 New ', Wt], ['bottle', G], [' 🥤', Wt]], [['Gym outfit కూడా ', Wt], ['ready!', G], [' 🎽', Wt]]], [3.97, 6.88], size=72), [(W, 3.7), ('sparkle_reveal.mp3', 3.97)],
    props=[{'emoji': '👟', 'at': 3.97, 'x': 250, 'y': 1450, 'size': 200}, {'emoji': '🥤', 'at': 5.4, 'x': 830, 'y': 1450, 'size': 200}, {'emoji': '🎽', 'at': 6.88, 'x': 540, 'y': 1560, 'size': 200}])
add('S3', 8.5, 14.33, 'alarm_dawn', 'determined', 'down', 0.9, 'Day 1 · 5:00 AM',
    cap([[['Alarm ', Wt], ['5 కి', G], [' పెట్టా ⏰', Wt]], [['Snooze… 😴 ', Wt], ['Snooze… 😴', G]]], [8.68, 13.17], size=80), [(W, 8.4), ('heartbeat_beeps.mp3', 10.69), ('heartbeat_beeps.mp3', 13.17)],
    keys=[{'at': 10.3, 'expr': 'sleepy', 'pose': 'down'}], clock=[{'at': 8.5, 'txt': '5:00'}, {'at': 13.0, 'txt': '5:10'}])
add('S4', 14.33, 19.46, 'room_day', 'happy', 'down', 0.9, '6:00 AM 😅',
    cap([[['6 కి ', G], ['లేచా 😅', Wt]], [['పర్లేదు, ', Wt], ['Day 1', G], [' కదా! 😌', Wt]]], [15.72, 17.4], size=84), [(W, 14.2)],
    keys=[{'at': 17.4, 'expr': 'smile', 'pose': 'fists'}])
add('S5', 19.46, 24.51, 'terrace', 'determined', 'fists', 0.9, 'Walk 🚶‍♀️',
    cap([[['Walk ', G], ['start చేశా 🚶‍♀️', Wt]], [['2 minutes కే… ', Wt], ['ఊపిరి ఆడలేదు!', G], [' 😮‍💨', Wt]]], [19.63, 21.3], size=72), [(W, 19.35), ('heartbeat_beeps.mp3', 23.0)],
    keys=[{'at': 21.3, 'expr': 'sad', 'pose': 'down'}, {'at': 23.0, 'expr': 'shock', 'pose': 'down'}], props=[{'emoji': '💦', 'at': 21.3, 'x': 760, 'y': 640, 'size': 110}])
add('S6', 24.51, 28.1, 'terrace', 'suspicious', 'down', 0.9, None,
    cap([[['పక్కన ', Wt], ['uncle', G], [' 👴🏽', Wt]], [['నా కంటే ', Wt], ['fast', G], [' గా నడుస్తున్నారు 😂', Wt]]], [24.68, 25.9], size=74), [(W, 24.4), (W, 25.0)],
    keys=[{'at': 27.54, 'expr': 'happy', 'pose': 'shy'}], props=[{'emoji': '👴🏽', 'at': 24.8, 'y': 1430, 'size': 260, 'move': {'x0': -200, 'x1': 1300, 't0': 24.8, 't1': 27.3}}])
add('S7', 28.1, 31.67, 'mirror_day', 'suspicious', 'down', 0.9, 'ఇంటికి వచ్చాక 🏠',
    cap([[['Mirror', G], [' చూశా 🪞', Wt]], [['ఏమీ ', Wt], ['మారలేదు?!', G], [' 🤨', Wt]]], [28.28, 30.36], size=84), [(W, 28.0)],
    keys=[{'at': 30.36, 'expr': 'shock', 'pose': 'down'}])
add('S8', 31.67, 34.76, 'rain_cry', 'sad', 'down', 0.9, None,
    cap([[['‘నాకు ఇది ', Wt], ['కాదు', G], ['’ అనిపించింది 😞', Wt]]], [31.88], size=76), [(W, 31.6)], mood='low', keys=[{'at': 33.2, 'expr': 'cry', 'pose': 'wipe'}])
add('S9', 34.76, 39.52, 'room_day', 'shy', 'shy', 0.6, None,
    cap([[['కానీ నిజం చెప్పాలంటే… 🙈', Wt]], [['నేను కూడా ', Wt], ['ఇలానే', G], [' start చేశా 💜', Wt]]], [35.23, 37.65], y=340, size=74), [(W, 34.6)],
    keys=[{'at': 37.65, 'expr': 'smile', 'pose': 'down'}])
add('S10', 39.52, 43.75, 'terrace', 'sad', 'down', 0.95, 'నా Day 1 · 2024',
    cap([[['82 kg', G], [' 😔', Wt]], [['5 minutes కూడా ', Wt], ['నడవలేకపోయా', G]]], [39.7, 41.3], size=84), [(W, 39.4)], mood='low')
add('S11', 43.75, 46.45, 'terrace', 'determined', 'fists', 0.95, None,
    cap([[['రోజూ ', Wt], ['చిన్న step', G], [' 👣', Wt]], [['రోజూ ', Wt], ['కొంచెం', G]]], [43.88, 45.44], size=84), [(W, 43.6)],
    full_anim={'from': 0.95, 'to': 0.2, 't0': 43.9, 't1': 46.3}, daybadge={'from': 1, 'to': 365, 't0': 43.9, 't1': 46.3})
add('S12', 46.45, 50.32, 'sparkle', 'joy', 'cheer', 0.05, None,
    cap([[['ఇప్పుడు ', Wt], ['50 kg!', G], [' 💜', Wt]], [['Day 1', G], [' కి అందరూ భయపడతారు', Wt]]], [46.57, 48.27], size=78), [('sparkle_reveal.mp3', 46.57)], fx=['sparkles'])
add('S13', 50.32, 53.83, 'sparkle', 'determined', 'fists', 0.05, None,
    cap([[['కానీ అది లేకపోతే', Wt]], [['Day 365', G], [' రాదు! 🔥', Wt]]], [50.43, 51.9], size=88), [(W, 50.2), ('sparkle_reveal.mp3', 51.9)], fx=['sparkles'], daybadge={'from': 365, 'to': 365, 't0': 51.9, 't1': 52.0})
e0 = M(53.83); rel = lambda x: round(M(x) - e0, 2); total = round(M(60.29) + 1.4, 2)
add('END', 53.83, 60.29, 'sparkle', 'joy', 'cheer', 0.05, None, None, [('sparkle_reveal.mp3', 58.35)], fx=['sparkles'],
    end={'lines': [
        {'at': rel(53.95), 'y': 740, 'size': 80, 'pop': True, 'parts': [['నీ ', Wt], ['Day 1', G], [' ఎప్పుడు? 🤔', Wt]]},
        {'at': rel(55.3), 'y': 870, 'size': 62, 'parts': [['Comment లో ', Wt], ['"DAY 1"', G], [' type చెయ్యి 👇', Wt]]},
        {'at': rel(57.0), 'y': 990, 'size': 54, 'parts': [['🔁 Share చెయ్యి', G]]},
        {'at': rel(58.35), 'y': 1150, 'size': 72, 'pop': True, 'parts': [['Follow ', Wt], ['చెయ్యటం మర్చిపోకు', G]]},
        {'at': rel(59.4), 'y': 1265, 'size': 96, 'pop': True, 'parts': [['బిగిలు! 😎💜', Wt]]},
        {'at': rel(59.6), 'y': 1390, 'size': 46, 'parts': [['@the.unfiltered.evolution', Wt]]}]})
sh[-1]['t1'] = total
json.dump({'_about': "Reel 08 'Day 1': the second code-drawn girl (scenes/lady/lady.js char 'meghu': open wavy hair, coral salwar kurti, mustard dupatta) acting out the creator's voiceover. Voice: audio/reel08_voice_tight.wav from 0.2 s (scenes/reel08/tighten_voice.py). Cue times were read from the original file's pauses and mapped to the tight file (scenes/reel08/build_config.py).",
           'meta': {'fps': 30, 'total_s': total, 'end_card_from_s': e0, 'voice': 'audio/reel08_voice_tight.wav', 'voice_offset_s': OFF, 'char': 'meghu'}, 'shots': sh},
          open(f'{R}/config/reel08_shots.json', 'w'), ensure_ascii=False, indent=1)
print(len(sh), 'shots, total', total, 's')
