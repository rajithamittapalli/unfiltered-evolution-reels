# Reel 05: "Monday నుంచి diet" 😂 (relatable comedy → honest turn)
**Page:** @the.unfiltered.evolution · **Format:** 1080×1920, 30 fps · **Length:** 20.5 s, music only · **File:** `final/reel05_monday_diet.mp4`
**Why:** the most-shared post so far (13 shares) was a relatable, funny one. This reel asks people to tag and share the friend who always says "Monday nunchi diet".

| Time (s) | Still | Badge | On-screen text |
|---|---|---|---|
| 0.0–2.9 | S01 mirror | Sunday night | ‘రేపు **Monday** నుంచి diet!’ 😤 |
| 2.9–4.9 | S03 alarm | Monday 5:30 AM | Snooze… 😴 |
| 4.9–6.9 | S05 phone at night | Monday night | **Biryani** order 📱🍗 |
| 6.9–8.9 | S02 tears | Tuesday | ‘నాకు weight **తగ్గదు**’ 😭 |
| 8.9–11.9 | S07 calendar | | నేను కూడా ఇలానే 🙈 / **Monday కోసం wait ఆపేశా** |
| 11.9–13.9 | S04 terrace walk | Day 1 = ఈ రోజే | **10 min** walk చాలు 🚶‍♀️ |
| 13.9–15.9 | S10 cheer | | 82 → **50 kg** 💜 |
| 15.9–20.5 | End card | | ‘Monday నుంచి diet’ అనే friend ని **TAG** చెయ్యి 😂 · 🔁 Share చెయ్యి · Follow చెయ్యి 💜 · @the.unfiltered.evolution |

## Voiceover script (optional)
```
Sunday night: repu Monday nunchi diet!
Monday podduna: snooze.
Monday night: biryani order.
Tuesday: naaku weight thaggadu.
Nenu kuda ilaane undedanni... Monday kosam wait cheyyadam aapesa.
Day 1 ante ee roje. Padi nimishala walk chalu.
82 nunchi 50 kilolu.
Monday nunchi diet ane friend ni tag cheyyi! Follow cheyyadam marchipoku!
```

## Caption
```
Monday నుంచి diet… ప్రతి వారం 😂🍗

Sunday night: "రేపు నుంచి strict diet!"
Monday: snooze, biryani, repeat 😴

నేను కూడా ఇలానే ఉండేదాన్ని. Monday కోసం wait చేయడం ఆపేసిన రోజే నా Day 1. 10 min walk తో మొదలుపెట్టా, ఇప్పుడు 82 → 50 kg 💜

😂 "Monday నుంచి diet" అనే friend ని TAG చెయ్యి
🔁 వాళ్లకి Share చెయ్యి
➕ ఇలాంటి real transformation videos కోసం Follow @the.unfiltered.evolution

#telugureels #telugucomedy #weightlossjourney #fitnessmotivation #relatable
```

## First comment
```
నిజం చెప్పు, నువ్వు ఎన్ని Mondays "diet start" అన్నావు? 😂👇
```

## Post
- Suggested slot: **Wed 6 Jan 2027, 7:30 PM IST** (Reel 04 is on Tue 5 Jan).
- Cover: the "Sunday night" hook frame. Turn on **AI info**.
- Music only: you can add the voiceover or a trending sound in the Instagram editor, or send a voice file to be mixed in.
- Rebuild: `node scenes/reel05/render.js renders/reel05_silent.mp4`, then `python3 scenes/reel05/mix_audio.py renders/reel05_silent.mp4 final/reel05_monday_diet.mp4 [voice.mp3] [offset_s]`.

## Lady version (the one to post): `final/reel05_monday_diet_lady.mp4`
The same story, text, timing and caption, drawn with a new code-made 2D anime lady (`scenes/lady/lady.js`, no AI images, no credits): long braid, jasmine, bindi, mint kurti. She blinks, breathes and sways, and her expression changes per scene:
determined with fists (Sunday night, bedroom with mirror and lamp) → sleepy with zZz and a ringing 5:30 alarm → happy with a glowing biryani order on her phone, floating 😋🍗🤤 → crying with moving tears by a rainy window → shy 🙈 at a calendar of crossed-out Mondays, then determined → walking with a bob on a sunrise terrace → slimmer, arms up in joy with sparkles.
Rebuild: `node scenes/reel05/render_lady.js renders/reel05_lady_silent.mp4`, then `python3 scenes/reel05/mix_audio.py renders/reel05_lady_silent.mp4 final/reel05_monday_diet_lady.mp4`.

## Funny cut with voice (the one to post now): `final/reel05_monday_diet_funny.mp4`
48 s. The creator's ElevenLabs voiceover (`audio/reel05_voice.mp3`, 55 s) with pauses tightened and 1.18× tempo (`audio/reel05_voice_tight.wav`, 46.4 s), from 0.2 s. The anime lady acts out every line; each caption line appears on its spoken phrase (from the pauses). Config: `config/reel05_funny.json`.
Scenes: Sunday night fists 😤 → 11:59 PM biryani at the open fridge, eating → 5:30 alarm snooze 😴 → office samosa → peeking at a sunny sky for "rain", CANCEL stamp → biryani order on the phone → shocked on the weighing scale (82 → 83 kg, +1) → dramatic crying → Amma's ladle piling on rice → shy 🙈 at a calendar of crossed-out Mondays → "wait ఆపేశా" → Day 1 walk on the terrace → slimmer joy, 82 → 50 kg → end card: TAG, Share, "Follow చెయ్యటం మర్చిపోకు బిగిలు! 😎".
Caption: the Reel 05 caption above, ending with "Follow చెయ్యటం మర్చిపోకు బిగిలు 😎".
Rebuild: `node scenes/reel05/render_funny.js renders/reel05_funny_silent.mp4`, then `python3 scenes/reel05/mix_funny.py renders/reel05_funny_silent.mp4 final/reel05_monday_diet_funny.mp4 audio/reel05_voice_tight.wav 0.2`.
