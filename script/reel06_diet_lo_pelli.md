# Reel 06: "Diet లో ఉన్నప్పుడు పెళ్లికి వెళ్తే" 😂 (funny, anime lady, creator's voice)

Output: `final/reel06_diet_lo_pelli.mp4`, 40 s, 1080×1920, −14 LUFS. No AI images and no credits: the lady and every scene are drawn in code.

## Voice script (as recorded)
[confident] Diet lo unnanu. [proud] Chala strong ga unnanu.
[pause] [dramatically] Appude... pelli invitation vachindi. [gasps]
[cheerfully] Pelli ki entry: [confident] "nenu just salad matrame thinta."
[excited] Buffet chusanu: biryani, pulihora, bobbatlu, gulab jamun... [sighs happily]
[mischievously] "Just taste chesthunna anthe." [giggles]
[pause] Five minutes tarvatha... [laughs] plate full, mountain la!
[mimicking an aunty] "Enti intha chikkipoyav? Inka thinu!"
[mimicking another aunty] "Nee pelli eppudu?" [shocked] Adi inka pedda shock!
[tired] [sighs] Intiki vachaka: diet repati nunchi.
[softly] Kani nijam cheppali ante... [warmly] nenu nerchukunna trick okate.
[confident] Chinna plate, okka sweet, mundu oka glass neellu.
[excited] Function kuda enjoy chesa, diet kuda save chesa!
[laughs] Pelli lo diet break chese friend ni tag cheyyi! [cheerfully] Follow cheyyatam marchipoku bigilu!

## Scenes
Diet mode ON, fists 😤 → a glowing red wedding card pops in, shocked face and a screen shake on the gasp → marigold wedding hall, "just salad" → the buffet: biryani, పులిహోర, బొబ్బట్లు and gulab jamun pop up one by one, steaming → munching a chicken leg, "just taste" → her plate grows into a mountain of food → Aunty 1 👵🏽 "ఇంకా తిను!" → Aunty 2 🧓🏽 "నీ పెళ్లి ఎప్పుడు?", shock and shake → food coma on the sofa at 11 PM → shy "నిజం చెప్పాలంటే" → the wedding-trick checklist ticks (small plate, one sweet, a glass of water first) → slimmer joy with sparkles → end card: TAG, Share, "Follow చెయ్యటం మర్చిపోకు బిగిలు! 😎".

## Caption
```
Diet లో ఉన్నప్పుడు పెళ్లికి వెళ్తే… 😂🍛

Entry: "నేను just salad మాత్రమే తింటా" 🥗
Buffet చూశాక: biryani, పులిహోర, బొబ్బట్లు, gulab jamun… "just taste చేస్తున్నా అంతే" 😋
5 minutes తర్వాత: plate full, mountain లా 🏔️
Aunty: "ఎంటి ఇంత చిక్కిపోయావ్? ఇంకా తిను!"
ఇంకో aunty: "నీ పెళ్లి ఎప్పుడు?" 😳

నేను నేర్చుకున్న trick ఒకటే 💡
✅ చిన్న plate
✅ ఒక్క sweet
✅ ముందు ఒక glass నీళ్లు
Function కూడా enjoy చేశా, diet కూడా save చేశా! 💜

😂 పెళ్లిలో diet break చేసే friend ని TAG చెయ్యి
🔁 వాళ్లకి Share చెయ్యి
➕ Follow చెయ్యటం మర్చిపోకు బిగిలు 😎 @the.unfiltered.evolution

#telugureels #telugucomedy #teluguwedding #weightlossjourney #relatable
```
First comment: `నిజం చెప్పు, పెళ్లి buffet లో నీ first target ఏంటి? 🍗🍬🍛 👇`

## Rebuild
```
python3 scenes/reel06/tighten_voice.py      # pauses → 0.2 s, 1.15× → audio/reel06_voice_tight.wav + config/reel06_voice_map.json
python3 scenes/reel06/build_config.py       # cue times (read from the original file's pauses) → config/reel06_shots.json
node scenes/reel06/render.js renders/reel06_silent.mp4
python3 scenes/reel06/mix_audio.py renders/reel06_silent.mp4 final/reel06_diet_lo_pelli.mp4 audio/reel06_voice_tight.wav 0.2
```
