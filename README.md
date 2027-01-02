# unfiltered-evolution-reels

Code-made 3D vertical reels (1080×1920, 30 fps) for the Instagram page **@the.unfiltered.evolution**: AI motivation, glow-up and Telugu stories.

| Reel | Status | Where |
|---|---|---|
| **01: Day 1 vs Day 365** (23 s, music only) | Shots 1–10 animated. The saree reveal (S11, S12) still needs AI images. | `script/day1_vs_365.*`, `config/reel01_motion.json`, `scenes/reel01/`, `renders/reel01_S01-S10_preview.mp4` |
| **02: Dance + Tech = My Fitness** (46.5 s, Telugu + English voiceover) | Script, voice, music, SFX, word timings, shot list and 3D scene done. Hero images pending. | `script/script.txt`, `audio/`, `config/SHOTS.md`, `config/reel02_*.json`, `scenes/reel02/` |
| **03: 82 → 50 kg, my real routine** (28 s, ElevenLabs voiceover) | Done: `final/reel03_with_voice.mp4`. | `script/reel03_real_routine.md`, `config/reel03_shots.json`, `scenes/reel03/` |
| **04: 30 days challenge** (35 s, ElevenLabs voiceover) | Done: `final/reel04_30day_challenge.mp4`. | `script/reel04_30day_challenge.md`, `config/reel04_shots.json`, `scenes/reel04/` |
| **05: Monday నుంచి diet** (20.5 s, music only) | Done: `final/reel05_monday_diet_funny.mp4` (48 s, voiceover, code-drawn anime lady), plus a 20 s music-only lady cut and a stills cut. | `script/reel05_monday_diet.md`, `config/reel05_*.json`, `scenes/reel05/`, `scenes/lady/` |
| **06: Diet లో పెళ్లి** (40 s, voiceover, anime lady) | Done: `final/reel06_diet_lo_pelli.mp4`. | `script/reel06_diet_lo_pelli.md`, `config/reel06_*.json`, `scenes/reel06/`, `scenes/lady/` |
| **07: Sankranti కి diet** (40 s, voiceover, anime lady) | Done: `final/reel07_sankranti_diet.mp4`. Post 11–12 Jan. | `script/reel07_sankranti_diet.md`, `config/reel07_*.json`, `scenes/reel07/`, `scenes/lady/` |
| **08: Day 1** (49 s, voiceover, second anime girl) | Done: `final/reel08_day1.mp4`. | `script/reel08_day1.md`, `config/reel08_*.json`, `scenes/reel08/`, `scenes/lady/` |
| **09: Day 2** (43 s, voiceover, creator image + drawn girl) | Done: `final/reel09_day2.mp4`. | `script/reel09_day2.md`, `config/reel09_*.json`, `scenes/reel09/`, `scenes/lady/` |
| **10: Day 3** (45 s, voiceover, creator image + drawn girl) | Done: `final/reel10_day3.mp4`. | `script/reel10_day3.md`, `config/reel10_*.json`, `scenes/reel10/`, `scenes/lady/` |
| **11: Day 4** (45 s, voiceover, creator image + drawn girl) | Done: `final/reel11_day4.mp4`. | `script/reel11_day4.md`, `config/reel11_*.json`, `scenes/reel11/` |
| **12: Day 5** (49 s, voiceover, creator image + drawn girl) | Done: `final/reel12_day5.mp4`. | `script/reel12_day5.md`, `config/reel12_*.json`, `scenes/reel12/` |

## Rules
- `config/STYLE.md`: camera, light, palette, caption and audio rules measured from two reference reels.
- `config/SHOTS.md`: Reel 02's shot list, timed to the spoken words and the 120 BPM beat.

## Run it
Needs Node 18+, Python 3, FFmpeg and Playwright Chromium.

Reel 03: `node scenes/reel03/render.js renders/reel03_silent.mp4`, then `python3 scenes/reel03/mix_audio.py renders/reel03_silent.mp4 final/reel03_with_voice.mp4 audio/reel03_voice.mp3 0.2`.
```bash
npm install
scripts/fetch_assets.sh                     # free 3D assets, not stored in the repo
node scenes/reel01/render.js renders/reel01_preview.mp4 --from 0 --to 432
node scenes/reel02/render_checks.js         # 4 full-resolution storyboard stills -> renders/checks/
```

## Not in this repo
- The reference reels belong to other creators and were used for study only.
- The raw voice sample is kept private.
- Third-party 3D model files are re-downloaded with `scripts/fetch_assets.sh`. The Mixamo characters may be used in renders but not redistributed.
- Voice, music, SFX and hero images were made with ElevenLabs, from the creator's own account and cloned voice.
