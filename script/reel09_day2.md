# Reel 09: "Day 2" 😫🔥 (funny + real, the creator's image + a matching drawn girl, creator's voice)

Output: `final/reel09_day2.mp4`, 43 s, 1080×1920, −14 LUFS. No credits. Photo shots use the creator's anime mirror-selfie image (`assets/characters/day2_mirror_selfie.jpg`, kept out of the repo by .gitignore); acting shots use the code-drawn `char: 'stripes'` girl (the same wavy hair, hoops and striped cardigan). Sheet: `renders/stripes_character_sheet.jpg`.

## Voice script (as recorded)
[excited] Day 2! Ninna Day 1 complete chesa!
[confident] Ee roju inka strong ga start chestha...
[pause] [shocked] Kani bed nunchi lechagane... [groans] kaallu full pain!
[laughs] Stairs digali ante, baby la okko step!
[tired] Mirror mundu selfie teesa... [confused] ninna photo, ee roju photo... same to same!
[sad] Motivation ekkada poyindo teliyadu. [sighs]
[mischievously] Friend call chesi: "ee roju skip chey, repu cheddam." [giggles] Chala tempting ga undi!
[pause] [softly] Kani oka nijam cheppana?
[warmly] Day 1 easy. Andaru start chestharu. Day 2 ne asalu test.
[confident] Pain ante body maaruthundi ani ardham. Slow ga aina, chinna walk aina, chesthe chalu.
[proud] Nenu Day 2 ki vellanu kabatte, ee roju Day 365 chusanu!
[excited] Nuvvu Day 2 ki vachava? Comment lo "DAY 2" ani type cheyyi!
[laughs] Follow cheyyatam marchipoku bigilu!

## Scenes
Her selfie with a slow zoom and sparkles, "DAY 2! నిన్న Day 1 complete" → drawn girl, fists: "ఇంకా strong గా" → 7:00 AM, shock, a shake on the groan, crying "కాళ్లు full pain 😫" with 💥 → wobbling down the stairs "baby లా ఒక్కో step 👶" → her selfie with a camera flash → two polaroids of the selfie, "నిన్న / ఈ రోజు", stamp SAME TO SAME! 😂 → sad in the rain → a green FRIEND call on her phone, "skip చెయ్, రేపు చేద్దాం", "tempting 😏" → "ఒక నిజం చెప్పనా? 🤫" → Day 1 = easy / అందరూ start / Day 2 = అసలు test → "Pain అంటే body మారుతోంది… చాలు!" → her selfie with a DAY 2 → 365 counter → end card: comment "DAY 2", Share, "Follow చెయ్యటం మర్చిపోకు బిగిలు! 😎".

## Caption
```
Day 2 అసలు test 😫🔥

Bed నుంచి లేవగానే కాళ్లు full pain 😫
Stairs దిగాలంటే baby లా ఒక్కో step 👶
Mirror selfie: నిన్న vs ఈ రోజు… same to same! 😂
Friend: "ఈ రోజు skip చెయ్, రేపు చేద్దాం" 📞😏

Day 1 easy. అందరూ start చేస్తారు.
Day 2 నే అసలు test 💪
Pain అంటే body మారుతోంది. Slow గా అయినా, చిన్న walk అయినా… చాలు!
నేను Day 2 కి వెళ్లా కాబట్టే ఈ రోజు Day 365 చూశా 💜

👇 నువ్వు Day 2 కి వచ్చావా? Comment లో "DAY 2" type చెయ్యి
🔁 Skip చేద్దాం అనే friend కి Share చెయ్యి
➕ Follow చెయ్యటం మర్చిపోకు బిగిలు 😎 @the.unfiltered.evolution

#day2 #telugureels #weightlossjourney #fitnessmotivation #consistency
```
First comment: `Day 1 post miss అయ్యావా? నా profile లో ఉంది 💜 "DAY 2" అని comment చెయ్యి, నేను cheer చేస్తా 👇`

## Rebuild
```
python3 scenes/reel09/tighten_voice.py
python3 scenes/reel09/build_config.py
node scenes/reel09/render.js renders/reel09_silent.mp4
python3 scenes/reel09/mix_audio.py renders/reel09_silent.mp4 final/reel09_day2.mp4 audio/reel09_voice_tight.wav 0.2
```
The photo file is not in the repo: put the image at `assets/characters/day2_mirror_selfie.jpg` before rendering.
