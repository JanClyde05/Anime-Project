# How anime is really produced, and the same path for this project

Status: researched in session 2 (2026-12-08). This is the path the author chose: storyboard, layers, background, colour, then light and effects. `03_anime/PRODUCTION_PROCESS.md` has the approval gates; this file has the craft of each stage.

Main source: the Japanese Ministry of Health, Labour and Welfare's description of the anime workflow and its jobs (read in full). Details of cels, storyboards and photography are from the Japanese Wikipedia articles on 絵コンテ, セル画 and 撮影, and from the interviews listed in the other research files. The notation of the time sheet is the industry's standard convention; no source for it was read in this session.

## The stages

| # | Stage | What it produces | How it keeps the film consistent |
| --- | --- | --- | --- |
| 1 | **Storyboard** (絵コンテ) | For every cut: number, rough picture, stage directions, dialogue, sound effects, length. | "The basic design of the work." It carries nearly every instruction: acting, timing, background, camera work, effects, music. Everything after it refers to cut numbers. |
| 2 | **Design sheets** (設定) | Character sheets, prop sheets, the colour design, the art setting and art boards. | One reference for every person who draws or paints. |
| 3 | **Layout** (レイアウト) | Per cut: the composition, where the character stands, the camera move, and the line drawing of the background (背景原図). | Characters and background are planned in one drawing, so they share one perspective. From here the work splits into drawing and background painting. |
| 4 | **Key animation** (原画) | The key poses of the movement, with the time sheet. Often a rough first pass and a clean second pass. | "The movement is almost decided by the key animation." |
| 5 | **Animation director's corrections** (作画監督) | Corrected key drawings. | Raises quality and "unifies the impression of the character, which differs subtly from person to person". |
| 6 | **In-betweens and their check** (動画, 動画検査) | The drawings between the keys, clean. | The check confirms each drawing follows the key animation, matches the character sheet, and can be painted and photographed. |
| 7 | **Finishing** (仕上げ) | Every drawing painted, by the colour design. | Each part of each character has one assigned colour per lighting condition. A finishing check sends errors back. |
| 8 | **Background** (美術) | The painted background, from the layout's line drawing and the art board. | The art director checks every background. |
| 9 | **Photography** (撮影) | The finished shot. Cels, backgrounds and effects are combined by the camera work, with light and lens effects added. | One department lights every cut. |
| 10 | **Editing and sound** | The cut film, voices, effects, music, mix. | |

## Layer by layer: what one cut is made of

A cut is a stack, from bottom to top:

1. **BG**: the painted background.
2. **Cels**, named A, B, C upward. Only the parts that move are redrawn; a part that holds is one drawing on its own cel. A talking head is typically a body cel, an eye cel and a mouth cel.
3. **BOOK**: pieces of background that sit in front of the cels (a desk the character stands behind).
4. **Effects cels**: drawn light, smoke, sparks.
5. **Photography**: camera move, coloured light on the character, shadow gradients, glow, focus, grain.

On a drawing, the outline is the solid line. The edges of shadows and highlights are drawn as coloured lines (色トレス), which the painter uses as borders and which do not show in the result. This is why a painted cel has flat colours with hard-edged shadow shapes.

The **time sheet** has one row per frame, 24 to a second, and one column per cel. Each entry is the number of the drawing shown on that frame; a number that runs down several rows is a hold. A camera column carries the moves. Lengths are written seconds + frames: 4+12 is four and a half seconds.

## The same path for this project

| Studio stage | Here | Tool or file |
| --- | --- | --- |
| Storyboard | A cut list with rough pictures and timing, approved before anything is drawn. | `03_anime/prologue/storyboard.json`, sheets drawn by `03_anime/prologue/build_storyboard.py` |
| Design sheets | Character sheet to the standard of the approved close-up; the cell as a prop; the hall as an art setting; three art boards. | `02_manga/approved/`, `03_anime/tools/cel.py`, `03_anime/sets/containment_hall.py` |
| Layout | The hall's line drawing for the cut's camera, with the character's position and size taken from the same design. | `containment_hall.render()` and `figure_box()` |
| Key drawings | One approved drawing per pose. Movement is limited: holds, and separate cels for eyes, mouth and hair. | Generated to the character sheet, then checked |
| Corrections | Every drawing is compared with the sheet and the colour model. Off-model drawings are redone, not used. | To be built: an on-model check |
| In-betweens | Only between two approved keys. | |
| Finishing | Flat colours from the colour model; a separate palette for each lighting state. | |
| Background | Painted over the layout from the art board, without the character. | `tools/comfy.py: paint_background()` |
| Photography | Layers combined per the time sheet; light on the character matched to the background. | `03_anime/tools/cel.py`, `03_anime/fx/fx2d.py` |
| Check | Each finished cut is measured: holds hold, timing matches the sheet. | `03_anime/tools/frame_study.py` |

Each cut gets its own folder, like a studio's cut bag: `03_anime/prologue/cuts/c001/` with `layout`, `bg`, `cels/A`, `cels/B`, `timesheet.csv` and the finished frames.

## Sources

- Ministry of Health, Labour and Welfare, アニメーター・演出を中心としたアニメ制作のワークフローと職種: https://www.mhlw.go.jp/content/11901000/001152417.pdf
- Japanese Wikipedia: 絵コンテ, セル画, 撮影 (アニメ制作)
- The interviews and articles listed in `03_anime/PRODUCTION_PROCESS.md` and `03_anime/ANIMATION_PATTERNS.md`
