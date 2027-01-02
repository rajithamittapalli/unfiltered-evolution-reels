# Reel 12: "Day 5" 🍕🎉 (the weekend test, the same girl and selfie as Days 2–4, creator's voice)

Output: `final/reel12_day5.mp4`, 49 s, 1080×1920, −14 LUFS. No credits. Photo shots use the creator's anime mirror-selfie image (`assets/characters/day2_mirror_selfie.jpg`, kept out of the repo); acting shots use the code-drawn `char: 'stripes'` girl. New in the compositor: a `cafe` scene (pendant lamps, a checked tablecloth) and a pizza whose cheese stretches towards her (`pizza_at`).

## Voice script (as recorded)
[excited] Day 5! Weekend vachesindi!
[happy] Friends call chesaru: "Ee roju outing! Pizza, burger, ice cream!"
[nervous] [gulps] Naa diet... naa walk... naa Day 5!
[dramatically] Restaurant lo kurchunna... pizza cheese ila saagipothundi... [gasps]
[whispering] Friend: "Okka slice ey ga, nuvvu diet lo unnav ani evvariki teliyadu!" [giggles]
[confident] Nenu waiter ni pilichi: "Naaku grilled chicken, salad, oka fresh lime soda!"
[laughs] Friends andaru naa vaipu ila chusaru! [pause] "Nuvvu maaripoyav ra!"
[mischievously] Kani dessert time ki... [pause] okka spoon ice cream teesukunna! [laughs] Okka spoon maatrame!
[softly] Nijam cheppana? Diet ante friends ni vadileyadam kaadu.
[warmly] Bayataki vellu, enjoy cheyyi. Nee plate nuvve choose cheyyi.
[confident] Okka spoon tho em kaadu. Repu malli walk ki vellu, anthe.
[proud] Nenu kuda friends tho bayataki velthune 82 nunchi 50 ki vachanu!
[excited] Nee weekend plan enti? Comment lo "DAY 5" ani type cheyyi!
[laughs] Follow cheyyatam marchipoku bigilu!

## Scenes
Her selfie, "DAY 5! Weekend వచ్చేసింది!" → a purple FRIENDS 🎉 call, 🍕🍔🍦 pop up → shock and a shake: "నా diet… నా walk… నా Day 5! 😰" → the café: a pizza's cheese stretches up to her 🧀😳 → a friend 🙋🏽‍♀️ with a slice says "ఒక్కటే!": "ఎవరికీ తెలియదు! 🤭" → fists: "Waiter ని పిలిచి…", and 🍗🥗🍋 land on the table → friends 😲😲: "నువ్వు మారిపోయావ్ రా! 😎" → dessert: one ice cream 🍦 and a stamp, 1 SPOON ONLY! → "Diet అంటే friends ని వదిలేయడం కాదు 💜, enjoy చెయ్యి! 🎉" → a Weekend rules checklist: Plate నువ్వే choose 🍽️ / ఒక్క spoon తో ఏం కాదు 🥄 / రేపు మళ్లీ walk 🚶‍♀️ → her selfie with 🏆 "82 → 50 kg" → end card: comment "DAY 5", Share, "Follow చెయ్యటం మర్చిపోకు బిగిలు! 😎".

## Caption
```
Day 5: Weekend test 🍕🎉😂

Friends: "ఈ రోజు outing! Pizza 🍕 burger 🍔 ice cream 🍦!"
Pizza cheese ఇలా సాగిపోతోంది… 🧀😳
Friend: "ఒక్క slice ఏ గా, ఎవరికీ తెలియదు!" 🤭
నేను: "Grilled chicken 🍗 salad 🥗 lime soda 🍋!"
Friends: "నువ్వు మారిపోయావ్ రా!" 😎
Dessert కి… ఒక్క spoon ice cream మాత్రమే 🥄😂

Diet అంటే friends ని వదిలేయడం కాదు 💜
బయటికి వెళ్లు, enjoy చెయ్యి. నీ plate నువ్వే choose చెయ్యి.
ఒక్క spoon తో ఏం కాదు. రేపు మళ్లీ walk, అంతే 🚶‍♀️

👇 నీ weekend plan ఏంటి? Comment లో "DAY 5" type చెయ్యి
🔁 Pizza friend కి Share చెయ్యి 🍕
➕ Follow చెయ్యటం మర్చిపోకు బిగిలు 😎 @the.unfiltered.evolution

#day5 #telugureels #weightlossjourney #weekendvibes #fitnessmotivation
```
First comment: `Day 1 నుంచి 4 వరకు నా profile లో ఉన్నాయి 💜 నీ weekend plan "DAY 5" అని comment చెయ్యి 👇`

## Rebuild
```
python3 scenes/reel12/tighten_voice.py
python3 scenes/reel12/build_config.py
node scenes/reel12/render.js renders/reel12_silent.mp4
python3 scenes/reel12/mix_audio.py renders/reel12_silent.mp4 final/reel12_day5.mp4 audio/reel12_voice_tight.wav 0.2
```
The photo file is not in the repo: put the image at `assets/characters/day2_mirror_selfie.jpg` before rendering.
