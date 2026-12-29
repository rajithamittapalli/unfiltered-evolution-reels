# STYLE.md: visual rules for @theunfilteredevolution 3D reels

**Source:** `references/video1.mp4` (3D weight-loss glow-up, 24.3 s) and `references/video2.mp4` (3D grandma twist story, 16.4 s).
**Evidence:** the `renders/contact_sheets/*.jpg` contact sheets, `audio/reference/music_timing.json` and `audio/reference/*_transcript.json`.
Values tagged **[measured]** came from FFmpeg or audio analysis. Values tagged **[rule]** are targets I derived from the references for our renders.

---

## 0. Output format
- 1080 × 1920 px, 9:16, **30 fps**, H.264 (`libx264`, `-crf 18`, `yuv420p`), AAC 192 kbps, 44.1 kHz. [rule]
- Length **15–25 s**. Story part 12–20 s, plus an end card of **3.5–4.5 s**. [measured: story 19.7 s / 12.3 s, end card 4.6 s / 4.1 s]
- References are 720×1280 (one at 25 fps), so render at our own resolution and never upscale reference frames. [measured]

## 1. Shot timing and pacing
| Rule | Value |
|---|---|
| Average shot length | **1.5–2.2 s** (45–66 frames). [measured: video1 ≈ 2.2 s over 9 shots, video2 ≈ 1.5 s over 8 shots] |
| Hook shot (shot 1) | **2.0–2.8 s**, holds the pain or emotion. Shows no result. [measured: first cut at 2.8 s / 2.1 s] |
| Shortest shot | **0.5 s** (15 frames), only in a rapid "progress" montage. [measured: cuts 0.5–0.7 s apart at 9.0–11.8 s in video1] |
| Longest shot | **≤ 3.0 s**, except the final reveal, which can run **2.0–2.5 s** before the end card. [rule] |
| Payoff position | Twist or reveal at **70–80 %** of story length. [measured: gown at 17.6 s of 19.7 s; twist close-up at 9.0 s of 12.3 s] |
| Cut snapping | Snap every cut to the nearest beat when it is **≤ 0.15 s** away. [measured: 5/8 and 4/8 reference cuts land within 0.15 s of a strong onset] |
| Transitions | 70 % hard cuts, 30 % cross-dissolves of **8–12 frames**. Use one dip-to-dark of **12 frames** at the turning point. [measured: luma dips at 6–8 s in video1, mean Y 97 vs 126] |

## 2. Camera
| Rule | Value |
|---|---|
| Default height | **Eye level of the character**, pitch **0° to −5°**. [rule from sheets] |
| Lens (three.js `fov`, vertical) | Close-up **28–32°**, medium **35–40°**, wide or establishing **45–50°**. Never above 55°. [rule] |
| Shot mix per reel | **40 % medium** (waist up), **35 % close-up** (face or hands), **15 % medium-wide** (full body + mirror or door), **10 % insert** (an object such as the calendar, cookie box or measuring tape). [measured from sheets] |
| Low angle | Only for effort or determination shots: camera **0.3–0.5 m** above the floor, pitch **+10° to +15°** (plank shot, video1 4 s). [rule] |
| POV or framed shot | For the emotional goodbye: shoot through a doorway, window or car frame, with the frame covering **15–25 %** of the image (video2 12–16 s). [rule] |
| Subject placement | Eyes on the **upper-third line (y ≈ 640 px)**, with the face's centre between **x = 400 and 680 px**. [rule] |
| Motion: push-in | **Every shot moves.** Slow dolly-in of **3–6 % scale per shot** (≈ 0.03–0.05 m/s at 2 m distance), ease in-out (`cubic-bezier(.45,0,.55,1)`). [rule] |
| Motion: orbit or pan | At most **4°/s** of yaw, and only on reveal shots. At most 1 orbit per reel. [rule] |
| Handheld shake | None. The references are perfectly smooth. [measured visually] |
| Focus | Shallow depth of field. Background blur so the background reads soft. Equivalent **f/2–f/2.8** (bokeh pass, `aperture ≈ 0.0025` in three.js). [rule] |

## 3. Lighting
| Rule | Value |
|---|---|
| Key light | Warm **3200–3600 K** (hex `#FFC58F`), **45° side and 30° up** from the subject, intensity **1.0**. [rule] |
| Fill | Cool-neutral **5600 K** (`#DDE6FF`), opposite side, **0.30–0.40 ×** the key. [rule] |
| Rim or back | Warm golden **2800 K** (`#FFB46B`), behind and above, **0.6–0.8 ×** the key. Always on for hair separation. [rule] |
| Ambient or hemisphere | Sky `#F4E3D3`, ground `#5C433D`, **0.25–0.35**. [rule from measured palette] |
| Exposure | Story shots at mean luma (Y) **95–130 / 255**, end card at **≤ 60**. [measured: story 84–128, end card dimmed] |
| Mood shift | "Low" moments run **15–25 % darker** (Y ≈ 85–100). Reveal or happy moments run brighter (Y ≈ 120–130). [measured] |
| Tone mapping | ACES Filmic, exposure **1.0–1.15**. [rule] |
| Practicals | Show at least 1 visible warm lamp, window glow or candle in every interior shot. [measured visually] |

## 4. Colour palette (5 hex)
| Role | Hex | Use |
|---|---|---|
| Warm base (skin, walls, ambient) | **`#AE7C68`** | 45–80 % of every frame [measured, dominant hue] |
| Lavender (hero's "before" outfit) | **`#A46E94`** | Hero clothing, yoga mat [measured, video1] |
| Rose accent (props, cheeks, scarf) | **`#A6596B`** | Dumbbells, scarf, hearts [measured, video1] |
| Emerald (payoff or "after") | **`#1D4236`** | Reveal outfit only. Hold it back until the payoff [measured, video1 gown] |
| Gold highlight (mirror frame, rim light, glow) | **`#CEA56D`** | Mirror frame, sparkles, caption accent [measured, video1] |

- Shadows and the end-card overlay use `#150F10` at **70 % opacity**. [measured darkest palette tone]
- Keep the saturation of non-hero objects **≤ 35 %**, so the lavender, rose and emerald pop. [rule]

## 5. Captions and on-screen text
The references use **no captions and no voiceover**. Whisper found 0 speech segments in both, so the story runs on visuals and music. Our rule is **1–2 short text lines per reel**:

| Rule | Value |
|---|---|
| Safe zone | Text only between **y = 260 and 1500 px** and **x = 90 and 990 px**. Keep it clear of the Instagram UI: the top 220 px, the bottom 420 px and the right 140 px. [rule] |
| Font | **Poppins ExtraBold 800** (English) and **Baloo Tammudu 2 ExtraBold** (Telugu). Both are free on Google Fonts. [rule] |
| Size | Hook line **72 px**, body **60 px**, max **24 characters per line**, max **2 lines**, line-height **1.15**. [rule] |
| Colour | Fill `#FFFFFF`. Key word in gold **`#CEA56D`**. Stroke **6 px** `#150F10`. Shadow 0 4 px 12 px `rgba(21,15,16,.55)`. [rule] |
| Position | Hook text centred at **y = 360 px** (top third). Date or label tags like "Day 1" at **y = 1180 px**. [rule] |
| Timing | Text in at **frame 6** of its shot, out **6 frames** before the cut, **≥ 1.2 s** on screen (≈ 3 words/s reading speed). [rule] |
| Animation | Pop-in: scale **0.85 → 1.0** over **8 frames** (`easeOutBack`, overshoot 1.4), with opacity 0 → 1 over 4 frames. Out: fade over **6 frames**. [rule] |
| End card | 3.5–4.5 s. Frame dimmed to Y ≤ 60, centred logo plus `@theunfilteredevolution` at **42 px**, logo **160 px** wide at y = 960. [measured layout] |

## 6. Music and SFX timing
| Rule | Value |
|---|---|
| Voice | **None.** Emotional instrumental only. [measured: 0 speech segments] |
| Tempo | **120–128 BPM** for transformation reels (video1 ≈ **125 BPM**, beat = 0.48 s). For soft or emotional story reels, **85 BPM** (video2 measured at 170.5 BPM, which most likely means an 85 BPM half-time feel). [measured] |
| Structure | Quiet intro (≈ −30 dB) for the first **2–3 s** under the hook. The music lifts at the first effort shot (≈ −18 dB). Densest beats during the montage. Peak at the reveal. Fade to **≤ −45 dB** across the end card. [measured: loudness −26 → −18 → −47 dB in video1; −31 → −19 → −51 dB in video2] |
| SFX | Soft **whoosh** 4–6 frames before each montage cut. **Sparkle or chime** on the reveal frame. **Paper flip** on calendar inserts. Every SFX peaks **−6 dB under the music** (≈ −24 dB). [rule] |
| Sync | Reveal frame = a strong downbeat. Start the music so a beat lands on the reveal, and snap cuts to beats within ±0.15 s. [measured onset lists in `audio/reference/music_timing.json`] |
| Mix | Integrated loudness **−14 LUFS**, true peak **−1.0 dBTP** (Instagram). [rule] |

## 7. Character and story rules (from both references)
- Use **one hero** with the same face, hair bun and outfit colours in every shot, in a stylized Pixar-like look: big eyes, rounded shapes. [measured visually]
- Story arc: **pain → effort or action → time passing → small win → payoff → end card**, or for twist stories **gift → refusal → secret act → twist reveal → emotion → goodbye**. [measured]
- Before and after use the **same location and camera angle** (mirror, door, window), so the change reads instantly. [measured]
