# Manga page 1 plan: Prologue, opening colour page

Status: designed, not drawn.

This single page compresses the whole Prologue into a hook. In the finished chapter the Prologue should run about 8 to 12 pages; this page is the proof of style. There, the explosion is the last panel before a page turn and the awakening is the full page after it.

The plan was checked against the rules in `02_manga/MANGA_PATTERNS.md` (section 2). The changes from that check are marked M4, M5 and M12 below.

## Format

- Working size 2000 x 2900 px, full colour (an opening colour page, 巻頭カラー).
- Reads right to left (assumed, to be confirmed).
- English dialogue with Japanese katakana sound effects, as in the references (assumed, to be confirmed).
- Narration is Hiyugo in the first person.
- All lettering stays at least 150 px from the page edge (M12).

## Layout

Page coordinates in pixels, origin at the top left. White gutters of 18 px, black panel borders of 5 px, outer margin 40 px where a panel does not bleed.

| Panel | Area | Shape |
| --- | --- | --- |
| P1 | Top, about 30% of the page. Bleeds off the top, left and right. | (0,0) (2000,0) (2000,852) (0,892): the bottom edge slants. |
| P2 | Middle right. x 900 to 1960, from P1's edge plus the gutter down to y 1570. | Its left edge leans: x 900 at the top, 840 at the bottom. |
| P3 | Middle left, upper. x 40 to the leaning divider, down to y 1215. | |
| P4 | Middle left, lower. y 1233 to 1570. | |
| P5 | Strip across the page. x 40 to 1960, from y 1588 down to y 1800 at the left and y 1880 at the right. | Slanted bottom edge. |
| P6 | Bottom, about 36% of the page. From P5's edge plus the gutter to the bottom. Bleeds left, right and bottom. | The largest panel. |

Reading order: P1, P2, P3, P4, P5, P6.

## Panel direction

Hiyugo has charcoal hair and normal eyes in P1, P2 and P4. The white hair and the changed eyes appear for the first time in P6 (author's decision in session 2; see `CHARACTER_DESIGN.md`).

**P1. The containment hall (establishing shot).** One-point perspective down a dark navy hall, slightly low camera. In the centre a tall glass containment column lit from below, with a swarm of black orbs drifting inside in a double helix. Neon-blue light strips on floor and ceiling run to the vanishing point. Glossy floor with the column's reflection. Floating holo-screens left and right. Four or five scientists as small rim-lit silhouettes at consoles. Foreground right, small and seen from behind: Hiyugo in his lab coat, looking up at the column. Title logo at the top left. Screen label on the column: "DARK MATTER CELL / CONTAINMENT 01 / STATUS: STABLE".

**P2. Hiyugo, close.** Bust shot, three-quarter view, facing left toward the next panel. He looks up at the cells with quiet fascination: wide eyes, relaxed brows, a small smile. Cyan light on the left side of his face, the right side in shadow. Blurred lab lights behind him. Name tag at the bottom.

**P3. The alarm.** Hard cut to red. A rotating beacon, a holographic warning triangle reading "REACTOR 03 / CRITICAL", diagonal hazard stripes. A jagged loudspeaker balloon.

**P4. His eyes.** Extreme close-up of both eyes. Red light on one side, cyan on the other, the orbs reflected in his irises, one bead of sweat. He is still watching. These are his normal eyes, which makes this panel the "before" to P6.

**P5. The explosion.** A strip of white-hot light. Radial flash lines, an orange edge, black debris and breaking glass in silhouette. No words, only the sound effect across the whole strip.

**P6. The awakening.** Dark ruin, embers, low orange fire at the edges. Hiyugo from the waist up, facing us, head slightly lowered, eyes glowing crimson and violet through white hair. The coat is burned and torn. Black vein marks run down his left cheek and neck. Black orbs spiral into his chest and neck, with violet lightning and a dark violet aura behind him.

## Lettering script

Balloons are numbered in reading order. Japanese lines are the voice lines for the anime stage.

| # | Panel | Type | English (on the page) | Japanese | Romaji |
| --- | --- | --- | --- | --- | --- |
| 1 | P1 | Caption | YEAR 3031. | 西暦3031年。 | Seireki sanzen-sanjūichi-nen. |
| 2 | P1 | Caption | FIVE YEARS AGO, HUMANITY FOUND IT DRIFTING IN THE DARK BETWEEN THE STARS. | 五年前、人類は星々の狭間の闇で“それ”を見つけた。 | Go-nen mae, jinrui wa hoshiboshi no hazama no yami de "sore" o mitsuketa. |
| 3 | P1 | Caption | A LIVING CELL OF THE GALAXY, ONE THAT DOES ANYTHING IT IS COMMANDED TO. | 命令ひとつで何でも叶える――銀河の“生きた細胞”。 | Meirei hitotsu de nan demo kanaeru, ginga no "ikita saibō". |
| 4 | P2 | Hiyugo | LIGHT. HEAT. EVEN GRAVITY. GIVE IT THE RIGHT COMMAND AND IT REWRITES THEM ALL. | 光も、熱も、重力さえも。正しい命令(コマンド)さえ与えれば、全部書き換えてしまう。 | Hikari mo, netsu mo, jūryoku sae mo. Tadashii komando sae ataereba, zenbu kakikaete shimau. |
| 5 | P2 | Hiyugo | THIS ISN'T MATTER... IT'S MAGIC WE HAVEN'T FINISHED THE MATH FOR. | これは物質なんかじゃない……まだ数式にできていないだけの、“魔法”だ。 | Kore wa busshitsu nanka ja nai... mada sūshiki ni dekite inai dake no, "mahō" da. |
| 6 | P2 | Name tag | HIYUGO SHIGARAKI (15). GENIUS INVENTOR. YOUNGEST RESEARCHER OF PROJECT ABYSS. | 信楽ヒユゴ(15) 天才発明家。深淵計画(プロジェクト・アビス)最年少研究員。 | Shigaraki Hiyugo, jūgo-sai. Tensai hatsumeika. Purojekuto Abisu sainenshō kenkyūin. |
| 7 | P3 | Loudspeaker | WARNING. DARK MATTER CELL DETECTED INSIDE REACTOR 3. ALL PERSONNEL, EVACUATE IMMEDIATELY. | 警告。第三原子炉内部に暗黒物質細胞(ダークマター・セル)を検知。全職員は直ちに退避してください。 | Keikoku. Dai-san genshiro naibu ni dāku matā seru o kenchi. Zen shokuin wa tadachi ni taihi shite kudasai. |
| 8 | P4 | Off-panel shout | HIYUGO! WHAT ARE YOU DOING?! RUN!! | ヒユゴ!何してる、逃げろ!! | Hiyugo! Nani shiteru, nigero!! |
| 9 | P4 | Hiyugo, thought | ...A CELL GOT OUT? THEN WHAT COMMAND DID IT HEAR IN THERE? | ……細胞が、外に? じゃあ――あの中で、“何”を命令された? | ...Saibō ga, soto ni? Jā, ano naka de, "nani" o meirei sareta? |
| 10 | P6 | Caption | THAT DAY, I DIED. | あの日、僕は死んだ。 | Ano hi, boku wa shinda. |
| 11 | P6 | Caption | AND THE DARK OBEYED A COMMAND NO MACHINE HAD EVER GIVEN IT. | そして闇は、どんな機械も下したことのない命令に従った―― | Soshite yami wa, donna kikai mo kudashita koto no nai meirei ni shitagatta. |
| 12 | P6 | Large lettering | LIVE. | 生きろ。 | Ikiro. |
| 13 | P6 | Caption | THAT WAS THE DAY SCIENCE BECAME MAGIC. | ――科学が、魔法になった日。 | Kagaku ga, mahō ni natta hi. |

If the page gets crowded, cut line 6 first, then line 11.

## Sound effects

| Panel | Katakana | Reading | Meaning |
| --- | --- | --- | --- |
| P1 | ブゥゥゥン | buuuun | low hum of the containment column |
| P3 | ビーッ ビーッ | bii bii | alarm |
| P5 | カッ | ka | flash |
| P5 | ドォォォン | dooon | explosion |
| P6 | ドクン | dokun | heartbeat |
| P6 | バチバチ | bachi-bachi | crackling energy |
| P6 | ズズズ | zuzuzu | the cells creeping in |
| spare | ゴゴゴゴ | gogogogo | menace |

Sound effects are drawn as part of the art (M4, M5). ズズズ follows the path of the orbs spiralling into him, with the letters tilted inward. バチバチ is drawn in broken, crackling strokes. ドォォォン runs the full width of P5.

## Fonts

All in `02_manga/_fonts/`, all under the SIL Open Font License (licence texts alongside). Image models cannot letter reliably, so lettering is always a separate step.

| Font | Use |
| --- | --- |
| ComicNeue-Bold, ComicNeue-BoldItalic | Balloon dialogue, all caps |
| Bangers | Shouts, emphasis, English sound effects |
| DelaGothicOne | Heavy katakana sound effects |
| ReggaeOne | Rough or shaky katakana sound effects |
| RocknRollOne | Softer sound effects and asides |
| Anton | Title logo |
| Rajdhani-Bold, ShareTechMono | Lab screens and HUD text |
| ShipporiMinchoB1-ExtraBold | Japanese title and dramatic captions |

## Production routes

### Route A (preferred, new PC): generated panel art, lettered and assembled separately

1. Approve Hiyugo's character sheet first, so every panel has a fixed reference.
2. Generate each panel on its own at the panel's aspect ratio, holding composition with a rough sketch or depth/line guide.
3. Assemble the page with the layout above; add borders, balloons, captions and sound effects with the project fonts.

Prompt drafts below are untested starting points in tag style, to tune on the chosen model.

- Shared style: `anime coloring, flat color, cel shading, clean lineart, bold black ink shadows, dramatic lighting, manga colored page`
- Shared negative: `lowres, bad anatomy, bad hands, extra digits, text, watermark, signature, blurry, 3d, photorealistic`
- Hiyugo, every state: `1boy, solo, teenage boy, short messy hair, hair between eyes, white lab coat, high collar, black turtleneck, earpiece`
- Hiyugo before the Incident (P1, P2, P4): the tags above plus `black hair, brown eyes`
- Hiyugo commanding (P6): the tags above plus `white hair, grey hair, purple eyes, red eyes, gradient eyes`
- Hiyugo after the rebirth, at rest (later pages): the tags above plus `white hair, grey hair, brown eyes`
- `brown eyes` follows the assumed normal eye colour. Change it if the author picks another.
- P1: `science fiction laboratory, huge cylindrical glass containment tank in center, swarm of small black orbs floating inside, purple glow, neon blue lights, dark room, reflective floor, holographic screens, scientists from behind, boy with black hair in lab coat from behind in foreground looking up, wide shot, one-point perspective, from below`
- P2: Hiyugo (before) tags plus `upper body, three-quarter view, looking up, looking to the side, light smile, blue rim light, dark laboratory background, bokeh`
- P3: `no humans, red emergency light, rotating warning beacon, holographic warning sign, hazard stripes, dark corridor`
- P4: Hiyugo (before) tags plus `extreme close-up, eye focus, wide-eyed, reflection in eyes, red light from left, blue light from right, sweat`
- P5: `no humans, explosion, white flash, radial speed lines, orange fire, debris, shattered glass`
- P6: Hiyugo (commanding) tags plus `upper body, facing viewer, head down, looking at viewer, glowing eyes, expressionless, torn burnt lab coat, floating hair, black vein markings on cheek and neck, small black orbs swirling, purple lightning, dark purple aura, ruins, rubble, embers, backlighting`

### Route B (fallback, works on the laptop): the page drawn as vector art in code

This was the plan before the move. None of it was written to disk.

- Python builds one layered SVG. Each panel is a group clipped to its polygon. Inkscape renders it to PNG, and the SVG stays editable.
- Ink lines are tapered strokes generated as filled shapes along splines. Hair is built from overlapping outlined clumps. Glow uses blurred copies in screen blending.
- One palette per lighting condition (lab, alarm, awakening) instead of tinting afterwards.
- Text is converted to outlines from the project fonts, so the SVG needs no installed fonts.
- A light raster pass at the end adds halftone, grain and bloom.
- Front-view head proportions worked out for Hiyugo, with head half-width = 100 units and the eye line at y = 0: crown -150, chin +125, eye centres at x = +/-46, iris 20 wide by 25 high (radii), brows near y = -45, nose near y = 52, mouth near y = 84, neck half-width 38, shoulders half-width about 175 at y = 250.

Expect a clean, stylised result from route B, well below what route A can reach for character art.
