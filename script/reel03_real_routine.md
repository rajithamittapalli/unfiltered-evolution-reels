# Reel 03: "82 → 50 kg, my real routine" (approved 2 Jan 2027)
**Page:** @the.unfiltered.evolution · **Format:** 1080×1920, 30 fps · **Length:** 28 s (22 s story + 6 s end card), timed to the voiceover
**Built like:** Reel 02's 15 s cut (the best performer: 1,172 views in its first day). Short, one hook in the first second, a text panel, a follow end card.
**Look:** the same girl, from the existing stills in `assets/stills/` (no credits).
**Voice:** the user records the voiceover. **Facts:** only the user's real routine, as stated in the 30 Dec resolution reel.

---

## Shot list and voiceover
| # | Time (s) | Still | On-screen text | Voiceover (Telugu) | Read it like this |
|---|---|---|---|---|---|
| 1 HOOK | 0.0–2.0 | S01_hook_mirror | **82 kg → 50 kg 😳** / ఒక్క సంవత్సరంలో | ఒక్క సంవత్సరంలో 32 కిలోలు తగ్గాను. | Okka samvatsaram lo 32 kilolu thagganu. |
| 2 | 2.0–4.5 | S02_tears_closeup | **2XL size 😔** | 2XL size లో ఉన్నప్పుడు, mirror చూడాలంటేనే భయం వేసేది. | 2XL size lo unnappudu, mirror chudalante ne bhayam vesedi. |
| 3 | 4.5–8.5 | S07_calendar_insert + list panel (items pop in one by one) | **రోజుకి ఒక్క meal** 🍗 Protein 100 g · 🍚 Rice / chapati 100 g · 🥣 పెరుగు 1 cup · 🥗 Salad 1 cup · 💧 నీళ్లు | రోజుకి ఒక్కటే meal: protein, కొంచెం rice, పెరుగు, salad, ఇంకా చాలా నీళ్లు. | Rojuki okkate meal: protein, konchem rice, perugu, salad, inka chala neellu. |
| 4 | 8.5–10.5 | S04_terrace_walk_lowangle | **Treadmill + dumbbells 🏋️‍♀️** | Treadmill, dumbbells, strength training. | Treadmill, dumbbells, strength training. |
| 5 | 10.5–12.0 | S08_measuring_tape | **No shortcuts** | Shortcuts లేవు, consistency ఒక్కటే. | Shortcuts levu, consistency okkate. |
| 6 REVEAL | 12.0–14.5 | S09_mirror_side_check → S10_cheer_sparkles (sparkles) | **50 kg · size M 💜** | ఇప్పుడు 50 కిలోలు, size medium. | Ippudu 50 kilolu, size medium. |
| END | 14.5–17.5 | Last frame, dimmed | @the.unfiltered.evolution / **Follow చెయ్యి** / "PLAN" అని comment చెయ్యి | Full plan కావాలంటే, "PLAN" అని comment చెయ్యి. Follow చెయ్యడం మర్చిపోకు! | Full plan kavalante, "PLAN" ani comment cheyyi. Follow cheyyadam marchipoku! |

Recording tips: one take per line, about 2 words a second, phone 15 cm from your mouth, quiet room. Smile on the last line.

## Caption (paste as is)
```
82 kg → 50 kg. ఒక్క సంవత్సరం. రోజుకి ఒక్క meal. 🦋

Aug 2024: 82 kg, 2XL
Aug 2025: 50 kg, size M

నా plate: 🍗 protein 100 g · 🍚 rice/chapati 100 g · 🥣 పెరుగు · 🥗 salad · 💧 చాలా నీళ్లు
Workout: treadmill + dumbbells + strength training

ఇది నా personal routine, medical advice కాదు.

❤️ నీకు motivation వచ్చిందంటే Like చెయ్యి
🔁 Diet start చేద్దాం అనుకునే friend కి Share చెయ్యి
💬 "PLAN" అని Comment చెయ్యి, full plan DM లో పంపిస్తా
➕ ఇలాంటి real transformation videos కోసం Follow @the.unfiltered.evolution

#weightlossjourney #transformation #telugureels #fitnessmotivation #82to50kg
```

## First comment (post it yourself right after the reel goes live)
```
నువ్వు ఇప్పుడు ఏ Day లో ఉన్నావు? Day 1 అయినా సరే, comment చెయ్యి, నేను cheer చేస్తా 💜
```

## Cover
The hook frame at 0.5 s: "82 kg → 50 kg 😳".

## As built
- `final/reel03_with_voice.mp4`: 28 s, the creator's ElevenLabs voiceover (`audio/reel03_voice.mp3`, starting at 0.2 s) with ducked music and SFX, -14 LUFS.
- The voice runs 26.6 s, so the reel was retimed to it. Line starts come from the pauses in the voice file. Each line has a still whose expression matches: sad mirror (hook), tears (2XL), night phone (mirror fear), calendar + meal list, terrace walk (workout), alarm (no shortcuts), measuring tape (consistency), mirror smile and cheer (50 kg), then the end card ("PLAN" first, then Follow, in the order she says them).
- No spoken-word subtitles. The on-screen text and the meal list carry the message with the sound off.
- Rebuild: `node scenes/reel03/render.js renders/reel03_silent.mp4`, then `python3 scenes/reel03/mix_audio.py renders/reel03_silent.mp4 final/reel03_with_voice.mp4 audio/reel03_voice.mp3 0.2`.
