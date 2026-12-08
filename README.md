# Dark Matter: The Magic of Science

暗黒物質(ダークマター) ― 科学の魔法 ―

An original story by **Jan Clyde Talosig** (WebNovel: JanClyde5), being developed into a full-colour manga and then a short anime.

> Year 3031. Fifteen-year-old genius inventor Hiyugo Shigaraki dies in a reactor explosion while studying "dark matter cells": living specks of the galaxy that do anything they are commanded to. The cells fuse with his nerves and bring him back. Now the commands come from him.

## Where things stand

Stage 1 is planned and the style research is done. No story rewrite and no character art exist yet; one effects test does. Start with [HANDOFF.md](HANDOFF.md).

## Folder map

| Path | Contents |
| --- | --- |
| `HANDOFF.md` | Session log, hardware verdict, next steps, open decisions, how to resume |
| `PIPELINE_NEW_PC.md` | Tooling plan for the RTX 5060 Ti PC |
| `00_source/` | The original WebNovel chapter as clean text, and `REFERENCES.md`, the list of the author's style references |
| `01_story/STORY_PLAN.md` | Analysis of the original and the optimisation plan: fixes, power system, cast, outline |
| `01_story/STORYLINE.md` | The whole storyline in four arcs, to the ending (draft, waiting for approval) |
| `03_anime/trailer/TRAILER_PLAN.md` | The trailer: what the reference trailers do, its shape, the cut list, what must be designed first |
| `02_manga/CHARACTER_DESIGN.md` | Style rules read from the references, Hiyugo's design spec, palettes |
| `02_manga/PAGE_01_PLAN.md` | Page 1 layout, panel-by-panel direction, dialogue (EN/JP), SFX, prompt drafts |
| `02_manga/MANGA_PATTERNS.md` | How shonen action pages are built (from Yuki Tabata's lessons and the reference pages), and page 1 checked against it |
| `02_manga/_fonts/` | Lettering fonts (SIL Open Font License, licence files included) |
| `03_anime/ANIME_PLAN.md` | Stage 2 plan: scope, pipeline, shot list for the Prologue |
| `03_anime/ANIMATION_PATTERNS.md` | How Demon Slayer is animated (staff interviews and frame-by-frame measurements), the rules taken from it, the house rules (pure 2D, consistency) and this story's own effect |
| `03_anime/PRODUCTION_PROCESS.md` | How studios plan and stay consistent, what went wrong in the first attempt, and the approval gates |
| `03_anime/HOW_ANIME_IS_MADE.md` | The real production stages, what a cut is made of layer by layer, and the same path for this project |
| `03_anime/prologue/` | The Prologue's storyboard: the cut list, the table made from it, and the script that draws the sheets |
| `02_manga/approved/` | Pictures the author has approved. They set the standard. |
| `03_anime/sets/` | Locations written down as one design each, so every shot agrees |
| `tools/comfy.py` | Drives the local image generator |
| `03_anime/fx/` | Drawn-look 2D effects in Python, and the script for FX test 01 |
| `03_anime/fx_tests/` | Rendered effects tests |
| `03_anime/tools/frame_study.py` | Measures a clip frame by frame: for research and for checking our own shots |

## Notes

- The style reference images and the raw web page are other people's copyrighted material and are not in this repository. See `00_source/REFERENCES.md`.
- The source link of the original chapter is on the first line of `00_source/original_chapter1_webnovel.txt`.
