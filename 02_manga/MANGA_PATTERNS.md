# Manga patterns: how the pages are built, and how page 1 measures up

Status: researched and checked against the page 1 plan. Nothing is drawn yet. Session 2, 2026-12-08.

The animation side is in `03_anime/ANIMATION_PATTERNS.md`.

## How this was studied

1. **Yuki Tabata's own lessons.** The author of Black Clover wrote a four-part column, "Black Clover-style manga technique", for the Jump Treasure Newcomer Manga Award. Parts 2 (the key panel) and 4 (hand-drawn sound effects) were read from the published pages.
2. **Two publishers' beginner courses** on panel layout: Shogakukan's course for its newcomer award, and Manga Agency's lessons 10 and 11.
3. **The author's two Black Clover colour references**, measured: how much of each page is black, grey, white and saturated colour, and how the page is divided.

Parts 1 and 3 of Tabata's column (characters) have not been read yet.

## 1. The rules

From Tabata:

| # | Rule |
| --- | --- |
| M1 | **The key panel (決めゴマ).** A cool scene needs one panel it is built around. "Draw the key panel as cool as you possibly can." |
| M2 | **Contrast (メリハリ) makes the key panel land.** The panels leading to it must not be monotonous. His example runs five small panels, each with a different action and camera, into one large panel. |
| M3 | **A face close-up can be the key panel.** Drawing a face that large takes nerve, and boldness is part of a memorable panel. But close-up after close-up makes the page monotonous and backfires. |
| M4 | **Hand-drawn sound effects are part of the drawing.** They do more than carry a sound: lettering drawn like flame makes the flame feel real (texture), a playful layout adds charm, and lettering can add movement. |
| M5 | **Letter along the effect lines, and tilt the letters toward the direction of travel.** His example tilts a single ボ so the reader feels which way the action goes. |
| M6 | **Leaving the lettering out is also a choice.** A panel with no sound effect at all can be the striking one. He also warns against over-drawing. |

From the two courses:

| # | Rule |
| --- | --- |
| M7 | A page is read top to bottom and right to left, and so is each panel: balloons and movement are seen in that order. Lay out by the double page, because that is what the reader sees. |
| M8 | A big panel stands out. Between panels, the narrower gap is read first and the wider gap last. |
| M9 | **The page turn (めくり).** The last panel of a spread raises expectation (引き) and the first panel after the turn delivers the impact (受け). Every spread should also have its own high point. |
| M10 | Solid black (ベタ) is the strongest thing on the paper. Decide where it goes. |
| M11 | A blow travelling right to left feels fast. A blow travelling left to right feels heavy. |
| M12 | A bleed panel (タチキリ) runs off the paper and gives room for a big figure or a full background. It can be used often, but not toward the binding, and dialogue must stay inside the safe area or it gets cut. |
| M13 | Slanted and trapezoid panels add speed, direction or a high angle. Used too often they make the page hard to read. A panel with no border is an accent only. |
| M14 | A panel across both pages is for the climax. |

From the measured references:

| # | Rule | Measurement |
| --- | --- | --- |
| M15 | **Colour is a budget, spent on the magic.** | Reference 02: 41% near-black, 46% muted or grey, 11% white, 2% saturated, and all of that 2% is the green magic. Reference 01, a clash of two attacks: 22% black, 42% muted, 22% white, 14% saturated. So 2% to 14% of a page is saturated colour. |
| M16 | **One panel owns the page.** | Reference 02: the top panel is about 60% of the page height, with the title on it. The rest is three columns of small panels. Reference 01: two panels, 55% and 43%. |
| M17 | **The sound effect is as big as the action.** | Reference 02: four katakana run the full width of the main panel, black with a white outline, crossing the art. |

The same idea shows up on both sides of the project: M15 is rule R5 of the animation patterns, and M1 and M2 are how the anime's hero shots work.

## 2. Page 1, checked against the rules

`02_manga/PAGE_01_PLAN.md` was written before this research.

| Rule | Page 1 as planned | Result |
| --- | --- | --- |
| M1 | P6, the awakening, is the largest panel (about 36% of the page) and the last. | Passes. P6 is the key panel. |
| M2 | Lead-up: P1 wide hall, P2 bust shot, P3 an object with no people, P4 extreme close-up of the eyes, P5 a wordless strip. | Passes. Five panels, five different cameras. |
| M3 | P4 is a close-up of the eyes and P6 shows his face. | Passes, but keep P6 from the waist up as planned so the page does not end on two close faces. |
| M4, M5 | ズズズ and バチバチ sit in P6. | Change: draw ズズズ along the path of the orbs spiralling into him, tilted inward, and draw バチバチ in broken, crackling strokes. |
| M6 | P5, the explosion, has no words, only the sound effect. P4 has no sound effect. | Passes. |
| M9 | The whole Prologue is on one page, so there is no page turn. | For the one-page proof this is accepted. In the full Prologue the explosion must be the last panel before a turn and the awakening the first thing after it, as a full page. |
| M10 | P1 is a dark hall and P6 a dark ruin. | Passes. Put the heaviest black in P6, behind him. |
| M7 | In P2 Hiyugo faces left, toward the next panel in reading order. | Passes. |
| M12 | P1 bleeds off the top and both sides, P6 off the bottom and both sides. Lettering margins are not specified. | Change: keep all lettering at least 150 px from the page edge (the page is 2000 px wide). For print, the side toward the binding must not bleed. |
| M13 | Three slanted edges: the bottom of P1, the left edge of P2, the bottom of P5. | Accepted for an action page. Do not add more. |
| M15 | The page moves blue, red, white, violet, one hue per panel. | Passes in plan. When the art exists, measure it: outside P5 and P6, saturated colour should stay under about 15% of each panel. |
| M17 | ドォォォン runs across the whole of P5. | Passes. |

## 3. What the manga and the anime share

- Focus lines, the black "beta flash" and ink speckle are drawn the same way on a page and in a shot. The shapes in `03_anime/fx/fx2d.py` can be used for both.
- The key panel of a page is the hero shot of the scene.
- Silence is planned in both: a panel without lettering, a shot without sound.

## Sources

- Yuki Tabata, "Black Clover-style manga technique" (「ブラクロ式」漫画術), Jump Treasure Newcomer Manga Award: [index](https://www.jump-mangasho.com/chair/category/treasure/tabata_treasure_no111/), [part 2, the key panel](https://www.jump-mangasho.com/chair/image/treasure/tabata_treasure_no111/111bigimg02/), [part 4, hand-drawn lettering](https://www.jump-mangasho.com/chair/image/treasure/tabata_treasure_no111/111bigimg04/) (Japanese)
- Shogakukan Newcomer Comic Award, manga course, [panel layout, part 2](https://shincomi.shogakukan.co.jp/training/005.html) (Japanese)
- Manga Agency, [lesson 10](https://www.manga-agency.jp/en/lesson-10.html) and [lesson 11](https://www.manga-agency.jp/en/lesson-11.html)
- The author's references 01 and 02, listed in `00_source/REFERENCES.md`
