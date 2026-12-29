# SHOTS.md: Reel 02, "Dance + Tech = My Fitness"

@theunfilteredevolution · Telugu + English · **46.5 s** · 1080×1920 · 30 fps
Machine-readable version: `config/reel02_shots.json`. Scene: `scenes/reel02/scene.html`. Stills: `node scenes/reel02/render_checks.js`.

## Audio (all made with ElevenLabs)
| File | What | Notes |
|---|---|---|
| `audio/voice.mp3` | Voiceover, cloned voice **"rajitha"**, eleven_v4 | 42.55 s. The raw take (`audio/voice_raw_tts.mp3`, 38.3 s) plus a 1.0 s intro and breathing gaps after each paragraph (0.6 / 0.6 / 0.6 / 0.6 / 0.8 s). Normalised to −16 LUFS. |
| `audio/word_timings.json` | 85 words with exact start and end times | Taken from ElevenLabs' own TTS alignment (exact, not guessed by a transcriber), shifted for the added gaps. Built by `scenes/reel02/build_voice.py`. |
| `audio/bgm.mp3` | Instrumental Indian-pop dance bed | 46.0 s, **120 BPM**, first beat at 0.441 s (`audio/bgm_timing.json`). It fades from about 40 s. Duck it about 12 dB under the voice in the final mix, to a total of −14 LUFS and −1 dBTP. |
| `audio/sfx/` | `whoosh`, `chime_smartwatch`, `heartbeat_beeps`, `sparkle_reveal` | 0.6–1.5 s each. Peak 6 dB under the music. |

## Look (from STYLE.md, applied in code)
- **Room:**
  - PBR hardwood floor (diffuse + bump + roughness maps).
  - Plaster walls (bump), window glow, a brass floor lamp (practical light), a sofa, a plant, a shelf and wall art.
  - A lavender yoga mat `#A46E94`, plus rose and gold cushions.
- **Lighting:**
  - Poly Haven HDRIs for image-based light: `venice_sunset` (warm) and `quarry_01` (cool, Day 1).
  - Key `#FFC58F` from 45° to the side and 30° up, fill `#DDE6FF` at 0.36× the key, rim `#FFB46B` at 0.7×, hemisphere fill 0.3.
  - Soft PCF shadows (2048 px shadow map), ACES tone mapping.
- **Lens:** depth of field via BokehPass (aperture 0.0025, ≈ f/2–2.8), 3–5 % push-in on every shot, and one slow 4°/s orbit (S15b).
- **Tech layer:**
  - Holographic panels for the hook badge, steps, heart rate, the 20-min timer, the 82 → 50 kg chart, diet and the day streak. They pop in with easeOutBack and are drawn sharp on top of the blurred 3D image.
  - A phone on a tripod playing a dance-workout video ("my coach").
  - A smartwatch on her left wrist.
- **Text:**
  - Hook or key line at y = 360 (72 or 66 px).
  - The spoken-line subtitle at y = 1330 (54 px), with the word being spoken in gold `#CEA56D`.
  - Poppins 800 for English, Baloo Tammudu 2 800 for Telugu. White fill, 6 px `#150F10` stroke.
- **Brightness (measured on the checks):** story shots at Y ≈ 131–135, Day 1 at 94. STYLE.md's targets are 95–130 for story shots and 85–100 for low moments.

## Shot list (cuts snapped to the 120 BPM beat grid)
| # | Time (s) | Spoken line | Shot / camera | Mood | On screen | SFX |
|---|---|---|---|---|---|---|
| S01 | 0.00–2.94 | జిమ్‌కి వెళ్లకుండా 32 కిలోలు… | Medium-wide, fov 40, samba dance | morning | Hook "జిమ్ లేకుండా **−32 kg**", badge −32 kg at 2.36 | chime 2.36 |
| S02 | 2.94–4.94 | …తగ్గాను. ఎలా? | Close-up, fov 30 | morning | (subtitle) | |
| S03 | 4.94–6.94 | Dance… plus tech. | Medium-wide, fov 42 | morning | "Dance **+ Tech**", steps and heart panels fly in on "tech" | whoosh 5.80 |
| S04 | 6.94–9.44 | Day 1 లో, 5 నిమిషాలు కూడా… | Medium-wide, breathless pose | day1 (dim, cool) | Label "Day 1" (y 1180) | |
| **S05** | 9.44–12.44 | …చేయలేకపోయాను. ఊపిరి ఆడలేదు. | 3/4 close-up, fov 31 | day1 | "**Day 1** / 5 నిమిషాలు కూడా కష్టం", heart rate **172** (rose) | heartbeat 11.10 |
| ↘ | 12.44 | (turning point) | 12-frame dip to dark | | | |
| S06 | 12.44–15.44 | అప్పుడు నా phone నే నా coach అయింది. | Insert: phone on a tripod | morning | "నా phone = **నా coach**" | |
| S07 | 15.44–17.44 | Free dance workout videos, | Medium, dancing to the phone | morning | | |
| S08 | 17.44–18.94 | ఒక step counter app, | Insert: steps count 0 → 2,480 | morning | steps panel | whoosh 17.30 |
| S09 | 18.94–20.44 | ఇంకా ఒక చిన్న smartwatch. | Insert: watch on her wrist, fov 28 | morning | | chime 19.10 |
| S10 | 20.44–22.44 | రోజుకి 20 నిమిషాలు. | Medium | bright | "రోజుకి **20 నిమిషాలు**", 20:00 timer | |
| S11 | 22.44–24.44 | Telugu songs, full energy. | **Low angle** (cam 0.4 m), fov 44 | bright | | whoosh 22.30 |
| **S12** | 24.44–26.44 | Watch నా heart rate చూపిస్తుంది, | Medium | bright | "Watch = **heart rate**", heart **128**, steps 4,860 | heartbeat 24.30 |
| S13 | 26.44–28.44 | app నా progress track చేస్తుంది. | Medium | bright | Progress chart 82 kg → ~60 kg | |
| S14 | 28.44–30.94 | No strict diet. | Medium-wide | morning | "No **strict diet**" | |
| S15 | 30.94–32.94 | ఇంటి భోజనం, sugar తక్కువ, నీళ్లు ఎక్కువ. | Insert: thali and water bottle | morning | Diet panel ✓ ↓ ↑ | |
| S15b | 32.94–35.94 | Consistency నే నా superpower. | Medium, 4°/s orbit | golden | "Consistency = / **superpower**", streak calendar | |
| **S16** | 35.94–38.94 | Data అబద్ధం చెప్పదు. | Medium, proud pose, gold sparkles | **payoff** | "Data **అబద్ధం చెప్పదు**", chart lands on **50 kg**, badge **82 → 50 kg** | sparkle 35.94 (downbeat) |
| S17 | 38.94–42.94 | నువ్వు కూడా ఈ రోజే మొదలుపెట్టు. Comment లో "DANCE"… పంపిస్తా! | Close-up, fov 31 | payoff | 'Comment **"DANCE"**' | |
| END | 42.94–46.50 | (music tail) | Dimmed frame | | `@theunfilteredevolution`, Comment "DANCE" | |

**Bold** rows are the 4 storyboard checks in `renders/checks/`.

## Deliberate differences from STYLE.md
STYLE.md was written for 15–25 s music-only reels. This reel follows your brief instead:
- **Length:** 46.5 s instead of 15–25 s, with a voiceover and subtitles (STYLE.md had none).
- **Shot length:** 2.4 s on average instead of 1.5–2.2 s, because the shots follow the spoken lines.
- **Payoff:** lands at 84 % of the story instead of 70–80 %, because the line "Data doesn't lie" falls there.
- **Hero:** a stylised 3D dancer (Michelle), not the Pixar-style AI hero from Reel 01.

## Asset sources and licences (see the open items)
- **HDRIs:** Poly Haven (CC0), downloaded from the three.js repository.
- **Hardwood textures:** from the three.js examples.
- **Michelle and Xbot:** Mixamo characters shipped with the three.js examples. Under Adobe's Mixamo terms they can be used in rendered videos, including commercial ones, but not redistributed as model files.
- Xbot's idle, agree and sad clips are retargeted onto Michelle in code.
