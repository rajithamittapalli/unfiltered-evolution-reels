# Reel 11 "Day 4": builds config/reel11_shots.json. All cue times are written in the ORIGINAL
# voice file's seconds (read off its pauses) and mapped here to the tight voice, plus the 0.2 s offset.
import json
R = '/home/user'; V = json.load(open(f'{R}/config/reel11_voice_map.json')); OFF = 0.2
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
    for k in ('card_at', 'shake_at', 'flash_at', 'right_at', 'door_at', 'dial_at'):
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
add('S1', 0, 3.5, 'photo', 'smile', 'down', 0.5, 'Day 4 ⚖️',
    cap([[['DAY 4! ', G], ['⚖️', Wt]], [['ఈ రోజు ', Wt], ['scale', G], [' ఎక్కా!', Wt]]], [0.05, 1.32], y=1500, size=80), [('chime_smartwatch.mp3', 0.05)], fx=['sparkles'])
add('S2', 3.5, 8.14, 'scale', 'sleepy', 'down', 0.5, None,
    cap([[['కళ్లు మూసుకుని… 🙈', Wt]], [['ఏంటి?! ', Wt], ['Half kilo', G], [' పెరిగింది! 😱', Wt]]], [3.81, 5.96], size=78), [(W, 3.4), ('heartbeat_beeps.mp3', 5.96)],
    keys=[{'at': 5.96, 'expr': 'shock', 'pose': 'down'}], shake_at=5.96, dial_at=5.2, dial=[82.0, 82.5])
add('S3', 8.14, 13.52, 'rain_cry', 'cry', 'wipe', 0.5, None,
    cap([[['3 రోజులు walk, water, chocolate కి NO…', Wt]], [['అన్నీ ', Wt], ['waste', G], [' ఆ?! 😭', Wt]]], [8.33, 11.35], size=64), [(W, 8.0)], mood='low')
add('S4', 13.52, 18.05, 'cupboard', 'suspicious', 'fists', 0.5, None,
    cap([[['Scale ని ', Wt], ['cupboard', G], [' లో దాచేశా! 🚪😂', Wt]], [['ఇంక నువ్వు నాకు ', Wt], ['కనిపించకు!', G], [' 😤', Wt]]], [13.72, 15.56], size=72), [(W, 13.72), ('heartbeat_beeps.mp3', 15.2)],
    scale_mv={'t0': 13.8, 't1': 14.9}, door_at=15.1, shake_at=15.2, keys=[{'at': 15.56, 'expr': 'determined', 'pose': 'fists'}])
add('S5', 18.05, 21.2, 'room_day', 'sad', 'down', 0.5, None,
    cap([[['ఇక ', Wt], ['diet వదిలేద్దాం', G], [' అనుకున్నా 😞', Wt]]], [18.28], size=80), [(W, 17.9)])
add('S6', 21.2, 24.95, 'mirror_day', 'smile', 'down', 0.5, None,
    cap([[['కానీ ready అవుతుంటే…', Wt]], [['Jeans', G], [' కొంచెం loose అయ్యింది! 👖', Wt]]], [21.4, 23.42], size=74), [(W, 21.1), ('sparkle_reveal.mp3', 23.42)],
    keys=[{'at': 23.0, 'expr': 'shock', 'pose': 'down'}], props=[{'emoji': '👖', 'at': 23.42, 'x': 880, 'y': 1500, 'size': 220}])
add('S7', 24.95, 30.23, 'mirror_day', 'joy', 'cheer', 0.5, None,
    cap([[['Button ', Wt], ['easy', G], [' గా పెట్టేశా! ✅', Wt]], [['Scale చెప్పలేదు… ', Wt], ['jeans చెప్పింది!', G], [' 💜', Wt]]], [25.05, 27.48], size=70), [(W, 24.9), ('sparkle_reveal.mp3', 25.6)],
    fx=['sparkles'], props=[{'emoji': '👖', 'at': 24.95, 'x': 880, 'y': 1500, 'size': 220}, {'emoji': '✅', 'at': 25.6, 'x': 880, 'y': 1300, 'size': 150}])
add('S8', 30.23, 37.35, 'terrace', 'smile', 'down', 0.5, 'నిజం 💡',
    cap([[['మొదట్లో ', Wt], ['scale రోజూ మారుతుంది', G]], [['Water 💧 salt 🧂 sleep 😴… అన్నీ వల్ల', Wt]]], [31.88, 34.51], size=70), [(W, 30.1)],
    keys=[{'at': 34.51, 'expr': 'happy', 'pose': 'down'}])
add('S9', 37.35, 42.5, 'terrace', 'joy', 'cheer', 0.5, 'Non-scale wins 🏆',
    cap([[['Scale ఒక్కటే ', Wt], ['progress కాదు!', G]]], [37.58], size=78), [(W, 37.2)],
    list={'y': 1180, 'check': True, 'items': ['Energy ⚡', 'Better sleep 😴', 'Loose jeans 👖'], 'times': [39.67, 40.6, 41.5]})
add('S10', 42.5, 47.61, 'room_day', 'cry', 'down', 0.5, None,
    cap([[['నేను కూడా మొదట్లో scale చూసి ', Wt], ['ఏడ్చేదాన్ని', G], [' 🥲', Wt]], [['తర్వాత ', Wt], ['వారానికి ఒక్కసారే', G], [' చూశా 📅', Wt]]], [42.66, 45.6], size=64), [(W, 42.4)],
    keys=[{'at': 45.6, 'expr': 'happy', 'pose': 'down'}], props=[{'emoji': '📅', 'at': 45.6, 'x': 860, 'y': 1450, 'size': 170}])
add('S11', 47.61, 50.87, 'photo', 'smile', 'down', 0.5, None,
    cap([[['అదే నన్ను ', Wt], ['82 → 50 kg', G], [' కి', Wt]], [['తీసుకెళ్లింది! 💜', Wt]]], [47.79, 49.0], y=1560, size=78), [('sparkle_reveal.mp3', 49.0)],
    fx=['sparkles'], props=[{'emoji': '🏆', 'at': 49.0, 'x': 540, 'y': 1300, 'size': 200}])
e0 = M(50.87); rel = lambda x: round(M(x) - e0, 2); total = round(M(57.63) + 1.4, 2)
add('END', 50.87, 57.63, 'photo', 'smile', 'down', 0.5, None, None, [('sparkle_reveal.mp3', 55.58)], fx=['sparkles'],
    end={'lines': [
        {'at': rel(51.03), 'y': 740, 'size': 74, 'pop': True, 'parts': [['నీ ', Wt], ['non-scale win', G], [' ఏంటి? 👖', Wt]]},
        {'at': rel(52.51), 'y': 870, 'size': 62, 'parts': [['Comment లో ', Wt], ['"DAY 4"', G], [' type చెయ్యి 👇', Wt]]},
        {'at': rel(54.0), 'y': 990, 'size': 54, 'parts': [['🔁 Share చెయ్యి', G]]},
        {'at': rel(55.58), 'y': 1150, 'size': 72, 'pop': True, 'parts': [['Follow ', Wt], ['చెయ్యటం మర్చిపోకు', G]]},
        {'at': rel(56.6), 'y': 1265, 'size': 96, 'pop': True, 'parts': [['బిగిలు! 😎💜', Wt]]},
        {'at': rel(56.8), 'y': 1390, 'size': 46, 'parts': [['@the.unfiltered.evolution', Wt]]}]})
sh[-1]['t1'] = total
json.dump({'_about': "Reel 11 'Day 4': the creator's anime mirror-selfie image (assets/characters/day2_mirror_selfie.jpg, kept out of the repo) in the photo shots, and the code-drawn 'stripes' girl in the acting shots. Voice: audio/reel11_voice_tight.wav from 0.2 s. Cue times read from the original file's pauses and mapped to the tight file.",
           'meta': {'fps': 30, 'total_s': total, 'end_card_from_s': e0, 'voice': 'audio/reel11_voice_tight.wav', 'voice_offset_s': OFF, 'char': 'stripes'}, 'shots': sh},
          open(f'{R}/config/reel11_shots.json', 'w'), ensure_ascii=False, indent=1)
print(len(sh), 'shots, total', total, 's')
