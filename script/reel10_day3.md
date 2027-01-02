# Reel 10: "Day 3" 🍫💧 (funny + real, the same girl and selfie as Day 2, creator's voice)

Output: `final/reel10_day3.mp4`, 45 s, 1080×1920, −14 LUFS. No credits. Photo shots use the creator's anime mirror-selfie image (`assets/characters/day2_mirror_selfie.jpg`, kept out of the repo); acting shots use the code-drawn `char: 'stripes'` girl. New prop: a water bottle (`item: 'bottle'` with `pose: 'snack'`) in `scenes/lady/lady.js`.

## Voice script (as recorded)
[excited] Day 3! Kaallu pain konchem thaggindi!
[proud] Ee roju alarm ki okkate snooze. [laughs] Progress!
[confident] Walk ki vellanu... [surprised] ee sari five minutes kaadu, ten minutes nadichanu!
[excited] Pakkana uncle ni kuda overtake chesanu! [giggles]
[pause] [dramatically] Kani evening ayyesariki... [gasps] fridge lo chocolate nannu chusthundi!
[whispering] "Okka piece thinte emi kaadu..." ani naa manasu cheppindi.
[mischievously] Fridge open chesanu... [pause] [confident] water bottle teesanu! [laughs]
[annoyed] Intlo andaru: "Enti, diet aa? Moodu rojulu kooda undavu!"
[sighs] Aa maata kuda motivation ayyindi.
[softly] Nijam cheppali ante... Day 3 ki body alavatu padathundi. Craving vasthundi, kani adi velipothundi.
[warmly] Okka chinna win kuda celebrate cheyyi. Ten minutes walk aina, okka "no" aina.
[proud] Chinna wins kalisthene 82 nunchi 50 ki vachanu!
[excited] Nee Day 3 win enti? Comment lo "DAY 3" ani type cheyyi!
[laughs] Follow cheyyatam marchipoku bigilu!

## Scenes
Her selfie with sparkles, "DAY 3! కాళ్ల pain కొంచెం తగ్గింది 😌" → 5:00 alarm, asleep, one snooze to 5:10, then she cheers "Progress! 😂" → the terrace: "10 minutes నడిచా! 💪" with 🔟 → the uncle 👴🏽 from Day 1 falls behind as she overtakes him 😎🏆 → 7:30 PM kitchen, a chocolate 🍫 in the fridge winks 😉 → "ఒక్క piece తింటే ఏమీ కాదు…" with 😈 → she pulls out a water bottle and drinks 💧 while the chocolate cries 😭 → Ammamma 👵🏽 "Diet ఆ?" 🤭, "మూడు రోజులు కూడా ఉండవు!" → fists: "ఆ మాట కూడా motivation అయ్యింది! 🔥" → "Day 3 కి body అలవాటు పడుతుంది… craving వెళ్లిపోతుంది 👋" → a win checklist: celebrate the win / 10 min walk / ఒక్క "NO" 🍫 → her selfie with 🏆 "చిన్న wins కలిస్తేనే… 82 → 50 kg! 💜" → end card: comment "DAY 3", Share, "Follow చెయ్యటం మర్చిపోకు బిగిలు! 😎".

## Caption
```
Day 3: నేను vs chocolate 🍫😂

ఒక్కటే snooze 😴 Progress!
5 కాదు, 10 minutes walk 💪 Uncle ని కూడా overtake చేశా 😎
Evening fridge లో chocolate నన్ను చూస్తోంది 👀🍫
Fridge open చేశా… water bottle తీశా! 💧😂
ఇంట్లో: "మూడు రోజులు కూడా ఉండవు!" 🙄 ఆ మాటే motivation 🔥

Day 3 కి body అలవాటు పడుతుంది. Craving వస్తుంది… కానీ వెళ్లిపోతుంది.
చిన్న win ని కూడా celebrate చెయ్యి 🎉
చిన్న wins కలిస్తేనే 82 నుంచి 50 కి వచ్చా 💜

👇 నీ Day 3 win ఏంటి? Comment లో "DAY 3" type చెయ్యి
🔁 Chocolate lover friend కి Share చెయ్యి
➕ Follow చెయ్యటం మర్చిపోకు బిగిలు 😎 @the.unfiltered.evolution

#day3 #telugureels #weightlossjourney #fitnessmotivation #cravings
```
First comment: `Day 1, Day 2 miss అయ్యావా? నా profile లో ఉన్నాయి 💜 నీ చిన్న win ఏదైనా "DAY 3" అని comment చెయ్యి 👇`

## Rebuild
```
python3 scenes/reel10/tighten_voice.py
python3 scenes/reel10/build_config.py
node scenes/reel10/render.js renders/reel10_silent.mp4
python3 scenes/reel10/mix_audio.py renders/reel10_silent.mp4 final/reel10_day3.mp4 audio/reel10_voice_tight.wav 0.2
```
The photo file is not in the repo: put the image at `assets/characters/day2_mirror_selfie.jpg` before rendering.
