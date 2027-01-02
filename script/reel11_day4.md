# Reel 11: "Day 4" ⚖️👖 (funny + real, the same girl and selfie as Days 2–3, creator's voice)

Output: `final/reel11_day4.mp4`, 45 s, 1080×1920, −14 LUFS. No credits. Photo shots use the creator's anime mirror-selfie image (`assets/characters/day2_mirror_selfie.jpg`, kept out of the repo); acting shots use the code-drawn `char: 'stripes'` girl. New in the compositor: the scale dial shows decimals (82.0 → 82.5), and a `cupboard` scene where the scale flies in and the doors slam.

## Voice script (as recorded)
[excited] Day 4! Ee roju weight chuddam ani scale ekkanu!
[nervous] Kallu moosukoni... [pause] [shocked] enti?! Half kilo perigindi!
[dramatically] Moodu rojulu walk, water, chocolate ki no... anni waste aa?! [cries]
[annoyed] Scale ni cupboard lo daachesanu! [laughs] Inka nuvvu naaku kanipinchaku!
[sad] Ika diet vadileddam anukunna. [sighs]
[surprised] Kani ready avthunte... [gasps] jeans konchem loose ayyindi!
[excited] Button easy ga pettesa! [giggles] Scale cheppaledu, kani jeans cheppindi!
[pause] [softly] Nijam cheppana? Start lo scale roju maaruthundi. Water, salt, sleep... anni valla.
[warmly] Scale okkate nee progress kaadu. Nee energy, nee sleep, nee clothes kuda chudu.
[confident] Nenu kuda modatlo roju scale chusi edchedanni. Tarvata vaaraniki okkasare chusa.
[proud] Ade nannu 82 nunchi 50 ki teesukellindi!
[excited] Nee non-scale win enti? Comment lo "DAY 4" ani type cheyyi!
[laughs] Follow cheyyatam marchipoku bigilu!

## Scenes
Her selfie, "DAY 4! ఈ రోజు scale ఎక్కా!" → on the scale with her eyes shut 🙈, the dial creeps 82.0 → 82.5, shock and shake: "Half kilo పెరిగింది! 😱" → crying in the rain: "అన్నీ waste ఆ?! 😭" → the scale flies into a cupboard, the doors slam 🚪: "ఇంక నువ్వు నాకు కనిపించకు! 😤" → sad: "ఇక diet వదిలేద్దాం అనుకున్నా" → at the mirror, jeans 👖 pop up: "కొంచెం loose అయ్యింది!" → she cheers with ✅ and sparkles: "Scale చెప్పలేదు… jeans చెప్పింది! 💜" → "మొదట్లో scale రోజూ మారుతుంది, Water 💧 salt 🧂 sleep 😴" → a Non-scale wins checklist: Energy ⚡ / Better sleep 😴 / Loose jeans 👖 → "నేను కూడా scale చూసి ఏడ్చేదాన్ని 🥲 / వారానికి ఒక్కసారే చూశా 📅" → her selfie with 🏆 "82 → 50 kg" → end card: comment "DAY 4", Share, "Follow చెయ్యటం మర్చిపోకు బిగిలు! 😎".

## Caption
```
Day 4: Scale vs Jeans ⚖️👖😂

కళ్లు మూసుకుని scale ఎక్కా 🙈… Half kilo పెరిగింది! 😱
3 రోజుల కష్టం అంతా waste ఆ?! 😭
Scale ని cupboard లో దాచేశా 🚪😤
కానీ jeans కొంచెం loose అయ్యింది! Button easy గా పెట్టేశా ✅

మొదట్లో scale రోజూ మారుతుంది. Water 💧 salt 🧂 sleep 😴 అన్నీ వల్ల.
Scale ఒక్కటే progress కాదు. Energy ⚡ sleep 😴 clothes 👖 కూడా చూడు.
నేను కూడా మొదట్లో scale చూసి ఏడ్చేదాన్ని. తర్వాత వారానికి ఒక్కసారే చూశా 📅
అదే నన్ను 82 నుంచి 50 కి తీసుకెళ్లింది 💜

👇 నీ non-scale win ఏంటి? Comment లో "DAY 4" type చెయ్యి
🔁 Scale కి భయపడే friend కి Share చెయ్యి
➕ Follow చెయ్యటం మర్చిపోకు బిగిలు 😎 @the.unfiltered.evolution

#day4 #telugureels #weightlossjourney #nonscalevictory #fitnessmotivation
```
First comment: `Day 1, 2, 3 నా profile లో ఉన్నాయి 💜 నీ non-scale win (jeans, energy, sleep…) "DAY 4" అని comment చెయ్యి 👇`

## Rebuild
```
python3 scenes/reel11/tighten_voice.py
python3 scenes/reel11/build_config.py
node scenes/reel11/render.js renders/reel11_silent.mp4
python3 scenes/reel11/mix_audio.py renders/reel11_silent.mp4 final/reel11_day4.mp4 audio/reel11_voice_tight.wav 0.2
```
The photo file is not in the repo: put the image at `assets/characters/day2_mirror_selfie.jpg` before rendering.
