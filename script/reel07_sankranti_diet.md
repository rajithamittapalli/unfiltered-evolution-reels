# Reel 07: "Sankranti కి diet లో ఉంటే" 😂 (funny, anime lady, creator's voice)

Output: `final/reel07_sankranti_diet.mp4`, 40 s, 1080×1920, −14 LUFS. No AI images and no credits: the lady and every scene are drawn in code. Best posted 11–12 January (Sankranti is 14 January).

## Voice script (as recorded)
[confident] Sankranti ki village ki veltunna. [proud] Diet box kuda pack chesa!
[excited] Ooriki vellagane... [gasps] Ammamma kitchen lo ariselu, sakinalu, bobbatlu, pootharekulu!
[mimicking a grandmother] "Enti ammaa, intha chikkipoyav? Ee ariselu thinu!"
[nervously] "Vaddu Ammamma, nenu diet lo unna..." [sighs] Ammamma vinaledu.
[mischievously] Okka ariselu matrame... [giggles] okkati... rendu... moodu...
[laughs] Evening terrace paina galipatalu egaresthunna... [excited] kani naa chethilo sakinalu!
[dramatically] Teliyakunda moodu rojulu... [shocked] moodu kilolu!
[pause] [softly] Kani ee sari nenu oka trick nerchukunna.
[confident] Okka sweet matrame, tinnaka pakka walk, mariyu chala neellu.
[excited] Festival kuda enjoy chesa, diet kuda save chesa!
[laughs] Sankranti ki diet break chese friend ni tag cheyyi! [cheerfully] Follow cheyyatam marchipoku bigilu!

## Scenes
Packing a diet box 🥗 → a village house with muggulu and clay pots; shock and a shake on the gasp; అరిసెలు, సకినాలు, బొబ్బట్లు, పూతరేకులు pop up on the table → Ammamma 👵🏽 slides in with a sweet → "వద్దు అమ్మమ్మ…", hiding her eyes; "అమ్మమ్మ వినలేదు" and a plate piles up → eating an అరిసె with a big 1… 2… 3… counter → kites over the terrace at sunset, munching సకినాలు → the scale swings 50 → 53 kg, shock and shake → shy "కానీ ఈ సారి…" → festival-trick checklist (one sweet, a walk after eating, lots of water) → joy with sparkles under the kites → end card: TAG, Share, "Follow చెయ్యటం మర్చిపోకు బిగిలు! 😎".

## Caption
```
Sankranti కి diet లో ఉంటే… 😂🪁

Bag లో diet box 🥗
ఊరికి వెళ్లగానే: అరిసెలు, సకినాలు, బొబ్బట్లు, పూతరేకులు 😍
అమ్మమ్మ: "ఏంటి అమ్మా, ఇంత చిక్కిపోయావ్? ఈ అరిసెలు తిను!" 👵🏽
"ఒక్కటే…" అన్నా, ఒక్కటి… రెండు… మూడు… 🙈
3 రోజుల్లో 3 కిలోలు 😱

ఈ సారి నా festival trick 💡
✅ ఒక్క sweet మాత్రమే
✅ తిన్నాక ఒక walk
✅ చాలా నీళ్లు
Festival కూడా enjoy, diet కూడా save! 💜

😂 Sankranti కి diet break చేసే friend ని TAG చెయ్యి
🔁 వాళ్లకి Share చెయ్యి
➕ Follow చెయ్యటం మర్చిపోకు బిగిలు 😎 @the.unfiltered.evolution

#sankranti #telugureels #telugucomedy #weightlossjourney #relatable
```
First comment: `నిజం చెప్పు, Sankranti కి నీ favourite పిండి వంట ఏంటి? అరిసెలా, సకినాలా? 👇`

## Rebuild
```
python3 scenes/reel07/tighten_voice.py
python3 scenes/reel07/build_config.py
node scenes/reel07/render.js renders/reel07_silent.mp4
python3 scenes/reel07/mix_audio.py renders/reel07_silent.mp4 final/reel07_sankranti_diet.mp4 audio/reel07_voice_tight.wav 0.2
```
