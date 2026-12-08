# Trailer plan

Status: draft 1 (session 2, 2026-12-08). The trailer is the current goal. It shows scenes from the whole story in `01_story/STORYLINE.md`, so that storyline has to be approved first.

## What the references show

The author's four links were checked through the still previews YouTube publishes for each video (one still every 1 to 20 seconds). Motion, sound and narration could not be studied this way, and the captions could not be read.

| Reference | What the stills show |
| --- | --- |
| Mobile Suit Gundam RG XARX-ZERO, teaser (88 s) | Logos, then wide shots that set the world. Short text cards between scenes carry the premise. The cast is introduced one face at a time. Then fast action, staff names, the hero reveal, and the title last. |
| Suzume, official trailer 2 (154 s) | A calm opening on the heroine and wide, bright scenery. Then the mystery, the threat in the sky, the journey as a montage, flashes of the climax, and the title with the date. Almost every shot has a visible light source and a detailed background. |
| Pokémon: Wild Card, teaser (50 s) | One object coming slowly out of the dark for a third of the running time, one white flash, a glimpse of a figure, glowing eyes on black, then the logo. A teaser can be this simple. |
| "How I Animate a Scene from Beginning to End" (animator Dong Chang) | Small rough pose sketches, a layout frame, a head built from a circle and cross lines, the drawing tightened in passes, a hand-filled time sheet, clean lines, then colour. |
| "How to Actually Make an Anime" | Staff numbers and years of work, and the stages in order: storyboard, layout, key animation, 2D animation. |

Two of them were then downloaded and measured frame by frame with `03_anime/tools/frame_study.py`:

| Trailer | Shots | Median shot | Shortest | Longest |
| --- | --- | --- | --- | --- |
| Gundam teaser, 88 s | 54 | 0.9 s | 0.17 s | 12.5 s |
| Suzume trailer 2, 154 s | 102 | 1.0 s | 0.21 s | 4.0 s |

A trailer cuts about once a second, with a few long holds. The cut list below is slower than that; once the scenes exist, most cuts should be split into two or three shorter ones.

Both trailers finish their pictures the way the approved close-up is finished: drawn characters with designed shadows, coloured light, and a painted background. That is the standard for every cut below.

## Shape

About 80 seconds, four parts:

1. **The world and the promise** (0 to 20 s): quiet, wide, one line of narration.
2. **The Incident** (20 to 38 s): the break, ending on the awakening.
3. **What it becomes** (38 to 68 s): the cast, the hosts, the rival, the mentor, the Galaxy. Faster cuts.
4. **The title** (68 to 80 s): one word, the logo, a last beat.

## Cut list

Times are seconds + frames. "Needs" lists what has to be designed and approved before the cut can be made.

| Cut | Time | Picture | Words and sound | From | Needs |
| --- | --- | --- | --- | --- | --- |
| T01 | 4+00 | Deep space. A headlight beam bends into a small black orb and goes out. | Silence, then a low hum. | Arc 1, first contact | The cell, a space background |
| T02 | 2+12 | Text on black: IN 3026, HUMANITY FOUND SOMETHING IN THE DARK. | | | Lettering |
| T03 | 4+00 | The containment hall, wide. Hiyugo small, from behind. Slow track-up. | N: 命令ひとつで何でも叶える――銀河の“生きた細胞”。 | Prologue C001 | Hall background, Hiyugo |
| T04 | 4+12 | Hiyugo close, looking up, a small smile. | Hiyugo: まだ数式にできていないだけの、“魔法”だ。 | Prologue C005 | Hiyugo sheet |
| T05 | 1+12 | Hard cut. The hall in red. Staff run. | Alarm. | Prologue C007 | Hall, alarm colours |
| T06 | 2+12 | His eyes, extreme close-up. The approved picture. | Heartbeat. | Prologue C008 | Approved |
| T07 | 1+12 | Black frame, white flood, burst. | Silence, then the blast. | Prologue C009 | Effects |
| T08 | 3+00 | Black. A violet point pulses. Text: THAT DAY, I DIED. | N: あの日、僕は死んだ。 | Prologue C010 | |
| T09 | 3+12 | Hiyugo after the rebirth. White hair. The eyes open and glow. Hold. | 生きろ。 | Prologue C012 | Hiyugo sheet, after state |
| T10 | 2+00 | Text: THE DARK OBEYS ANY COMMAND. | Music starts. | | Lettering |
| T11 | 3+00 | A city at night, wide. The lights go out block by block around one small figure. | | Arc 1, Fuel | City background |
| T12 | 2+00 | NOX, a small orb at his shoulder, turns to him. | NOX: 命令を。 | Arc 1 | NOX |
| T13 | 2+12 | Mio turns and sees him alive. Close on her face. | Mio: ……ヒユゴ？ | Arc 1 | Mio |
| T14 | 3+00 | Three quick cuts: a figure that cannot stop burning; a child fading into a wall; a drone caging a hospital. | | Arc 2 | Three hosts |
| T15 | 3+12 | Kaito, collar lit, cyan light, against Hiyugo, violet. The two effects meet. | | Arc 2 | Kaito, the command effect |
| T16 | 3+00 | Amagi holds up the iron rod and smiles. | Amagi: それは君を選んだんだ、ヒユゴ。 | Arc 3 | Amagi |
| T17 | 3+00 | The vehicle, tiny, heading into a sky full of stars. | | Arc 3 | Vehicle, space background |
| T18 | 3+12 | The spiral arms of the galaxy, seen as nerves. Something opens. Text: WHAT IF IT GIVES A COMMAND OF ITS OWN? | | Arc 4 | The Galaxy |
| T19 | 2+12 | Earth, a crossing. Everyone stops mid-step. | Sound cuts out. | Arc 4 | Street background |
| T20 | 3+00 | Hiyugo, marks across his face, reaches toward us. | Hiyugo: 生きろ。 | Arc 4 | Hiyugo |
| T21 | 5+00 | Title: DARK MATTER: THE MAGIC OF SCIENCE. | One hit, then silence. | | Logo |
| T22 | 2+12 | Black. A small violet rim. | NOX: ……命令、受諾。 | | NOX |

Total: 65+12 of pictures. With holds on the text cards and the title it runs to about 80 seconds.

## What has to exist first, in order

1. The storyline approved.
2. Character sheets, each to the standard of the approved close-up: Hiyugo (three states), then NOX, Mio, Kaito, Amagi.
3. Background art direction approved on one hero background, then: the hall (three lighting states), deep space, the city at night, the street.
4. The trailer storyboard drawn from this list, approved.
5. Cuts made in this order: T06 first, because it is already approved, then the other Prologue cuts, then the rest.
