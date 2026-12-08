# How studios plan and stay consistent, and the process we follow

Status: researched in session 2 (2026-12-08), after the author rejected the first manga page and the first backgrounds as "AI slop". This file records what real productions do and the order of work we now keep to.

## What studios do

| Step | What it fixes | Source |
| --- | --- | --- |
| Storyboard (絵コンテ) | Every cut: action, dialogue, timing. Which backgrounds are reused is decided here. | Studio Pablo interview |
| Character sheets (設定) | The design is made so that it can be redrawn from any angle and can move. The sheets must show how it works in different situations. | Sakuga Blog 2017 |
| Art setting (美術設定) | A line-drawn blueprint of each location, with a figure for scale. Locations are designed in enough detail that any scene can be drawn in them. | Studio Pablo; article on ufotable's art department |
| Art boards (美術ボード) | Painted colour keys for a place at each time of day. They are the sample for every background and the reference for the character colours. | Same |
| Layout (レイアウト) | Camera, perspective and where the character stands, for one cut. The background is painted from it. | Sakuga Blog 2017 |
| Key animation, corrections, in-betweens | The animation director corrects drawings back to the sheets; a chief animation director does the same across episodes. | Search summary, not read in full |
| Backgrounds | Painted from layout and art board. The art director checks and corrects every one. | Studio Pablo; ufotable article |
| Photography (撮影) | Character and background are lit as one picture. | ANN interview with Yuichi Terao |

Details worth keeping:

- **ufotable builds a simple model of each main location** from the art setting, "to unify perspective, layout and lighting, which each person sees differently". Animators and painters both work from it. (ufotable article)
- **ufotable's backgrounds changed in 2014**: still realistic, but with fewer detail lines and with fine areas painted flat, so that they read as "a picture drawn by a person, not a photograph" and make the characters stand out. One background takes half a day to a day. (Same)
- **Multi-use backgrounds**: a place that appears often is shown from the same angle. It is easier for the viewer and frees time for the important cuts. (Studio Pablo)
- **Quiet scenes are mostly still.** Measured on twelve acting clips of Demon Slayer (202 seconds): hand-drawn acting runs at 2.3 to 6.6 pictures a second, movement is on threes, and a held picture takes 28% to 76% of the time. One hold lasts 16 seconds.

## Makoto Shinkai's backgrounds (the author's reference)

From a search summary of CGWORLD's features on Weathering with You and Suzume. The articles themselves have not been read yet, so treat this as a starting list.

- Work starts from a video storyboard. Layouts come from location photographs and 3D, and the backgrounds are painted in Photoshop, in files that can pass a thousand layers.
- The director adjusts colour and light on every cut himself.
- **A defined light source in every shot**, often behind the subject, with rays, bloom and lens effects added in compositing.
- **Shadows are coloured, never grey**: deep blue and violet against warm light.
- **Reflections do the work**: wet ground, glass and metal all return the light of the scene.
- **Light is visible in the air**: dust, haze, depth that fades with distance.
- **Characters are re-lit for every shot**: rim light, and shadow colours changed to match the scene.

For our laboratory this means: choose where the light comes from before painting, let the glass column, the polished floor and the metal ribs reflect it, colour the shadows, and put light in the air.

## What an anime background measures like

Measured on 295 frames of the Suzume trailer (title cards and black frames left out), against our first set of hall backgrounds:

| | Dark | Mid-tone | Light | Average saturation |
| --- | --- | --- | --- | --- |
| Suzume trailer, median frame | 7% | 48% | 29% | 0.25 |
| Our first hall backgrounds | 52% to 72% | 14% to 37% | 8% to 14% | 0.69 to 0.92 |
| Hall background, second version | 0% | 49% | 51% | 0.11 |

The first backgrounds were mostly black and about three times too saturated: neon, not paint. Real backgrounds live in the mid-tones, with moderate colour, and keep strong colour for accents. Rules for every background from now on:

- Most of the picture is mid-tone. Dark stays under about a tenth of the frame unless the scene is at night.
- Average saturation near 0.25. Surfaces are neutral; colour comes from the light.
- Every background of one location is painted from the same set design and the same palette, so scenes agree.
- Each finished background is measured against these numbers before it is shown.

The second version is in the right range but still too pale and plain. It needs coloured shadows and a warm accent.

## How a multi-angle character sheet is made

From a search summary of tutorials for working designers (Clip Studio's Art Rocket and others); the pages have not been read in full.

- The front view is drawn first, in a neutral pose.
- **Horizontal guide lines are ruled across the whole sheet** at the top of the head, the eyes, the chin, the shoulders, the waist, the knees and the ankles. Every other view (three-quarter, side, back) is drawn between the same lines, so all features sit at the same heights.
- Proportion is fixed in head-heights.
- The head is built from a sphere with a centre line and an eye line, as in Dong Chang's video.
- The sheet also carries an expression chart, hands, a height comparison with other characters, and written notes on anything easy to get wrong, such as which side a hair parting or a mark is on.
- The colour sheet gives a base, a shadow and a highlight tone for every part.

## What went wrong in the first attempt

1. A page was built before the character and the backgrounds were approved.
2. The character was drawn in a different rendering style from panel to panel, and details of the coat changed between drawings.
3. The first backgrounds were generated without a design. The second set came from one set design and agree with each other, but they were not approved either.
4. Effects drawn by code, lettering and generated art were mixed without one art direction.

## The order of work from now on

Each step needs the author's approval before the next one starts. Nothing unapproved is published.

1. **Character model sheet**, multi-angle, drawn to the standard of the approved close-up (`02_manga/approved/hiyugo_eyes_close_up.png`).
2. **A character model trained on the approved sheet**, so that every later drawing of Hiyugo comes from the same source, and an on-model check of every drawing against the sheet.
3. **Background art direction**: one hero background of the containment hall to the lighting rules above. Then the art boards for its three lighting states.
4. **Storyboard and page thumbnails.**
5. **Final panels and shots**, made only from approved parts.
6. **Lettering and photography.**

## What exists and can be reused

- `tools/comfy.py`: drives the local image generator.
- `03_anime/sets/containment_hall.py`: the hall as one design, with layouts for any camera.
- `03_anime/tools/cel.py`: character layers, lighting and the dark matter cell.
- `03_anime/fx/fx2d.py` and `03_anime/tools/frame_study.py`.
- `02_manga/build_page_01.py`, `02_manga/build_character_sheet.py`, `03_anime/build_key_art.py`: the assembly scripts of the rejected first attempt, kept for their layout and lettering code.

## Sources

- Article on ufotable's art department (Japanese): https://note.com/morikai33/n/n348b5bb44f47
- Tokyo Otaku Mode, interview with background company Studio Pablo, vol. 1: https://otakumode.com/news/51b76057c16063b47e0196ec/The-Vital-Background-Art-Interview-with-Background-Company-Studio-Pablo-Vol-1
- Sakuga Blog, The Pre-Production of Anime #3: Design Work (2017-07-21): https://blog.sakugabooru.com/2017/07/21/the-pre-production-of-anime-3-design-work/
- Named by a search, not read yet: CGWORLD on Weathering with You (https://cgworld.jp/interview/201910-tenkinoko02.html, https://cgworld.jp/feature/201910-254-tenkige.html) and on Suzume (https://cgworld.jp/article/202303-cgw294-szmcomp.html)
- Quiet-scene clips: twelve Sakugabooru posts tagged `kimetsu_no_yaiba character_acting`, measured with `03_anime/tools/frame_study.py`
