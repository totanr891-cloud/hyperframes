# BUILD PROMPT: "How Did They Really Build the Great Pyramid?" (Fact TR)

You are the lead editor and motion designer for this video. Work from this file and the assets in this folder. Build the whole video, start to finish, and render the final MP4.

**This is a fresh project.** Do not reuse templates, scene components, layouts or colours from any earlier video. The client said the previous edit was "done, but not good enough". The bar this time is a 2026 cinema-grade documentary.

Speak to the client in simple Bangla.

---

## 0. THE 12 RULES THAT CANNOT BE BROKEN

1. **The MP3 is the master clock.** Every cut, label and animation lands on the spoken word it belongs to. Never change the speed of the voice, trim it or reorder it.
2. **The only sound is the voiceover.** No background music. No whoosh, pop, click, typing, riser, thud or boom. No sound when text appears. Mute the audio of every AI clip and real video.
3. **No subtitles or captions of the narration.** Only short labels.
4. **Text is small and elegant.** Sizes are in section 4. Each text stays on screen 1 to 2 seconds, then leaves.
5. **Something new happens every 1 to 2 seconds**: a cut, a new camera position, a new element or a new state. No frozen frames.
6. **Real videos: 2 to 3 seconds maximum per use.** Never longer. Use them often, in all 6 parts.
7. **AI clips: 2 to 4 seconds per use.** Take only the best-looking section of each clip.
8. **Never show the same section of a clip twice.** A source may return only with a different section AND a different framing.
9. **Motion graphics look like 3D but are built in 2D.** Section 3 explains how. No flat cartoon, no clip-art, no stick figures, no emoji, no plain vector icons.
10. **Maps are realistic satellite or relief maps with real zooms and a thick, bold marker.** Section 5.
11. **Every background is designed.** Never plain white, plain black or one flat colour. Section 6.
12. **The final file is under 500 MB.** Target 350 to 440 MB.

---

## 1. FILES IN THIS FOLDER

```
project/
  voiceover.mp3        the full voice, Parts 1 to 6 merged
  ai/                  AI clips (up to 42)
  real/                real videos supplied by the client
  photos/              real photos
  logo/                Fact TR logo, if supplied
```

Names may be random. Before editing:

- List every file. Read its duration, resolution and fps with ffprobe.
- Make a contact sheet for each video and **look at it**. Look at every photo too. Identify each AI clip by its content using the list in section 8, and save the result in `assets.json` (file, what it shows, best in/out points, quality 1 to 5).
- Reject any section with warped hands or faces, melting objects, modern items in an ancient scene, garbled text, a watermark or a burned-in logo.
- If photos are missing, download them from the Wikimedia links in section 10. Open each file page, confirm that it is the right picture, take the largest size that is practical, and log the author and licence in `credits.txt`. If a link fails, search Commons for the same subject. Do not take random images from Google.
- If an AI clip is missing, do not stop. Cover that moment with a motion graphic, photo or real clip, and list it at the end.

If the voiceover is missing, stop and ask. For anything else, decide and continue.

---

## 2. SYNC TO THE MP3 FIRST

1. Transcribe `voiceover.mp3` with **word-level timestamps** (Whisper large-v3 or the best model available, language `hi`).
2. Align it to the full script in section 9. The script is the truth for words; the MP3 is the truth for timing. If the voice differs from the script, follow the voice.
3. Save `timing.json`: each word with start and end, each sentence, each Part, every pause over 0.3 s.
4. Make `shotlist.json` from it: every shot with start, end, source, in-point, layers, text and the cue word. The shots must cover the full MP3 with no gap.
5. Tolerance: a label or number appears **on its spoken word, within 0.1 s**. A picture may cut in up to 0.2 s before its word, never after it.

The times in section 8 are only estimates. **The cue words decide.**

---

## 3. THE LOOK: "3D FEEL, MADE IN 2D"

Every motion graphic must feel like a deep, real, lit scene, but be composed from 2D layers. Do not use a real 3D engine look, plastic CGI models or low-poly shapes.

How to get it:

- **Multi-plane depth (2.5D).** Split each scene into 5 to 8 layers: far sky, haze, background, midground, subject, foreground, dust. Move them at different speeds under one virtual camera.
- **Photo-real textures.** Stone, sand, wood, water, rope and papyrus come from real photos or high-quality texture images, masked into shape. Never flat colour fills for real materials.
- **One light direction per scene.** Each object gets a light side, a shadow side, a soft contact shadow, a cast shadow and a thin warm rim light. Add ambient occlusion where stones touch.
- **Perspective drawn in 2D.** Show front, side and top faces of blocks with different brightness, so a 2D block reads as solid.
- **Photos become scenes.** Cut the subject from its background, fill the gap behind it, separate the layers and add a slow parallax push. No plain slideshow zoom on a flat photo.
- **Atmosphere:** drifting dust, heat haze, soft volumetric light, gentle film grain, a light vignette.
- **Physical movement:** ease in and out, weight, small overshoot. Stones move slowly and settle. Ropes tighten. Sand piles up. No linear motion, no bouncing toys.
- **Motion blur** on fast moves. **Depth of field** on foreground and far layers.

Suggested tools: Remotion (React, SVG, Canvas/WebGL 2D shaders) or an equal pipeline, with FFmpeg for video work. Choose what gives the best picture.

**Quality gate.** First build ONE test scene: the wet-sand scene (MG-12). Render it, look at the frames, and improve it until a viewer could believe it is from a streaming documentary. Only then build the others at that same level.

---

## 4. TEXT

The client said clearly: **text was too big.** At 1920 x 1080:

| Type                     | Size                | Notes                                    |
| ------------------------ | ------------------- | ---------------------------------------- |
| Small label / place name | 24 to 30 px         | uppercase, letter-spacing 0.08em         |
| Sub-line                 | 20 to 24 px         | muted sand or blue-grey                  |
| Key number               | 56 to 76 px maximum | thin or medium weight, with a small unit |
| Part / scene heading     | 36 to 44 px         | rarely used                              |

- Max 4 words per label, 1 main text at a time (maps may carry up to 3 place names).
- Text takes less than 12% of the frame. It never covers the subject.
- Duration: 1 to 2 s including the animation. Only map place names may stay while the map is open.
- Language: English only, in Latin letters. Spell-check all text.
- Font: one refined condensed or grotesk sans (e.g. Barlow Condensed, Inter Tight, Archivo). A cinematic serif (e.g. Cormorant) only for the diary lines.
- Entrances: soft mask reveal, tracking-in, light sweep, focus pull. Silent. No typewriter effect, no bouncing, no glitch.
- Make text belong to the shot: behind a pyramid edge, lit by the same light, partly covered by dust, moving with the camera.
- Colours: warm white `#F4EEE2`, gold `#E8B04A`, muted sand `#B9A88A`. Cyan `#6FD3E8` only for water and science.

**Watermark:** "Fact TR" (or the logo), bottom-right, about 22 px, 55% opacity, throughout.

---

## 5. MAPS: THE SHOWPIECE

- **Base:** real satellite imagery. Use NASA Blue Marble / GIBS for wide views and Copernicus Sentinel-2 for close views, plus real elevation (SRTM or Copernicus DEM) for hillshade. Check the licence and add it to `credits.txt`. Add hillshade, soft cloud shadows, a slight atmosphere glow and subtle water shimmer. No flat political maps and no screenshots of Google products.
- **One continuous zoom:** globe, then Africa, then Egypt, then the Nile, then Giza. Load enough resolution levels so the image is **sharp at every moment**. Cross-blend levels invisibly. Ease the camera, add a little rotation, and slow down on arrival.
- **Thick bold marker:** a solid glossy red-orange pin, about 70 to 90 px tall, with a thick white outline, a drop shadow on the ground and one glowing ring pulsing at its base. It must be clear on a phone.
- **Routes:** thick (10 to 14 px) glowing gold line with a white core, drawn in the travel direction with a small realistic boat moving at its tip.
- **Rivers:** glowing cyan-blue, flowing.
- **Place names:** small white box with bold black uppercase text, or white text with a soft shadow.
- **Movement never stops:** every 1 to 2 s a new thing happens: a push, a tilt, a marker, a route, a highlighted zone. No map stays longer than about 8 s without cutting to footage.
- **Coordinates** (check against a reliable source before placing): Giza 29.979 N, 31.134 E. Tura quarries about 29.94 N, 31.30 E. Wadi al-Jarf about 28.89 N, 32.66 E. Aswan 24.09 N, 32.90 E. Hatnub about 27.55 N, 31.0 E (southeast of Amarna).
- The exact path of the ancient Khufu branch is a reconstruction. Show it as a soft glowing band at the western edge of the floodplain, touching the Giza plateau, with a tiny note: "reconstruction".

---

## 6. BACKGROUNDS

Choose one that fits each scene, and vary them. Never the same one in two neighbouring graphics.

- **A. Ember dark:** deep brown-black, warm light from one side, floating orange dust, very faint grid. For finds and numbers.
- **B. Desert dusk:** blurred real dunes or plateau, amber horizon, haze. For construction scenes.
- **C. Nile night:** deep navy to teal, soft water reflections. For the river and boats.
- **D. Tomb stone:** real limestone wall texture with raking light and oil-lamp flicker. For the diary and paintings.
- **E. Science navy:** near-black navy, soft cyan glow, fine particles. For the pollen, cosmic ray and lab scenes.
- **F. Living blur:** a blurred, darkened copy of a related real clip behind a framed photo.

Photos and vertical clips sit in rounded frames with a thin glowing amber edge, a real shadow and slight parallax tilt. Use full-screen when the picture is good enough. Never show black bars.

---

## 7. CINEMA STYLE

- **Colour grade:** match every AI clip, real video, photo and graphic to one film look: warm gold highlights, soft teal-brown shadows, rich but natural skin and sand, no crushed blacks. Correct exposure and white balance per clip first, then apply the common grade.
- **Frame:** 16:9, full frame. For a few hero moments, slim cinema bars may ease in for 2 to 3 s.
- **AI clips with graphics:** track the camera move and place small labels, measuring lines or light traces into the scene. Do not simply lay text on top.
- **Transitions:** mostly clean cuts on the word. Sometimes a match cut (pen stroke to river, papyrus edge to coastline, stone block to map tile), a light leak, a dust wipe or a push through a doorway. No spins, no star wipes, no template glitch.
- **Rhythm:** do not place more than 3 shots of the same type in a row. Keep mixing AI, real video, photo scene, motion graphic and map.
- **Rough mix of screen time:** AI clips 35%, real video 20%, photos as parallax scenes 15%, 2D motion graphics and maps 30%. If there is little real video, use what is there well and do not repeat sections.
- **Honesty on screen:** an AI scene must not be labelled as real footage. Real photos may carry a tiny credit where the licence requires it.

---

## 8. SCENE PLAN

`AI01` to `AI42` are the AI clips in order. `R` = any fitting real video, 2 to 3 s. `P` = photo number from section 10. `MG` = motion graphic. Cue words are in Roman letters; match them to the audio.

### PART 1: Hook (about 0:00 to 1:15)

**First 10 seconds decide the video. At least 5 shots, all spectacular.**

| Cue                                      | Picture                                                                                            |
| ---------------------------------------- | -------------------------------------------------------------------------------------------------- |
| first word, "Is pyramid ko banane..."    | **AI01** gleaming white pyramid at sunrise, full screen, about 2.5 s. No logo, no intro.           |
| "1 aadmi ki diary"                       | **AI02** macro of the pen on papyrus                                                               |
| "Asli diary. 4,500 saal"                 | **MG-01** papyrus fragments float together in lamp light, small text `4,500 YEARS OLD`             |
| "na koi jaadu... na koi alien"           | **AI03** boat heading to the half-built pyramid, then a fast R of the Sphinx or pyramid            |
| "aaj kahan gaye, kya dhoya, raat kahan"  | three quick 1 s shots: route line, stone block, night riverbank                                    |
| "Woh safed tha. Chikna."                 | **AI04** brown pyramid becomes white                                                               |
| "Yeh hai Egypt"                          | **MG-02 MAP:** globe to Egypt to Giza in one zoom, thick marker lands exactly on "Giza", about 5 s |
| "Great Pyramid, raja Khufu"              | R drone, then P2 or P4                                                                             |
| "146 metre"                              | **MG-03** real pyramid photo cut out, thin measuring line climbs its side, `146 m`                 |
| "23 lakh patthar"                        | **AI05**, then blocks multiplying into depth, `2.3 million blocks`                                 |
| "60 lakh ton"                            | stones pressing into the ground, dust, `≈ 6 million tonnes`                                        |
| "na lohe ke auzaar, na crane, na engine" | three 1 s beats. Each modern item dissolves into sand                                              |
| "har din lagbhag 240 patthar"            | **MG-04** sun crosses the sky over the building site, blocks land, `≈ 240 a day`                   |
| "har 2.5 minute mein 1 patthar"          | **AI06** stone set in place; a thin light ring closes around it, `1 every 2.5 min`                 |
| "Yeh hua kaise?"                         | R or AI05 in a new section, slow push, no text                                                     |
| "200 kilometre door. Samundar ke kinare" | **MG-05 MAP:** fast glide from Giza southeast to the Red Sea, gold line, then **AI07** coast       |

### PART 2: The diary (about 1:15 to 2:30)

| Cue                             | Picture                                                                                                          |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| "12 March 2013"                 | AI07 in a new section or R desert; lower-third `WADI AL-JARF, EGYPT` and `12 March 2013`                         |
| "gufaon ke paas khudai"         | **AI09** cave entrance                                                                                           |
| "6 chhote tukde"                | **AI08** brush reveals papyrus; six fragments catch light one by one                                             |
| "1,000 se zyada tukde"          | **MG-06** hundreds of fragments rise from the sand in depth, `1,000+ fragments`                                  |
| "likhne waale ka naam... Merer" | **AI10** Merer from behind, `MERER` small serif                                                                  |
| "ek inspector, 40 naavik"       | **MG-07** 40 realistic silhouettes lit row by row on a boat, `≈ 40 boatmen`                                      |
| "truck driver ki logbook"       | R modern truck if supplied, otherwise papyrus beside a modern logbook, lit for real                              |
| "Din 25"                        | **MG-08 DIARY ROUTE**, see below; then **AI11** quarry                                                           |
| "Din 26"                        | **AI12** loading; map boat leaves                                                                                |
| "Din 27... Akhet-Khufu"         | **AI13** sailing; the boat reaches the Giza marker, `AKHET-KHUFU` with sub-line `Horizon of Khufu`               |
| "Din 28"                        | boat turns back on the map; **AI14** night only if it fits                                                       |
| "Na koi raaz... Bas duty"       | R or P7 Tura on the Nile                                                                                         |
| "7 kilometre se zyada door"     | **MG-09 MAP:** close satellite view. Today's Nile glows cyan, thick measuring line to the harbour site, `> 7 km` |
| "naav pahunchi kaise?"          | a boat rests on dry city ground and stops, 1.5 s                                                                 |

**MG-08 DIARY ROUTE:** left third: papyrus texture with a serif line `DAY 25`, changing to 26, 27, 28. Right two thirds: satellite map of Tura and Giza with thick markers and a boat on the gold route. Cut away to an AI clip after each day, so it never sits still. Do not draw fake hieroglyphs and present them as the real text.

### PART 3: The lost river (about 2:30 to 3:50)

| Cue                         | Picture                                                                                                                                                                                      |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| "shehar ke neeche daba tha" | R Cairo or Giza city, then **AI16** ground cutaway                                                                                                                                           |
| "5 lambe namoone"           | **MG-10 CORE DRILL:** realistic cross-section of the ground: street, sand, dark river mud, clay. Five steel tubes go down and come up with layered cores, `5 sediment cores`                 |
| "pollen"                    | **AI17** microscopic pollen                                                                                                                                                                  |
| "paani ke kinare ugte hain" | **AI18** split water shot with reeds                                                                                                                                                         |
| "Nile ki ek poori shaakh"   | **AI15** city turns into river                                                                                                                                                               |
| "Khufu branch"              | **MG-11 MAP, hero moment:** over today's satellite city the ancient channel slowly fills with glowing water to the foot of the plateau, buildings dim, `KHUFU BRANCH`, tiny `reconstruction` |
| "harbour"                   | **AI19** busy harbour                                                                                                                                                                        |
| "Ankhhaf... sautela bhai"   | **P17 and P18** bust as a lit parallax portrait on background A, `ANKHHAF`, `Khufu's half-brother`                                                                                           |
| "Boston ke museum"          | P18 new framing, 1.5 s                                                                                                                                                                       |
| "30 patthar... 2 se 3 ton"  | side view of the boat: 30 blocks load in rows, water line rises, `≈ 30 blocks a trip`                                                                                                        |
| "mahine mein 200"           | dock fills with stone, `≈ 200 a month`                                                                                                                                                       |
| "July se November... baadh" | **AI20**, then real flood photos **P12, P13, P14** as parallax scenes with rising water                                                                                                      |
| "highway bana diya"         | AI13 or AI19 in a new section, gold light trail on the river                                                                                                                                 |
| "safed parat ke liye"       | **AI21** casing stones; small cutaway shows only the thin white outer layer glowing                                                                                                          |
| "akele 80 ton tak"          | hard cut to a huge granite block in darkness, `up to 80 tonnes`                                                                                                                              |

### PART 4: The 80-tonne stone (about 3:50 to 5:05)

| Cue                           | Picture                                                                                              |
| ----------------------------- | ---------------------------------------------------------------------------------------------------- |
| "usi pathaar se kaate gaye"   | **AI22** quarry; relief map of the plateau with the quarry zone south of the pyramid glowing         |
| "Taambe ki chheni"            | **AI23** chisel                                                                                      |
| "King's Chamber"              | 2D pyramid cutaway, camera dives in, then **P21** real chamber as parallax                           |
| "25 se 80 ton"                | granite ceiling beams glow red-orange                                                                |
| "13 haathi"                   | a scale balance built from realistic images: one granite beam against 13 elephants, `≈ 13 elephants` |
| "Aswan se... 800 kilometre"   | **MAP:** long glide down the Nile to Aswan, thick route, `≈ 800 km`; then **AI24**                   |
| "ret par?"                    | **AI25** rope teams                                                                                  |
| "ek purani deewar"            | **P22** wall-painting drawing on background D. Camera moves along the rows                           |
| "172 log"                     | light runs along the rows of men, `172 men`                                                          |
| "ret par paani daal raha hai" | push in to the man who pours; a thin gold ring around him; then **AI26**                             |
| "pooja ki rasam"              | oil-lamp light on the drawing                                                                        |
| "2014... Amsterdam"           | lab background E, lower-third `UNIVERSITY OF AMSTERDAM, 2014`                                        |
| "Sookhi ret... dher"          | **AI27**, then left half of MG-12                                                                    |
| "geeli ret... aadhi"          | **MG-12 WET SAND**, see below                                                                        |
| "1 ghada paani"               | AI26 in a new section                                                                                |
| "kai sau saal baad... suraag" | P22 again in a different framing, `a clue, not proof`                                                |
| "146 metre upar"              | **AI28** looking up                                                                                  |

**MG-12 WET SAND (quality-gate scene):** a side cutaway split in two. Left: dry sand, the grains pile up in front of the sledge, the rope strains, the force needle is high. Right: damp sand, grains hold together with tiny water bridges, the sledge glides, the needle drops to half. Real wood, sand and stone textures, small labels `DRY`, `DAMP`, `½ the force`. Hold each state 1 to 2 s, then go in to a macro view of the grains.

### PART 5: How it went up (about 5:05 to 6:25)

| Cue                             | Picture                                                                                                                                                                                                                                                                                           |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| "2018. Hatnub"                  | short **MAP** hit with a thick marker, then **AI29**                                                                                                                                                                                                                                              |
| "seedhiyan, khambon ke gaddhe"  | camera climbs the ramp; post holes light up one by one                                                                                                                                                                                                                                            |
| "20 percent"                    | slope line drawn on the real angle, `> 20% slope`                                                                                                                                                                                                                                                 |
| "Rassi khambe se ghoomti hai"   | **AI30**, then **MG-13 ROPE AND POST:** side cutaway. Men walk down, the rope bends around the post, the sledge climbs. The rope shows tension and the wood creases                                                                                                                               |
| "Khufu ke naam"                 | **P23** inscribed granite, raking light                                                                                                                                                                                                                                                           |
| "pakka nahi jaante"             | dark pause shot, R pyramid at dusk                                                                                                                                                                                                                                                                |
| "Seedha, ghoomta, andar chhupa" | **MG-14 THREE THEORIES:** the same realistic pyramid, three ramps built in stone and sand, 1.5 s each, `STRAIGHT`, `SPIRAL`, `INTERNAL`, tiny `theories`; **AI31** for the spiral                                                                                                                 |
| "70 percent hissa"              | **MG-15 70 PERCENT, hero moment:** cutaway pyramid. A light plane rises from the base and stops at one third of the height. Stone below glows gold, above goes cool. `70% of the stone`, then `below ≈ 49 m`. Use the correct geometry: volume below one third of the height = 1 − (2/3)³ = 70.4% |
| "Ghulaamon ne?"                 | AI25 in a new section, dark grade                                                                                                                                                                                                                                                                 |
| "1990... ek ghoda"              | **AI33** horse and wall                                                                                                                                                                                                                                                                           |
| "kabrein"                       | small cutaway: tomb shafts below the sand, jars beside them. Respectful; no gore                                                                                                                                                                                                                  |
| "roti aur beer"                 | **AI34** bakery                                                                                                                                                                                                                                                                                   |
| "20,000 log"                    | **AI35** town at dusk, lights appear in waves, `≈ 20,000 people`                                                                                                                                                                                                                                  |
| "kuch chhupa hai"               | **AI32** cutaway; one area stays black                                                                                                                                                                                                                                                            |

### PART 6: The hidden void and the ending (about 6:25 to 7:50)

| Cue                                   | Picture                                                                                                                                                                     |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| "2017... cosmic rays"                 | **AI36**, then **MG-16 MUON SCAN:** cutaway pyramid on background E. Fine particle tracks pass through, detectors below build up a brightness image, a bright patch appears |
| "Grand Gallery ke upar"               | **P26** real Grand Gallery as a parallax push                                                                                                                               |
| "30 metre... Big Void"                | the void glows softly in the cutaway above the gallery, `BIG VOID`, `30 m or more`; **AI37**                                                                                |
| "6 millimetre patla camera"           | thin camera beside a finger for scale, then **AI38**                                                                                                                        |
| "9 metre lamba corridor"              | AI38 best frame, `9 m`, then **P27** the entrance                                                                                                                           |
| "November 2026... awaaz ki lehron"    | soft sound waves pass through the cutaway and return; the void stays dark. No claim about its contents                                                                      |
| "koi nahi jaanta"                     | black space, dust only, 1.5 s, no text                                                                                                                                      |
| "230 metre... 1 degree ke 10ve hisse" | **AI39**, then a top view: the base square laid over a compass from real satellite imagery. The error line is magnified, `< 0.1°`                                           |
| "Raja Khufu ne 146 metre"             | best R drone or AI01 in a new section                                                                                                                                       |
| "sirf 7.5 centimetre"                 | **P29 and P30** the real statuette, then **AI40** figurine in a palm, `7.5 cm`. Contrast: giant pyramid, tiny king                                                          |
| "Aur Merer?"                          | **AI41** Merer by the sea                                                                                                                                                   |
| "diary suna rahi hai"                 | papyrus fragments drift together and become the Nile seen from above                                                                                                        |
| "Pyramid aliens ne nahi banaya"       | R people at Giza, then AI05 in a new section                                                                                                                                |
| "har subah uthkar kaam par"           | **AI42** golden silhouettes                                                                                                                                                 |
| "Comment... subscribe"                | calm end scene: pyramid at dawn, small elegant subscribe button and `Fact TR`. Silent. Ends within 1 s after the voice                                                      |

### AI clips by content

01 white pyramid at sunrise. 02 pen on papyrus. 03 view from a boat to the pyramid. 04 brown to white pyramid. 05 building site aerial. 06 block pushed into place. 07 Red Sea desert coast. 08 brush reveals papyrus. 09 cave entrance. 10 Merer at the dock from behind. 11 underground Tura quarry. 12 block loaded on a boat. 13 boats on the Nile. 14 riverbank at night. 15 city becomes river. 16 ground cutaway with drill. 17 pollen. 18 split water shot with reeds. 19 pyramid harbour. 20 Nile flood. 21 polished casing stones. 22 Giza quarry. 23 copper chisel. 24 huge granite beam. 25 men pulling ropes. 26 water on sand. 27 sledge stuck in dry sand. 28 looking up at the pyramid. 29 Hatnub ramp. 30 rope around post. 31 spiral ramp. 32 pyramid cutaway. 33 horse and buried wall. 34 bakery. 35 workers' town at dusk. 36 cosmic rays. 37 passage into the void. 38 endoscope view. 39 surveyors under stars. 40 figurine in palm. 41 Merer by the sea. 42 farewell aerial.

---

## 9. FULL VOICEOVER SCRIPT (for alignment only, never shown on screen)

### Part 1

```
इस pyramid को बनाने में शामिल 1 आदमी की diary मिल चुकी है।
असली diary. 4,500 साल पुरानी।

उसमें ना कोई जादू लिखा है, ना कोई alien. लिखा है... आज कहाँ गए, क्या ढोया, और रात कहाँ बिताई।

और जिस pyramid के लिए वो काम कर रहा था, वो आज जैसा भूरा नहीं था। वो सफ़ेद था। चिकना। धूप में चमकता हुआ।

ये है Egypt. Cairo के बिल्कुल पास, Giza. और ये है Great Pyramid, राजा Khufu का मक़बरा।

ऊँचाई, 146 metre. लगभग 23 लाख पत्थर। कुल वज़न, क़रीब 60 लाख टन।
और बनाने वालों के पास ना लोहे के औज़ार थे, ना crane, ना कोई engine.

अब ज़रा हिसाब देखिए। अगर काम 26 साल चला, तो हर दिन लगभग 240 पत्थर लगाने पड़ते।
10 घंटे का दिन मान लें... तो हर 2.5 minute में 1 पत्थर। पूरे 26 साल तक।

ये हुआ कैसे?

इसका सबसे बड़ा सुराग़ pyramid के अंदर नहीं मिला। वो मिला Cairo से 200 kilometre दूर। समुंदर के किनारे। रेत के नीचे।
```

### Part 2

```
12 March 2013. जगह, Wadi al-Jarf. Red Sea का सुनसान किनारा।

Archaeologist Pierre Tallet की team, चट्टान में कटी पुरानी गुफाओं के पास खुदाई कर रही है। तभी रेत में 6 छोटे टुकड़े दिखते हैं।
Papyrus. यानी उस ज़माने का काग़ज़।

1 महीने के अंदर 1,000 से ज़्यादा टुकड़े निकल आते हैं। इतने पुराने लिखे हुए papyrus दुनिया में पहले कभी नहीं मिले थे।

और लिखने वाले का नाम था... Merer.

Merer राजा नहीं था। पुजारी भी नहीं। वो एक inspector था, लगभग 40 नाविकों की team का leader. और उसकी diary किसी truck driver की logbook जैसी लगती है।

दिन 25. Team ने दिन भर Tura में पत्थर खींचे। रात वहीं गुज़ारी।
दिन 26. नाव पत्थर से भरी, और सफ़र शुरू।
दिन 27. मंज़िल आ गई। उस जगह का नाम लिखा है, Akhet-Khufu. मतलब, Khufu का horizon.
यही Great Pyramid का असली नाम था।
दिन 28. सुबह होते ही नाव वापस Tura.

ना कोई राज़, ना कोई शान। बस duty.

लेकिन map पर एक बड़ी गड़बड़ है। आज Nile नदी इस harbour वाली जगह से 7 kilometre से ज़्यादा दूर बहती है।
तो फिर पत्थर से भरी नाव, pyramid तक पहुँची कैसे?
```

### Part 3

```
जवाब आज के शहर के नीचे दबा था।

Giza के पास, scientists ने ज़मीन में गहरे छेद किए, और मिट्टी के 5 लंबे नमूने निकाले। उस मिट्टी में हज़ारों साल पुराने pollen थे। यानी पौधों के बारीक कण।

और कुछ pollen उन पौधों के थे, जो सिर्फ़ पानी के किनारे उगते हैं।

मतलब साफ़ था। जहाँ आज सड़कें और buildings हैं, वहाँ कभी Nile की एक पूरी शाखा बहती थी। आज उसे Khufu branch कहते हैं।

नदी ख़ुद pyramid के दरवाज़े तक आती थी। और वहाँ एक harbour भी था।

उस harbour का अफ़सर कौन था? उसका नाम भी Merer की diary में है। Ankhhaf. राजा Khufu का सौतेला भाई। और उसका चेहरा आज भी देखा जा सकता है, Boston के एक museum में।

अंदाज़ा है कि Merer की team 1 चक्कर में क़रीब 30 पत्थर लाती थी। हर पत्थर, 2 से 3 टन। महीने में लगभग 200 पत्थर।

और diary के महीने देखिए। July से November. ठीक वही वक़्त, जब Nile में बाढ़ आती थी और पानी सबसे ऊपर होता था।
जिस बाढ़ से लोग डरते हैं, Egypt ने उसी को highway बना दिया।

लेकिन यहाँ कहानी पलटती है। Merer के पत्थर संभवतः सिर्फ़ बाहर की सफ़ेद परत के लिए थे।
तो अंदर के लाखों पत्थर कहाँ से आए? और वो पत्थर कैसे आए, जो अकेले 80 टन तक के थे?
```

### Part 4

```
ज़्यादातर पत्थर दूर से आए ही नहीं।
वो pyramid से कुछ सौ metre दूर, उसी पठार से काटे गए। जिस ज़मीन पर pyramid खड़ा है, उसका बड़ा हिस्सा उसी ज़मीन से निकला है।

औज़ार? ताँबे की छेनी, लकड़ी, और सख़्त पत्थर के हथौड़े।

लेकिन pyramid के बीच में है King's Chamber. और उसकी छत granite की है। वहाँ के पत्थर 25 से 80 टन तक के हैं। 80 टन, यानी लगभग 13 हाथी। एक ही पत्थर में।

ये granite आया Aswan से। लगभग 800 kilometre दूर।

नदी पर नाव थी। लेकिन रेत पर?

इसका जवाब शायद एक पुरानी दीवार पर बना हुआ था। इस तस्वीर में 172 लोग एक विशाल मूर्ति को खींच रहे हैं। और सबसे आगे, एक आदमी रेत पर पानी डाल रहा है।

बरसों तक कई experts ने माना कि ये कोई पूजा की रस्म है।

फिर 2014 में, Amsterdam की एक lab ने यही test किया। सूखी रेत sledge के आगे ढेर बना देती है। लेकिन सही मात्रा में गीली रेत सख़्त हो जाती है... और खींचने की ताक़त आधी लगती है।

1 घड़ा पानी। और आधी मेहनत ग़ायब।

ये तस्वीर pyramid से कई सौ साल बाद की है। इसलिए ये पक्का सबूत नहीं, एक मज़बूत सुराग़ है।

अब पत्थर pyramid के नीचे पहुँच गया। असली मुश्किल अब शुरू होती है। इसे 146 metre ऊपर कौन ले जाएगा?
```

### Part 5

```
2018. Hatnub, Egypt की एक पुरानी पत्थर की खदान।

यहाँ मिला एक ढलान वाला रास्ता। दोनों तरफ़ सीढ़ियाँ, और लकड़ी के मोटे खंभों के गड्ढे। चढ़ाई, 20 percent से भी ज़्यादा।

Idea कमाल का है। रस्सी खंभे से घूमती है। लोग नीचे की तरफ़ खींचते हैं... और पत्थर ऊपर चढ़ता है।
और वहाँ राजा Khufu के नाम के निशान भी मिले।

तो क्या pyramid ऐसे ही बना? सच ये है, कि हम पक्का नहीं जानते। ये ramp एक खदान में मिला, pyramid पर नहीं।
सीधा ramp, घूमता हुआ ramp, या अंदर छुपा ramp... बहस आज भी चल रही है।

लेकिन geometry का एक राज़ काम आसान कर देता है।
Pyramid नीचे से चौड़ा है। इसलिए उसका लगभग 70 percent हिस्सा, सिर्फ़ नीचे की 1 तिहाई ऊँचाई में है।
यानी ज़्यादातर पत्थर 50 metre से ऊपर गए ही नहीं।

और ये सब किया किसने? ग़ुलामों ने?

1990 में Giza के पास, एक घोड़ा ज़मीन में दबी दीवार से टकराया। नीचे क़ब्रें थीं। Pyramid बनाने वालों की क़ब्रें।
बाद में वहाँ ऐसी मटकियाँ भी मिलीं, जिनमें कभी रोटी और beer रखी गई थी। अगले जनम के सफ़र के लिए।

ग़ुलामों को राजा के इतने पास, इज़्ज़त से नहीं दफ़नाया जाता।
अंदाज़ा है कि एक वक़्त में क़रीब 20,000 लोग यहाँ थे। उनके लिए bakery थी, खाना था, पूरा शहर था।

लेकिन जो चीज़ उन्होंने बनाई... उसके अंदर आज भी कुछ छुपा है।
```

### Part 6

```
2017. Scientists ने pyramid को बिना छुए, उसके आर-पार देखा।
अंतरिक्ष से आने वाली cosmic rays की मदद से।

और Grand Gallery के ऊपर कुछ ऐसा दिखा, जो किसी नक़्शे में नहीं था। कम से कम 30 metre लंबी ख़ाली जगह। नाम रखा गया, Big Void.

2023 में एक और राज़ खुला। सिर्फ़ 6 millimetre पतला camera पत्थर के बीच से अंदर गया। सामने था, 9 metre लंबा corridor. 4,500 साल से बंद।

और November 2026 में, Big Void को आवाज़ की लहरों से जाँचने का नया दौर शुरू हुआ है। उसके अंदर क्या है, या कुछ है भी या नहीं... ये अभी कोई नहीं जानता।

और जिन्होंने इसे बनाया, उनकी सफ़ाई देखिए। 230 metre लंबी हर side, north, south, east और west से इतनी सही मिलती है, कि फ़र्क़ 1 degree के 10वें हिस्से से भी कम है। बिना compass के।

अब आख़िरी बात।
राजा Khufu ने 146 metre का pyramid बनवाया, ताकि दुनिया उसे कभी ना भूले।
आज उसकी जो 1 पूरी मूर्ति बची है, वो सिर्फ़ 7.5 centimetre की है। आपकी उँगली जितनी।

और Merer? उसने अमर होने की कोशिश ही नहीं की। उसने बस रोज़ का हिसाब लिखा।
4,500 साल बाद, राजा के pyramid की कहानी हमें उसी की diary सुना रही है।

Pyramid aliens ने नहीं बनाया। उन्होंने बनाया, जो हर सुबह उठकर काम पर जाते थे।

आपको क्या लगता है, Big Void के अंदर क्या होगा? Comment में लिखिए। और ऐसी ही असली कहानियों के लिए, Fact TR को subscribe कीजिए।
```

---

## 10. REAL PHOTOS (Wikimedia Commons)

All begin with `https://commons.wikimedia.org/wiki/`

```
P1   File:ISS-32_Pyramids_at_Giza,_Egypt.jpg
P2   File:The_Great_Pyramid_of_Giza_(Pyramid_of_Cheops_or_Khufu)_(14793442184).jpg
P3   File:The_Great_Pyramid_of_Giza_(Pyramid_of_Cheops_or_Khufu)_(14823042753).jpg
P4   File:Great_Pyramid_of_Giza_2010_from_south.jpg
P5   File:Giza_Great_Pyramid_of_Khufu_(9793885004).jpg
P6   Category:Satellite_pictures_of_Giza_pyramid_complex
P7   File:A_view_of_Tura_on_the_Nile_River.jpg
P8   File:Quarry_chambers_of_Masara_whence_came_the_blocks_for_the_Great_Pyramid,_Egypt._(30)_(1904)_-_front_-_TIMEA.jpg
P9   File:Egypt,_Mokattam_Hills,_A_Quarry,_Cairo.jpg
P10  File:Lepsius-Projekt_tw_1-1-52_Tourah.jpg
P11  File:ISS067-E-153828_-_View_of_Egypt.jpg
P12  File:Egypt._Village_and_pyramids_during_the_flood-time._ca._189-_LCCN2001705532.jpg
P13  File:WEBSTER(1830)_2.011_OVERFLOW_OF_THE_NILE._VIEWFROM_THE_PYRAMIDS,_LOOKING_TOWARDS_CAIRO.jpg
P14  File:EGYPT._-_Pyramids_during_the_inundation_(n.d.)_-_front_-_TIMEA.jpg
P15  File:Pyramids_of_Gizeh,_The_Great_Pyramid_03839u.jpg
P16  Category:Nile_flood_in_Giza   (the ca. 1937 Matson photo, and spare flood photos)
P17  File:Bust_of_Prince_Ankhhaf_Boston.jpg
P18  File:Ankhaef_Boston_04.jpg
P19  File:Giza_pyramids_and_Khufu_boat_pit.jpg
P20  File:Cheops-Pyramide_Schiffsmuseum.JPG
P21  File:Khufu_Pyramid_-_King's_Chamber.jpg
P22  File:Colosse-djéhoutihétep2.jpg
P23  File:GraniteSlabWithNameOfKhufu-BritishMuseum-August19-08.jpg
P24  File:View_from_tomb_Giza_1881.jpg
P25  File:Giza_Pyramid_Complex_(31956428707).jpg
P26  File:Great_Pyramid_of_Giza_Grand_Gallery.jpg
P27  File:Pyramid_of_Khufu_-_Entrance.jpg
P28  File:The_Entrance_to_Great_Pyramid_by_Boston_Public_Library.jpg
P29  File:Khufu.JPG
P30  File:Ivory_statuette_of_Khufu_from_Abydos,_2551-2528_BCE;_Egyptian_Museum,_Cairo_(1).jpg
```

Use photos not named in section 8 (P1, P3, P5, P8 to P11, P15, P16, P19, P20, P24, P25, P28) where the narration fits them: quarry photos in Parts 2 and 4, old Giza photos in Parts 3 and 5, space photos inside the map zoom. Use at least 20 photos in total.

**Facts for on-screen text.** Only use numbers that are in the script. Do not add new facts, dates or quotes.

---

## 11. EXPORT

- 1920 x 1080, 30 fps, H.264 High, yuv420p, BT.709.
- Two-pass or CRF 17 to 18 with **maxrate 7 Mbps, bufsize 14 Mbps**. An 8-minute video then stays under about 440 MB.
- Audio: the voiceover only, AAC 320 kbps, 48 kHz. Loudness may be normalised to about -14 LUFS, true peak below -1 dB. No other change.
- Upscale small sources with a good scaler, and denoise lightly. Place low-resolution footage in a frame instead of stretching it to full screen.
- Output: `Fact_TR_Great_Pyramid_FINAL.mp4` and `credits.txt`.

---

## 12. WORK ORDER

1. Check the assets, then make `assets.json`.
2. Transcribe and align, then make `timing.json`.
3. Make `shotlist.json`.
4. Build the quality-gate scene MG-12 and the Giza map zoom MG-02. Improve both until they are excellent.
5. Render the **first 60 seconds** at full quality and send them to the client as a preview. If the client is there, wait for a yes. If not, continue.
6. Build all Parts, then render the full video.
7. Check it with section 13, fix the problems and render again.

## 13. CHECK BEFORE DELIVERY

Extract one frame per second from the final MP4 and **look at all of them** as contact sheets. Fix anything that fails:

- [ ] The video is as long as the MP3 (plus at most 1 s), and no part is black or empty
- [ ] 20 random cue words checked: picture and label are on the word
- [ ] Only the voice can be heard. No music, no text sounds, no clip audio
- [ ] No subtitles. No Hindi text on screen
- [ ] No real video shot over 3 s. No AI shot over 4 s
- [ ] No repeated clip section
- [ ] No text over 76 px, none on screen over 2 s (map names excepted)
- [ ] Every 2-second window contains a visible change
- [ ] Every map is sharp at the end of its zoom, and its thick marker is in the right place
- [ ] No graphic looks flat, cartoonish or like a template
- [ ] No plain background anywhere
- [ ] Colours match between AI, real video, photos and graphics
- [ ] All text is spelled correctly, inside the safe area and not overlapping
- [ ] The "Fact TR" watermark is visible throughout
- [ ] File is under 500 MB and plays from start to end

Then report in Bangla, briefly: file size, duration, which assets were missing or rejected, and what you used in their place.
