# Animation patterns: how Demon Slayer does it, and what we take from it

Status: researched and applied once (FX test 01). Session 2, 2026-12-08.

This file answers three questions: how the Demon Slayer anime is made, which of its patterns can be reused, and what our own version looks like. The manga side is in `02_manga/MANGA_PATTERNS.md`.

## How this was studied

1. **Staff statements.** Interviews with ufotable's director of photography, 3D director and the series producer, read in full (sources at the end).
2. **The frames themselves.** Six clips of the TV series (80.7 seconds in total) were decoded frame by frame with `03_anime/tools/frame_study.py`. For every frame the tool measures how much the picture changed, how bright and how colourful it is, and it lays the frames out as contact sheets for reading.

Limits, so nothing here is taken for more than it is:

- The clips are the show's best action cuts. They describe the peaks, not an average scene.
- The tool counts finished pictures. A camera move, a shake or a light change makes a new picture even when the drawing underneath is held, so "pictures per second" is an upper limit on drawings per second.
- "Flash events" are found by a simple rule (a short run of frames whose brightness or colourfulness breaks from the frames before). It is a detector written for this study, not an industry definition.
- How ufotable gives its effect drawings their texture after the animator draws them is not described in the sources read. That step is still unknown.
- The clips and contact sheets are other people's copyrighted work. They are kept in `_work/research_cache/` on the desktop and are not in the repository.

## 1. What the staff say

| # | Statement | Source |
| --- | --- | --- |
| S1 | Direction, drawing, backgrounds and 3DCG are almost all done in-house, on one main production line, with the departments sitting next to each other. | Autodesk 2020 |
| S2 | The look is settled with test footage before production. For Water Breathing the brief was "ukiyo-e, from the impression of the manga". The 3D director studied woodblock prints, built many versions of a test, and the directors chose one. Then they decided piece by piece what would be drawn and what would be CG. | Autodesk 2020 |
| S3 | "The water breathing technique, particularly the waves within the attack when it is released, is all composed of hand-drawn elements. There is a little 3DCG in the final composite." Also: "even the CG elements in Demon Slayer are all derived from work that is drawn by hand." | Producer Yuma Takahashi, ANN 2019 |
| S4 | Character emotion and movement are drawn by hand because nothing else is as precise. The digital team's job is to take load off the animators so they can spend themselves on the cuts that need them. | Autodesk 2020 |
| S5 | Consistency is engineered. The triangles on Zenitsu's coat are numbered so they do not appear and vanish between drawings. The animation directors wrote manuals for drawing Nezuko's kimono. Most buildings are modelled first so that every animator draws the same place from the same perspective. | Autodesk 2020 |
| S6 | Episode 1 took about a year. As later cuts got better, the earlier ones were redone to match: "cut 100 is better, so bring the first 99 up to cut 100". A new kind of shot needs one to two months of tests before it enters production. | Autodesk 2020 |
| S7 | "If you do the lighting correctly, the characters will blend into the backgrounds no matter what style they're drawn in." Shadows get "a complex array of gradients ... so that you can feel another space in the depth of the darkness", and even bright scenes keep a corner the light does not reach. | Yuichi Terao, ANN 2018 |
| S8 | "The more you strive for realism, the more contrived it appears." The aim is to exaggerate the beauty in a shot, not to copy reality. | Yuichi Terao, ANN 2018 |
| S9 | The biggest challenge was carrying the manga artist's own line and expressions into motion. The aim was "the best Demon Slayer", not new technology. | Yuma Takahashi, ANN 2019 |
| S10 | Advice to newcomers: rebuild a scene you love, compare it with the original, find what differs, and repeat. | Kazuki Nishiwaki, Autodesk 2020 |

S10 is the method of this file.

## 2. What the frames show

Six clips, measured:

| Clip | From | Length | Pictures per second | On ones | On twos | On threes | Held 9 frames or more |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [239286](https://www.sakugabooru.com/post/show/239286) water | Opening | 3.0 s | 20.3 | 69% | 31% | 0% | 0% |
| [239290](https://www.sakugabooru.com/post/show/239290) water | Opening | 4.5 s | 20.2 | 69% | 31% | 0% | 0% |
| [239289](https://www.sakugabooru.com/post/show/239289) thunder | Opening | 4.7 s | 21.8 | 84% | 12% | 0% | 0% |
| [87619](https://www.sakugabooru.com/post/show/87619) fire | Episode 25 | 10.6 s | 16.9 | 56% | 16% | 19% | 9% |
| [236066](https://www.sakugabooru.com/post/show/236066) thunder | Episode 12 | 19.9 s | 15.9 | 52% | 26% | 1% | 20% |
| [117031](https://www.sakugabooru.com/post/show/117031) fire | Episode 19 | 38.0 s | 17.9 | 57% | 34% | 1% | 8% |

Percentages are shares of screen time. Frame numbers below refer to the episode 19 clip unless another clip is named.

- **F1. The picture changes 16 to 22 times a second, but the effect drawings are on twos.** In the big fire burst (frames 276 to 295) the flame is redrawn every second frame. Between drawings only the light and the camera move a little.
- **F2. Stillness is used on purpose.** In the three longer sequences 8% to 20% of the time is one picture held for nine frames or more. The close-up before the first burst is held for 16 frames (174 to 189). In episode 12 a wide shot is held for 12 frames (192 to 203) before the flash.
- **F3. Flash frames are short.** 44 were found. 18 last a single frame and 32 of the 44 last three frames or fewer. Kinds seen: a pure black frame (347, 696), a pure white frame (688, 717; episode 12 frame 206), a flat colour filling the screen for four frames (198 to 201), an inverted palette (episode 12 frame 204), and line art on flat red (361).
- **F4. At the peak the palette collapses.** In nine peak frames, three colours cover 55% to 75% of the picture, all from one hue family: crimson, white and pink, or red and black.
- **F5. Effects are flat shapes.** Fire: two flat colours with a soft edge and no outline, in hooked, clawed tongues. Water: three blues in bands that follow the flow, white foam in rounded lobes, scattered dots of spray, and a black outline, as in a woodblock print.
- **F6. A strike starts as a hairline.** A thin bright line on black (697), a thin arc drawn on along the path of the blade (opening, thunder clip, frames 75 to 93), a few drops at the blade (opening, water clip, frames 0 to 6). Then it grows on ones.
- **F7. The effect takes over the frame.** It grows until nothing else is visible, and that full frame is used as the cut to the next shot (opening, water clip, frames 26 to 32).
- **F8. At the peak the character becomes a shape.** A dark silhouette in front of the burst (272 to 296), a face repainted in the effect's colours (264 to 267), the sword as a pure black bar across the burst (698 to 713).
- **F9. The background goes dark and grey when the effect arrives**, so the effect is the only saturated thing on screen.
- **F10. After the loudest frame comes the quietest shot.** Wide, dark, the character tiny, embers drifting, the picture held (732 to 737).
- **F11. One sequence, frame by frame (174 to 223):** hold for 16 frames, a dark frame with thin bright lines held for 5, growth on ones for 3, a flat red screen for 4, then two-colour drawings on twos.

## 3. The rules we take

| # | Rule | From |
| --- | --- | --- |
| R1 | Decide the look with tests before making shots. | S2, S6 |
| R2 | Characters carry the feeling, so character art is never left to chance. Tools exist to serve the drawing. | S3, S4 |
| R3 | One light per shot. Character, background and effect share the same key colour, and the character's rim light takes the colour of the effect. | S7, F8 |
| R4 | Darkness has depth. Shadows are two or three tones, never one flat black, and every shot keeps a corner the light does not reach. | S7 |
| R5 | Saturation is a budget. Backgrounds are dark and muted when an effect is on screen. At the peak, three colours carry most of the frame. | F4, F9 |
| R6 | Effects are drawings: flat fills, at most three tones of one hue plus white and black. Only the glow is soft. | F5, S3 |
| R7 | Timing is mixed, never uniform. Effect drawings on twos, bursts and smears on ones, quiet acting on threes. Camera, shake and light may move on every frame. | F1, Wave Motion Cannon |
| R8 | Hold before the hit: 12 frames or more of complete stillness before a major one (the two measured were 12 and 16), never fewer than six. | F2, F11 |
| R9 | Punctuate with flash frames of one to three frames: black, white, a flat colour, or an inverted palette. | F3 |
| R10 | Start thin, end full. A strike begins as a hairline along the path of the action, grows on ones, and may fill the frame. | F6, F7 |
| R11 | At the peak the character or the weapon becomes a silhouette, or is repainted in the effect's colours. | F8 |
| R12 | After the loudest frame, the quietest shot: wide, dark, still. | F10 |
| R13 | Consistency is built, not hoped for: model sheets, numbered details, and redoing early shots to match the best later one. | S5, S6 |

## 4. House rules (the author's decisions, session 2)

**Pure 2D.** Everything in the picture is a 2D drawing or a 2D painted background. No 3D-rendered character, creature, vehicle, effect or background appears on screen. This is the one place where we deliberately do not follow Demon Slayer, which uses 3D backgrounds and some CG elements. Depth comes from flat layers that slide at different speeds, and from pans and zooms.

**No CG look.** What makes computer animation read as computer animation, and the rule against each:

| Tell-tale sign | Our rule |
| --- | --- |
| Movement that is "weightless, over-smooth and fake" (ANN Answerman 2016) | Drawings are held. Nothing is interpolated smoothly across all 24 frames (R7). |
| One frame rate for everything, which "just looks choppy" (same source) | The rate changes with the action, and different elements may run at different rates (R7). |
| Effects made of thousands of simulated particles | Effects are a handful of drawn shapes (R6). |
| Shading that is computed | Shadow shapes are designed: two tones on characters, as on the character sheet. |

**Consistency.**

1. Nothing is animated before the character sheet and the colour model are approved.
2. Every shot starts from approved key art. Movement comes from separate layers of that art (eyes, mouth, hair, cloth, effects), not from redrawing the character on every frame.
3. Where real drawn movement is needed, the key poses are made and approved first. In-between drawings are only ever made between two approved keys.
4. AI video is allowed only as in-betweening between approved keys. Its output is cut down to twos or threes and checked frame by frame: colours against the colour model, the face against the sheet, no morphing, no shimmering detail. A shot that fails is rebuilt as layered limited animation.
5. Every finished shot is measured with `03_anime/tools/frame_study.py` (holds really hold, the drawing rate is what the shot list says, the palette is within budget).
6. At the end all shots are viewed together and the weakest are redone to match the best (R13).

## 5. Our own effect: the command

Demon Slayer took its effects from woodblock prints, which belong to its period. This story is "the magic of science", so its effects are taken from the pictures physics makes.

| Motif | Where it comes from | How it is drawn |
| --- | --- | --- |
| The cell | A black hole | A flat black disc, never shaded: "a hole, not a ball". A thin rim of bent light, violet into crimson. |
| Fuel | Manga focus lines, with the meaning reversed | Wedges of the room's own light travel inward and turn from cyan to violet. The room dims in steps. |
| Formula | Blackboard notation | Real equations appear where another story would draw a magic circle: `E = hν`, `λ = h / p`, `α = 4GM / c²b`, `∇²Φ = 4πGρ`. |
| Spiral arms | Galaxies and accretion discs ("a living galactic cell") | Violet bands along a logarithmic spiral, the outer edge broken into claws like the crest of a woodblock wave. |
| Tracks | Bubble chamber photographs | Rows of ink dots that end in tightening spirals, often in pairs that curl opposite ways. |
| Beta flash | Manga | Black focus lines closing in from the edges of the frame. |
| Speckle | The Black Clover colour pages | Scattered ink dots around the energy. |

**The signature.** In Demon Slayer the effect flows out along the blade. Here light flows in before anything flows out: every command first eats the light around it. That follows from the story's own rule (Command = Formula + Fuel + Signal) and it gives every command the same seven beats:

1. Signal: his eyes change and the marks spread.
2. Fuel: the light is pulled in and the room dims.
3. Formula: the notation appears.
4. Hold: stillness in the dark (R8).
5. Ignition: a hairline ring, growth on ones, a flat colour flood (R9, R10).
6. Release: the effect itself, in drawings on twos (R6, R7).
7. Aftermath: dark and quiet while the light returns (R12).

**Colour code (proposal).** The colour tells who gave the command: machines are cyan, Hiyugo is violet with crimson, and the thing in Reactor 3 is white and orange.

## 6. FX test 01: command ignition

The first application of the rules. It is drawn entirely by code as flat 2D shapes, with no character in it. It tests timing and shape language. It is not final art.

![Key frames of FX test 01](fx_tests/fx_test_01_command_ignition_sheet.png)

- Animation: `03_anime/fx_tests/fx_test_01_command_ignition.webp` (960 x 540, 114 frames, 4.75 seconds, 24 frames per second)
- Key frames: `03_anime/fx_tests/fx_test_01_command_ignition_sheet.png`
- Source: `03_anime/fx/fx_test_01_command_ignition.py`, shapes in `03_anime/fx/fx2d.py`. Rebuild with `python 03_anime/fx/fx_test_01_command_ignition.py` (needs Pillow and NumPy).

| Beat | Frames | What happens | Rules |
| --- | --- | --- | --- |
| Idle | 0 to 17 | The cell at rest in the lit hall. Its rim is redrawn on threes. | R7 |
| Fuel | 18 to 41 | Focus lines travel inward on twos. The hall dims in four steps. Formulas appear. | R5, R7 |
| Hold | 42 to 53 | One drawing, held twelve frames, in the dark. | R8 |
| Line | 54 | A hairline ring on pure black. | R10 |
| Grow | 55 to 57 | Three drawings on ones. | R10 |
| Flood | 58 to 60 | Flat violet fills the frame, with the cell as a black hole in it. | R9 |
| Release | 61 to 80 | Ten drawings on twos in white, violet, crimson and black. The picture is shaken on ones for the first nine frames. | R6, R7, R11 |
| White, black | 81, 82 | One frame each. | R9 |
| Aftermath | 83 to 113 | Dark hall, embers on twos, the lights return in steps. | R12 |

Checked with the same tool as the reference clips: the fuel beat is twelve pictures of two frames each, the hold is one picture for twelve frames, and at the peaks three colours cover 73% to 97% of the frame.

## 7. Still to study

- How the effect drawings get their texture after they are drawn.
- Quiet scenes: acting, lip movement and how long ordinary shots hold. The six clips are all action.
- Sound: how the effects are cut to the picture.
- A second test with a character in it, once the character sheet exists.

## Sources

Read in full:

- Autodesk AREA JAPAN, interview with Yuichi Terao and Kazuki Nishiwaki of ufotable on making Demon Slayer, 2020-09-30: [part 1](https://area.autodesk.jp/case/animation/kimetsu-01/), [part 2](https://area.autodesk.jp/case/animation/kimetsu-02/) (Japanese)
- Anime News Network, [Interview: Yuichi Terao, Chief of Ufotable's Digital Team](https://www.animenewsnetwork.com/feature/2018-01-10/interview-yuichi-terao-chief-of-ufotable-digital-team/.125658), January 2018
- Anime News Network, [Interview: Demon Slayer producer Yuma Takahashi](https://www.animenewsnetwork.com/feature/2019-08-28/interview-demon-slayer-producer-yuma-takahashi/.149177), August 2019
- Anime News Network, Answerman, [Why Does CG Anime Have Such Low Frame Rates?](https://www.animenewsnetwork.com/answerman/2016-01-13/.97503), January 2016

Read in part:

- Sakuga Blog, [Ufotable's 20th Anniversary](https://blog.sakugabooru.com/2020/11/13/ufotables-20th-anniversary-a-tale-of-wild-but-meticulous-growth/), 2020-11-13, and its [glossary entry on impact frames](https://blog.sakugabooru.com/glossary/impact-frames/)
- Wave Motion Cannon, [An Introduction to Framerate Modulation](https://wavemotioncannon.com/2016/12/31/an-introduction-to-framerate-modulation/), 2016-12-31

Clips measured: the six Sakugabooru posts linked in section 2.

Named by a search but not read yet: the Guilty Gear Xrd conference talk on making 3D look hand-drawn, the Japanese Wikipedia article on anime photography (撮影), and the Clip Studio course on photography effects.
