# CLAUDE CODE VIDEO EDIT PROMPT

## Roy Tv 26 Short: "Why Rockets Never Fly Straight Up"

You are editing a cinematic YouTube Short for the channel **Roy Tv 26**.
All assets (voiceover MP3, real photos, real video clips, AI-generated video clips) are in this project folder.
Build the full video: realistic 2026-style 2D motion graphics plus animated text plus real footage plus AI clips, synced word-by-word to the voiceover MP3.

---

## 0. OUTPUT SPECS (MUST FOLLOW)

| Item               | Value                                                                                                                       |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------- |
| Format             | Vertical 9:16, **1080 x 1920**, 30 fps                                                                                      |
| Length             | Exactly the length of the voiceover MP3 (~95-100 sec) plus 0.5 s tail                                                       |
| Codec              | H.264 (libx264, `-preset veryfast`, CRF 20), AAC 192 kbps                                                                   |
| File size          | **MUST be under 500 MB** (target 80-200 MB). If larger, raise CRF and re-encode                                             |
| Output name        | `Roy_Tv_26_Rockets_Never_Fly_Straight_Up.mp4`                                                                               |
| Subtitles/captions | **NONE.** No word-by-word captions, no subtitle track. Only the designed animated text labels described below               |
| Watermark          | Small "Roy Tv 26" text in the **top-right corner**, ~28 px, white at 70% opacity, thin orange glow, visible the whole video |
| Logos              | No Netflix or other brand logos. No SpaceX/NASA logos added as graphics (logos inside the real footage itself are fine)     |

---

## 1. STEP-BY-STEP WORKFLOW

1. **Scan the folder.** List every file (mp3, mp4, webm, gif, jpg, png, svg). Map each one to the asset list in Section 3 by filename and by checking a frame or thumbnail. Print the mapping table before editing. If an asset is missing, use the fallback listed for it. Do not stop.
2. **Convert** `.webm` and `.gif` to `.mp4` (H.264) with ffmpeg, and SVG to PNG at 2160 px. Keep the original files untouched.
3. **Get word timestamps from the voiceover MP3.** Use `whisper` / `faster-whisper` (model `small` or `medium`, language `hi`, `word_timestamps=True`) if installed. If Whisper is unavailable, use ffmpeg `silencedetect` (noise=-35dB, d=0.25) to find sentence gaps, then map them to the script sentences in order. Save the result as `timings.json`.
4. **Lock every scene to its anchor phrase** (Section 4). The times given are estimates; **the MP3 timing always wins.** Each scene starts on the first syllable of its anchor phrase. Big numbers and labels pop in on the exact word they refer to (+/- 2 frames).
5. **Build the motion graphics.** Preferred: **Remotion (React + TypeScript)** if Node is available. It gives smooth springs, blur, glow and easing. Fallback: Python (Pillow/skia/cairo + numpy) rendering frames, then ffmpeg. Never use flat clip-art or cartoon style.
6. **Assemble**, then do the color grade, SFX and music mix (Section 6), then render.
7. **QC** (Section 8). Export 6 still frames (one per part) and check them before the final render.

---

## 2. VISUAL STYLE: "2026 REALISTIC CINEMATIC 2D"

The look should feel like a premium 2026 documentary, not a template.

**Two palettes (alternate them by part):**

- **Style A, Space Navy** (Parts 1, 2, 3, 4): background is a deep navy-to-black radial gradient (#05080F to #0B1428) with a faint star field (tiny dots, slow parallax drift) and very subtle film grain. Accents are gold/yellow #FFC83D and white. Highlights are electric orange #FF7A1A.
- **Style B, Ember Documentary** (Parts 5, 6): background is a dark warm brown-to-black gradient (#140A05 to #2A1408), slow floating orange particles (bokeh, 2-6 px, blurred) and a faint 40 px grid at 6% opacity. Accents are orange #FF8A2A with a red/gold lower bar.

**Realism rules for all graphics:**

- Use **depth**: soft drop shadows, inner glows, a 1-2 px light rim on shapes, and light gradients on every fill. No flat fills.
- The Earth is always a **realistic textured globe** (blue marble texture, cloud layer, atmosphere glow ring, day/night terminator). Never a flat blue circle. If no Earth texture is in the folder, take a frame from the ISS 4K video or the NASA Earth photo.
- Rockets in diagrams are **realistic silhouettes** (white body, black interstage, glowing orange-white exhaust plume with a turbulent flicker). They are not cartoon rockets.
- Paths and trajectories are **glowing lines**: a 3-4 px core, a 12 px soft glow, and an animated dash or "light trail" drawing on.
- All motion uses easing (spring or cubic in-out). No linear moves. Add 4-8 px motion blur on fast elements.
- Add a slow camera drift (1.02-1.06 scale over the shot, slight x/y pan) on **every** still and every graphic. Nothing is ever static.
- **Side info panel** (channel style): on most graphic scenes, place a glass panel on the right or bottom third (blur 20 px, black at 45% opacity, 1 px gold or orange border, 24 px radius). It holds 1-3 short lines explaining the graphic.

**Real photos:** always in **rounded frames** (radius 36 px) with a **glowing orange border** (#FF7A1A, 4 px line plus a 20 px outer glow), with a subtle Ken Burns push-in. Photos fill 85-95% of the width.

**Real video clips:** **max 2-3 seconds each**, always. Apply a cinematic grade: slight teal shadows and orange highlights, contrast +10, a light vignette and a 2.39:1 letterbox feel only if it suits the vertical frame (optional). Crop or reframe horizontal clips to vertical with a slow push. Never just letterbox them with black bars; fill the frame.

**AI video clips:** use them full-frame 9:16 (crop or reframe), with the same grade as the real footage so everything matches.

---

## 3. ASSET LIST (map files to these IDs)

### Real photos

| ID  | Description                                                                                                 | Fallback |
| --- | ----------------------------------------------------------------------------------------------------------- | -------- |
| P1  | Falcon 9 Crew-3 **night launch** (NASA)                                                                     | P2       |
| P2  | Falcon 9 Axiom-3 launch (US Space Force)                                                                    | P3       |
| P3  | Artemis I SLS launch (NASA)                                                                                 | P1       |
| P4  | Rocket orange **light-trail long exposure** at night (CC0)                                                  | AI6      |
| P5  | Newton's Cannon diagram (reference only; rebuild it as a graphic, do not show raw)                          | none     |
| P6  | **PSLV-C25 Mangalyaan launch, Sriharikota** (credit text "ISRO/PIB", 18 px, bottom-left of the photo frame) | none     |

### Real videos (2-3 s max per use)

| ID  | Description                                                                                         |
| --- | --------------------------------------------------------------------------------------------------- |
| V1  | NROL-87 Falcon 9 liftoff B-roll (1080p)                                                             |
| V2  | CRS-22 isolated launch views (use the **tracking-camera shot where the rocket visibly tilts/arcs**) |
| V3  | Launch of SpaceX Falcon 9 (NASA Kennedy)                                                            |
| V4  | Artemis I launch imagery                                                                            |
| V5  | Falcon 9 Starlink 6-78 launch (DVIDS)                                                               |
| V6  | ISS 4K Earth observations                                                                           |
| V7  | Newton's cannonball GIF (reference only; rebuild as a graphic)                                      |

### AI clips

| ID  | Description                                               |
| --- | --------------------------------------------------------- |
| AI1 | Dusk rocket liftoff, low angle, slight tilt               |
| AI2 | Rocket going straight up into space, then falling back    |
| AI3 | Cricket ball flying above Earth's curve from space        |
| AI4 | Chase-plane shot of rocket arcing through clouds          |
| AI5 | Earth rotating, push-in toward India's east coast         |
| AI6 | Long-exposure rocket arc over ocean, rising to orbit view |

If any AI clip is missing, replace it with the closest real clip plus a stronger graphic. Never leave a black gap.

---

## 4. SCENE-BY-SCENE EDIT PLAN (sync to MP3)

Times are estimates. **Snap every scene to its anchor phrase from `timings.json`.**

### PART 1: HOOK (0:00 to ~0:10). THE MOST IMPORTANT 10 SECONDS

Goal: stop the scroll in under 1 second. **Open on a real photo with 2D motion graphics on top**, not on a plain clip.

- **0.00-0.15 s:** Hard open, no fade-in. **P1** (night launch photo) is already on screen full-bleed inside the rounded orange-glow frame, with a fast push-in (1.00 to 1.08 over 3 s). A low sub-bass hit and a whoosh play.
- **0.15-1.2 s** (on "ये रॉकेट गलती से टेढ़ा नहीं हो रहा"): a **glowing gold vertical dashed line** draws up from the rocket (labelled small "EXPECTED"). A moment later a **bright orange curved arrow** peels off from it to the right (the real path). The arrow draws on with a light-trail glow.
- **1.2-2.5 s:** Big kinetic text slams in at the top third: **"TILTING?!"** (bold condensed sans, ~150 px, white with an orange glow, slight shake on impact, 2-frame chromatic flash). A small pill label under it reads "on purpose". It appears on the word "जानबूझकर".
- **2.5-4.0 s** (on "जानबूझकर मुड़ रहा है"): the photo quickly zooms into the rocket and **freezes** with a glitch-free cinematic flash. A circular **angle gauge** (half-circle protractor, gold ticks) appears next to the rocket and its needle swings from 90° to 70°. A big number "**90° → 70°**" counts.
- **4.0-6.5 s:** cut to **V1** liftoff (2.0 s) with a 1.1x speed ramp into slow motion at ignition. A white flash transition goes in. Push-in.
- **6.5-10 s** (on "अगर ये सीधा ऊपर जाता रहे... वापस ज़मीन पर गिर जाएगा"): **AI2**, the rocket going straight up and then falling. Overlay a slim realistic Earth-curve graphic at the bottom with a **red dashed "fall back" arc** looping down. The text "**SPACE ✔ ORBIT ✖**" appears in two pills (green check, red cross) on "space तक पहुँचकर भी". On "गिर जाएगा" the frame does a **downward whip-pan** with a whoosh into Part 2.
- A small timer chip "**T+00:10**" in the top-left counts up from T+00:00 during the hook, then fades out.

### PART 2 (~0:10 to ~0:28). Anchor: "Space पहुँचना उतना मुश्किल नहीं है"

**Style A.** Full motion-graphic scene.

- A realistic **Earth limb** fills the lower 40% (textured, atmosphere glow). Altitude scale ticks run up the left side: 0, 25, 50, 75, **100 km**.
- On "100 km": a **glowing gold horizontal line** sweeps across at 100 km with a label pill "**KÁRMÁN LINE**", and a big number "**100 KM**" counts up from 0 (huge, 180 px, gold).
- On "वहीं से space शुरू होता है": the area above the line fades from blue into black with stars.
- On "कुछ rockets सीधा ऊपर जाते भी हैं": a realistic rocket silhouette rises straight up from the Earth and touches the line. A **speedometer gauge** (realistic dial, orange arc) appears on the right and the needle swings up to "**3,500 KM/H**" (big number counts up).
- On "10 minute के अंदर वापस नीचे": the rocket arcs over and falls back (inverted-U path, red glowing trail). A clock chip "**< 10 MIN**" appears.
- Side panel text: "Suborbital: touches space, can't stay".
- On "असली challenge है, ऊपर रुकना": everything dims and the screen-centre kinetic text reads **"UPAR JAANA ≠ UPAR RUKNA"** (the "≠" in orange, words drop in one by one, 2 px glow, letter-spacing animates tight to wide). Hold 1 s.
- Optional 2 s insert of **AI2** behind the dimmed graphic at 30% opacity for depth.

### PART 3 (~0:28 to ~0:50). Anchor: "एक ball को सीधा ऊपर फेंको"

**Style A.** Rebuild **Newton's cannonball** as a premium graphic (use P5/V7 only as a reference).

- A realistic textured Earth sits centred low, with a tall rocky **mountain** on top (realistic rock texture, small) and a **realistic red leather cricket ball** (seam visible, slight spin).
- Throw 1 on "सीधा ऊपर फेंको": the ball goes straight up and comes back down (white trail).
- Throw 2 on "सामने की तरफ फेंको": a short arc lands near the mountain. An impact dust puff plays.
- Throw 3 on "और तेज़ फेंको": a longer arc lands farther around the curve.
- On "28,000 km/h": a huge number "**28,000 KM/H**" (gold, 170 px, counter with motion blur) plus a speed-line burst. Throw 4 makes the ball go **all the way around the Earth** with a glowing orange circular orbit trail. The camera pulls out to show the full circle.
- On "ज़मीन भी उसके नीचे से curve होकर दूर होती रहेगी": draw two thin arrows, "FALLING ↓" (down, white) and "EARTH CURVES AWAY" (along the surface, orange). The side panel shows the same in 2 lines.
- On "इसी को कहते हैं orbit": the kinetic title "**ORBIT**" slams in centre (huge, white, orange glow).
- On "लगातार गिरना, लेकिन हमेशा miss करना": a subtitle pill below reads "**= NON-STOP FALLING**".
- Insert **AI3** (cricket ball above Earth from space) for 2-3 s right after the "28,000" reveal, then return to the graphic.

### PART 4 (~0:50 to ~1:12). Anchor: "इसलिए rocket को ऊपर से ज़्यादा sideways speed चाहिए"

**Style A.** Gravity-turn process diagram.

- Opening 2 s: a **vector graphic** on a dark background, with a short orange upward arrow "UP" and a huge gold sideways arrow "SIDEWAYS" growing to 3x longer, plus the label "**SIDEWAYS SPEED > HEIGHT**".
- Main graphic: a side-view curved Earth surface at the bottom with a **rocket trajectory drawn as a glowing gold line**. A realistic rocket silhouette rides the line with an exhaust plume. Three **framed step boxes** (glass panels, gold 1 px border, numbered badges) connected by **yellow arrows**:
  - **① VERTICAL** (on "सीधा ऊपर जाता है"), with mini text "clear the tower + thick air"
  - **② PITCH KICK** (on "pitch kick"). The rocket tilts slightly, and a small angle arc shows "~2-5°" next to the rocket. (Keep it as a small visual tilt only. If unsure, show no number.)
  - **③ GRAVITY TURN** (on "gravity turn"). The path bends smoothly. A small downward "g" arrow pulses on the rocket.
- On "हवा का दबाव भी कम": show realistic air-flow streak lines along the rocket body, plus the side panel "Less air stress • Less fuel waste".
- On "ज़मीन के parallel": the trajectory ends **horizontal** above the Earth curve. A small level/horizon icon and the pill "**PARALLEL TO EARTH**" appear.
- Real-footage inserts (2-3 s each, rounded orange frames or full-bleed):
  - **V2** tracking-camera shot of the rocket **visibly arcing**, placed right after "gravity turn" (the proof moment). Add a thin gold tracking bracket around the rocket.
  - **AI4** chase-plane arc through clouds, about 2.5 s.

### PART 5 (~1:12 to ~1:30). Anchor: "और एक free का bonus भी है"

**Style B (Ember).**

- **AI5** opens (Earth rotating, push toward India), 2.5 s, OR a realistic 3D-style rotating globe graphic.
- Globe graphic: an Earth with a glowing **equator line** (gold), and on "1,670 km/h" a huge counter "**1,670 KM/H**" plus curved **west-to-east arrows** sweeping around the globe (orange light trails).
- On "rockets east की तरफ मुड़ते हैं": a rocket icon on the globe launches and curves **east**, with a "+FREE SPEED" pill popping beside it with a soft chime.
- On "ISRO का launch pad श्रीहरिकोटा": the camera zooms into a **realistic textured map of India** (satellite-style, dimmed). The **east coast glows**. A pulsing marker drops on Sriharikota with the label pill "**SRIHARIKOTA**" (orange outline), and a lower-third caption with a red/gold bar reads "Satish Dhawan Space Centre • ISRO".
- On "India के east coast": the coastline highlight traces with a glow.
- Show **P6** (PSLV launch photo) for 2.5 s in a rounded orange-glow frame sliding in from the right over the dimmed map, with the credit "ISRO/PIB".
- On "नीचे सिर्फ Bay of Bengal हो, कोई शहर नहीं": a glowing orange arrow goes from Sriharikota eastward over the sea, the label "**BAY OF BENGAL**" sits on the water, and a small "✔ SAFE OVER SEA" pill appears. Optionally show a faint red "✖ CITIES" on the land side.

### PART 6 (~1:30 to end). Anchor: "तो अगली बार जब rocket launch देखो"

**Style B → fade to black space.**

- **P4** (rocket light-trail long exposure) in a rounded orange frame, with a slow push-in and a glowing animated trace following the arc in the photo.
- On "समझ जाना": a short **V5** or **V3** liftoff insert (2 s).
- On "वो रास्ता नहीं भटक रहा": the kinetic text "**NOT LOST.**" (white, clean) appears.
- On "वो Earth के चारों तरफ गिरना सीख रहा है": cross-dissolve into **V6** (ISS Earth view) or **AI6**, with the final kinetic text, stacked and centred: "**IT'S LEARNING**" / "**TO FALL AROUND EARTH.**" (the second line in orange glow).
- **Loop ending:** the final 0.5 s match-cuts back to the **P1 photo frame from 0:00** (same framing, same scale), so the Short loops seamlessly. No end screen and no "subscribe" card text.

---

## 5. ANIMATED TEXT RULES (kinetic typography, NOT subtitles)

- Only **key words and numbers**, max 2-5 words on screen at once. Never the full sentence.
- Font: a bold condensed sans (e.g. Bebas Neue / Oswald / Anton / Montserrat ExtraBold, whatever is installed) for big labels, and a clean sans (Inter / Montserrat) for panel text. Check for an installed font first.
- Sizes: hero numbers 150-190 px; titles 110-150 px; pills and labels 36-48 px uppercase with wide letter-spacing (+8%).
- Entrances (vary them, don't repeat one style): scale-pop with spring overshoot, mask-wipe reveal, letter-by-letter rise, number counters (always count up with motion blur), and slam with a 2-frame shake.
- Exits: quick fade-plus-blur (6 frames) or push out with the camera move.
- Text always sits in the **safe zone**: 120 px from the top, 250 px from the bottom (Shorts UI), 70 px from the sides.
- Numbers must appear **exactly** as written: 100 KM, 3,500 KM/H, 28,000 KM/H, 1,670 KM/H, < 10 MIN.

---

## 6. SOUND DESIGN & MIX

- Voiceover is the priority: -14 LUFS integrated for the final mix, VO peaks around -3 dB. Apply light compression and a de-esser if available.
- Music: if a music file is present in the folder, use it at -24 to -28 dB under the VO, with a rise in the last 6 s. If there is no music file, generate a subtle dark cinematic drone/pad with ffmpeg/sox (low sine pad plus noise swell) and keep it quiet. Never use copyrighted music.
- SFX (generate them if no files exist): a sub-bass hit at 0:00, whooshes on transitions, soft "ticks" on number counters, a rumble under the liftoff clips (keep the real clip audio at low volume if it has rocket rumble), and a soft chime on "+FREE SPEED".
- No audio gaps. Crossfade all clip audio for 4-6 frames.

---

## 7. COLOR GRADE & FINISH

- A global grade on all footage: teal shadows, warm orange highlights, saturation -5, contrast +10, a slight bloom on bright exhaust.
- A light film grain (2-3%) over everything for a cohesive cinematic feel.
- A subtle vignette (15%).
- Transitions: mostly hard cuts on the beat, plus whip-pans, light flashes and match-cuts. No cheesy wipes or star transitions.

---

## 8. QC CHECKLIST (do before the final render)

- [ ] The first frame is the P1 photo with graphics already moving (no black frame, no fade-in).
- [ ] Every real video clip is ≤ 3 s per use.
- [ ] No subtitles or captions anywhere. The "Roy Tv 26" corner mark is present for the whole video.
- [ ] Every number pops on its spoken word (+/- 2 frames).
- [ ] No horizontal clip shows black bars; all are reframed to 9:16.
- [ ] Text never sits under the bottom 250 px (YouTube Shorts UI).
- [ ] Export 6 check stills (one per part) as `qc_part1.png` … `qc_part6.png` and look at them. Fix anything flat, cartoonish, cramped or low-contrast.
- [ ] Final file is **< 500 MB**, plays fully, and the audio is in sync.
- [ ] Print a final summary: duration, file size, and the asset mapping used.

---

## 9. FULL VOICEOVER SCRIPT (matches the MP3; use it for alignment)

```
ये रॉकेट गलती से टेढ़ा नहीं हो रहा। ये जानबूझकर मुड़ रहा है। क्योंकि अगर ये सीधा ऊपर जाता रहे... तो space तक पहुँचकर भी, वापस ज़मीन पर गिर जाएगा।

Space पहुँचना उतना मुश्किल नहीं है। ज़मीन से सिर्फ 100 km ऊपर, Kármán line, वहीं से space शुरू होता है। कुछ rockets सीधा ऊपर जाते भी हैं, around 3,500 km/h की speed से। Space को छूते हैं, और 10 minute के अंदर वापस नीचे आ जाते हैं। क्योंकि असली challenge ऊपर जाना नहीं है। असली challenge है, ऊपर रुकना।

एक ball को सीधा ऊपर फेंको, वो वापस आती है। अब उसे सामने की तरफ फेंको, वो थोड़ी दूर जाकर गिरती है। और तेज़ फेंको, और दूर गिरती है। अब सोचो, अगर हवा न हो और तुम उसे 28,000 km/h से फेंक दो। Ball गिरती रहेगी, लेकिन Earth गोल है। ज़मीन भी उसके नीचे से curve होकर दूर होती रहेगी। Ball कभी ज़मीन को छू ही नहीं पाएगी। इसी को कहते हैं orbit। Orbit मतलब, लगातार गिरना, लेकिन हमेशा miss करना।

इसलिए rocket को ऊपर से ज़्यादा sideways speed चाहिए। Launch के पहले कुछ second rocket सीधा ऊपर जाता है, tower clear करने और नीचे की घनी हवा से जल्दी बाहर निकलने के लिए। फिर एक छोटा सा झुकाव, जिसे कहते हैं pitch kick। उसके बाद gravity खुद rocket को धीरे-धीरे मोड़ती जाती है। इसे कहते हैं gravity turn। इससे rocket की body पर हवा का दबाव भी कम पड़ता है। और जब तक rocket orbit में पहुँचता है, वो लगभग ज़मीन के parallel उड़ रहा होता है।

और एक free का bonus भी है। Earth west से east घूमती है, equator पर लगभग 1,670 km/h की speed से। इसलिए rockets east की तरफ मुड़ते हैं, ताकि Earth की ये speed उन्हें free में मिल जाए। यही वजह है कि ISRO का launch pad श्रीहरिकोटा, India के east coast पर है। Rocket मुड़े, तो नीचे सिर्फ Bay of Bengal हो, कोई शहर नहीं।

तो अगली बार जब rocket launch देखो, और वो टेढ़ा होने लगे... समझ जाना। वो रास्ता नहीं भटक रहा। वो Earth के चारों तरफ गिरना सीख रहा है।
```

### Same script in Roman Hinglish (for reference)

```
Ye rocket galti se tedha nahi ho raha. Ye jaanbujhkar mud raha hai. Kyunki agar ye seedha upar jaata rahe... toh space tak pahunch kar bhi, wapas zameen par gir jaayega.

Space pahunchna utna mushkil nahi hai. Zameen se sirf 100 km upar, Kármán line, wahi se space shuru hota hai. Kuch rockets seedha upar jaate bhi hain, around 3,500 km/h ki speed se. Space ko chhoote hain, aur 10 minute ke andar wapas neeche aa jaate hain. Kyunki asli challenge upar jaana nahi hai. Asli challenge hai, upar rukna.

Ek ball ko seedha upar phenko, wo wapas aati hai. Ab use saamne ki taraf phenko, wo thodi door jaake girti hai. Aur tez phenko, aur door girti hai. Ab socho, agar hawa na ho aur tum use 28,000 km/h se phenk do. Ball girti rahegi, lekin Earth gol hai. Zameen bhi uske neeche se curve hoke door hoti rahegi. Ball kabhi zameen ko chhoo hi nahi paayegi. Isi ko kehte hain orbit. Orbit matlab, lagaataar girna, lekin hamesha miss karna.

Isliye rocket ko upar se zyada sideways speed chahiye. Launch ke pehle kuch second rocket seedha upar jaata hai, tower clear karne aur neeche ki ghani hawa se jaldi bahar nikalne ke liye. Phir ek chhota sa jhukaav, jise kehte hain pitch kick. Uske baad gravity khud rocket ko dheere dheere modti jaati hai. Ise kehte hain gravity turn. Isse rocket ki body par hawa ka dabaav bhi kam padta hai. Aur jab tak rocket orbit mein pahunchta hai, wo lagbhag zameen ke parallel udd raha hota hai.

Aur ek free ka bonus bhi hai. Earth west se east ghoomti hai, equator par lagbhag 1,670 km/h ki speed se. Isliye rockets east ki taraf mudte hain, taaki Earth ki ye speed unhe free mein mil jaaye. Yahi wajah hai ki ISRO ka launch pad Sriharikota, India ke east coast par hai. Rocket mude, toh neeche sirf Bay of Bengal ho, koi shehar nahi.

Toh agli baar jab rocket launch dekho, aur wo tedha hone lage... samajh jaana. Wo raasta nahi bhatak raha. Wo Earth ke chaaron taraf girna seekh raha hai.
```

---

**Final reminder:** cinematic, realistic, 2026-premium. The animation quality matters more than the cut editing. Big, easy-to-read graphics. The first 10 seconds must hook the viewer. Output under 500 MB.
