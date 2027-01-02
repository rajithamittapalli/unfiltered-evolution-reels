# unfiltered-evolution-reels

Code-made 3D vertical reels (1080×1920, 30 fps) for the Instagram page **@the.unfiltered.evolution**: AI motivation, glow-up and Telugu stories.

| Reel | Status | Where |
|---|---|---|
| **01: Day 1 vs Day 365** (23 s, music only) | Shots 1–10 animated. The saree reveal (S11, S12) still needs AI images. | `script/day1_vs_365.*`, `config/reel01_motion.json`, `scenes/reel01/`, `renders/reel01_S01-S10_preview.mp4` |
| **02: Dance + Tech = My Fitness** (46.5 s, Telugu + English voiceover) | Script, voice, music, SFX, word timings, shot list and 3D scene done. Hero images pending. | `script/script.txt`, `audio/`, `config/SHOTS.md`, `config/reel02_*.json`, `scenes/reel02/` |
| **03: 82 → 50 kg, my real routine** (17.5 s, music bed for the creator's own voiceover) | Rendered from the existing stills: `final/reel03_music_bed.mp4`. | `script/reel03_real_routine.md`, `config/reel03_shots.json`, `scenes/reel03/` |

## Rules
- `config/STYLE.md`: camera, light, palette, caption and audio rules measured from two reference reels.
- `config/SHOTS.md`: Reel 02's shot list, timed to the spoken words and the 120 BPM beat.

## Run it
Needs Node 18+, Python 3, FFmpeg and Playwright Chromium.

Reel 03: `node scenes/reel03/render.js renders/reel03_silent.mp4`, then `python3 scenes/reel03/mix_audio.py renders/reel03_silent.mp4 final/reel03_music_bed.mp4 [voice.m4a] [offset_s]`.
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
