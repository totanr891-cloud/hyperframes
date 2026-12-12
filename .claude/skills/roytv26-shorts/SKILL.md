---
name: roytv26-shorts
description: House style for the "Roy Tv 26" YouTube channel — vertical Hindi-voiceover science Shorts (1080x1920, ~1:55) built from a build prompt + MP3 + the owner's AI clips, real footage and phone screenshots, with a 1–10 s hook, 2026-style 2D motion graphics, word-synced big numbers and no captions. Use whenever the user mentions Roy Tv 26 / রয় টিভি 26, or sends a "Short Build Prompt" + MP3 + clips/screenshots for a Short. The owner approved this exact look ("এডিটটা বাম্পার হয়েছে… এরকমই এডিট করবা"); match it every time.
---

# Roy Tv 26 Shorts — approved house edit

The owner writes in **Bengali**; always reply in Bengali. They send the build prompt + MP3
first, then assets in batches, and say **"হয়ে গেছে"** when everything is sent. Prepare
(transcribe, crop, clean clips) while waiting; start the full edit only after "হয়ে গেছে"
(or when they ask "have you started?").

The approved reference build is in `<SKILL_DIR>/template/` (the Venus episode "A Day on Venus Is
Longer Than Its Year", 115 s). **Copy it as the starting point** and rewrite the scene
files for the new script — keep `index.html` (CSS + `FX` helpers), `bg.html`, `top.html`
and the scene grammar below. `references/venus-timeline.md` shows how a script was mapped.

## Non-negotiables (from the owner's prompts)

- 1080x1920, 30 fps, H.264 `-crf 20 -preset veryfast`, AAC 192k, `+faststart`, < 500 MB.
  Length = MP3 + ≤1.5 s end-card hold.
- **No captions/subtitles.** Only 2–5-word keyword labels and big numbers.
- Watermark **"Roy Tv 26"** top-right, white ~45 % opacity, soft shadow, every frame (`top.html`).
- **Hook 0–~13 s must be the strongest part**: AI clip push-in + giant kinetic question
  ("1 DAY > 1 YEAR?!"), a pure-graphic beat (icons/counters/confetti), a compass/diagram
  over the AI clip, a "NOT A FILM" stamp + REAL footage on the word "film", and a star-streak
  warp into the title reveal (planet photo + huge gold title + Hindi pill).
- Every big number **lands on its spoken word ±2 frames**: count-up ending at the word
  (`FX.num`), then glow + 3–4 px shake for 6 frames + chroma flicker + "hit" SFX.
- AI clip never "naked" > 1.5 s (always text/graphics over it); push-in 1.00→1.08; slow-mo
  via `data-playback-rate="0.6"` on impacts; teal/orange grade.
- Real footage shots 2–3 s max, each source used ≤ 2 times, with a green **REAL • SOURCE YEAR** pill.
- No brand logos (crop channel bugs out of footage) except ISRO in the India ending.
- Use **every** supplied image; key ones twice. Fix factual mismatches in supplied images
  to match the script (e.g. an orbit diagram said "224 Days", script says 225 → repaint the label with PIL).

## Look

- Palette: orange `#FF7A1A`, gold `#FFC83D`, red `#FF3B2F`, REAL-green `#3DFFA0`.
- Type: **Anton** (headlines, numbers — local woff2 in `template/assets/fonts`, must be
  `@font-face`d, the renderer does not auto-resolve it), **Montserrat 800** (labels, pills,
  panels — auto-resolved), **Noto Sans Devanagari 700** for Hindi (`.hin`, local woff2).
- Photo card `.frame`: radius 36, 6 px orange border, 18 px glow, deep drop shadow, Ken Burns
  1.0→1.12 with pan (`FX.kb`), entry scale 0.85→1 (`FX.popUp`) or mask wipe, credit pill at the bottom (≥ 28 px).
- Glass `.panel` (1 px gold border, icon SVG + 2–4 words, one `<em>` gold word) in **every
  graphic beat**, at y≈1380. Lower-third `.lt` (red→gold bar) for missions/places.
- Backgrounds by beat (`bg.html` look schedule): **space** (3 parallax star layers,
  violet/orange nebula, dust, dim planet glow), **data** (#070B14 + gold grid + particles),
  **heat** (#1A0D07 + embers + shimmer + grid).
- Global overlays (`top.html`): orange light-leaks, ≤4-frame glitch slices, star-streak
  warps, white impact flashes, grain, vignette, watermark.
- Text entrances: per-letter slide-up + blur (`FX.kinetic`), scale-pop 1.25→1 (`FX.pop`),
  slam (`FX.slam`), light-sweep shine (`.shine > .sw` + `FX.sweep`), chroma flicker (`FX.chroma`).
- Transitions on line boundaries, rotated so the same one never repeats back-to-back:
  whip-pan (x ±1300 + 30 px blur), zoom-through (scale 2.2–2.4 out / 0.5 in + blur),
  orange light-leak, glitch slice, star-streak warp.
- Safe area: keep text ≥ 54 px from sides, start headlines at y≈170–230, nothing important below y=1574.

## Scene grammar (per script beat, 2.5–5 s each)

Title line at top (kinetic) → main visual in the middle (photo card / AI clip / SVG
diagram: gauge, thermometer, compass, bars, orbit, countdown, depth meter, particle "?")
→ big number at y≈1000–1300 → glass panel at y≈1380. Comparisons = split with a glowing
`.vs` disc. Ending: rotating planet globe + "N DAYS = 1 DAY" + "COULD YOU LIVE HERE?" +
pulsing orange COMMENT bubble, held 1.5 s past the VO.

Scene files: one per script section, `<template>` root `#root`, paused GSAP timeline in
`window.__timelines[id]`, write times as **global seconds** via `const O = start; const T = g => g - O;`.

## Workflow

1. `python3 <SKILL_DIR>/scripts/transcribe.py voiceover.mp3 timings.json` — then re-run windows that come
   back garbled or missing: `PROMPT="वीनस, 127 मिनट, …" python3 <SKILL_DIR>/scripts/transcribe.py vo.mp3 fix.json 73 90 86 99`.
   List every key number/name with its word time before designing.
2. Screenshots: `python3 -I <SKILL_DIR>/scripts/crop_screenshots.py proj/assets/img IMG01=… IMG02=…`
   (check a contact sheet; md5 duplicate uploads).
3. Clips: `<SKILL_DIR>/scripts/prep_clips.sh ai IN OUT` (delogo + grade) and
   `<SKILL_DIR>/scripts/prep_clips.sh foot IN OUT START [crop=…]` (vertical card version of landscape footage).
   Contact-sheet every clip; say so if an "AI planet" clip is visibly the wrong planet and haze it
   (CSS `filter: blur(8px) sepia(.6)` + cream radial haze) or ask for a replacement.
4. Copy `template/` → `proj/`, add `assets/{img,video,vo.mp3}`, rewrite `index.html` host
   starts/durations and the scene files. Section boundaries = VO line boundaries.
5. `hyperframes lint` (0 errors) → `hyperframes check` (ok) → snapshot contact sheets at
   0.5/3/6/9 s + middle of every beat → fix → re-snapshot.
6. Render `--fps 30 --crf 16 --workers 3`, build SFX events json (see
   `references/venus-sfx-events.json`: whoosh on every whip/zoom, boom on hook/title/impacts,
   hit on every number, riser ending on each warp, glitch on glitch cuts, pop on panels,
   shutter on photo reveals, ticks for counters), `python3 -I <SKILL_DIR>/scripts/sfx_mix.py events.json vo.mp3 DUR outdir`,
   then mux: `ffmpeg -i render.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart Title_RoyTv26.mp4`.
   Check peaks < −1 dBFS. If a music.mp3 is supplied: −20 dB under VO, duck to −26, fade in 0.5 / out 1 s.
7. Send the MP4 with SendUserFile and reply in Bengali: scene timeline, usage of every
   image/clip, and anything substituted or missing.

## Gotchas already solved (don't relearn them)

- `FX.split` must use `" "` for spaces or kinetic words collapse ("1SPINONITSAXIS").
- Pill rows (`<div id=x><span class="pill">`) need `position:absolute` on the wrapper.
- Hide-at-start with **both** `gsap.set(sel,{opacity:0})` and `tl.set(sel,{opacity:0},0)` —
  a timeline set at 0 does not render on frame 0.
- Count tweens use `immediateRender:false` so placeholder text ("?", "1970") shows before the count.
- Rotating SVG needles: drive `transform="rotate(a cx cy)"` from an `onUpdate` proxy; GSAP
  `rotation`+`svgOrigin` from a negative start rendered wrong.
- Animate `y`, never `top` (lint `gsap_non_transform_motion`).
- SVG strokes scaled with `scaleY`+`svgOrigin` vanished; fade them instead.
- faster-whisper: decode to f32 16 kHz array first; long Hindi VO drops/garbles 10–20 s spans — re-transcribe those windows with an initial prompt.
- Network: jsdelivr is blocked — GSAP and fonts are vendored here; `npm pack @fontsource/<font>` works for new fonts.
