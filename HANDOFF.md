# Handoff

Last updated: 2026-12-08, session 2, on the desktop (the RTX 5060 Ti PC). Session 1 was on the laptop earlier the same day. Written so a fresh chat can continue without either conversation.

## Where things stand

- **Approved by the author: one picture.** `02_manga/approved/hiyugo_eyes_close_up.png`, the close-up of Hiyugo's eyes. It is the standard for how the character is drawn.
- **Also accepted, with a condition:** `02_manga/approved/hiyugo_bust_character_layer.png`, the character layer of Hiyugo's bust. The author: "seems ok, but please be consistent to what I approved." Known difference to fix: his eyes read grey-green there and must be brown, as in the close-up.
- **Backgrounds:** the author asked for backgrounds that look like real anime backgrounds and stay consistent from scene to scene. Real ones were measured; the numbers and the rules are in `03_anime/PRODUCTION_PROCESS.md`. A second version of the hall, in that range, is waiting for the author's reaction.
- **Rejected by the author:** the first manga page ("too slop"), and the first backgrounds. A first character sheet and a second, designed set of backgrounds were made and are not approved either. All of it is kept on the desktop only, outside the repository.
- **Why, and what changes:** `03_anime/PRODUCTION_PROCESS.md`. The work now goes through approval gates, in the order studios use.
- **The image tools are installed and working** on the desktop (see `PIPELINE_NEW_PC.md`).

## Latest state (end of the session 2 chat)

- **The author's expectation:** "a super great video, with lots of cool animations and effects." The current film does not meet it.
- **What exists:** `03_anime/prologue/build_prologue.py` builds a 30.5 second Prologue of 8 cuts to `03_anime/prologue/output/prologue.mp4` (on the desktop only). It is limited animation: held drawings with light, camera moves and drawn effects. No character moves, blinks or speaks. No sound; the author said to leave sound for later.
- **The author's consistency bible:** `02_manga/CONSISTENCY_BIBLE.json`. It fixes the character (face, hair, eyes, wardrobe, colours), four turnaround angles, the lighting presets and three environment palettes. Everything must follow it.
- **Known faults in the film:** the close-up of Hiyugo is framed too tight and his hair has blue highlights (the bible says black with a slate crown); the alarm cut is too mild; the awakening uses an unapproved drawing and the old, too-dark ruin background.
- **What a great video needs, in order:**
  1. A character sheet redrawn to the bible, with guide lines ruled across the four angles.
  2. A character model trained on that sheet, so new drawings of Hiyugo stay on-model.
  3. Real movement: several approved key drawings per cut, with in-betweens between them. A video model for in-betweening is not installed yet.
  4. The effects of FX test 01 (`03_anime/fx/`) built into the cuts: the command effect, impact frames, focus lines, screen shake.
  5. Backgrounds repainted to the bible's palettes and measured against the numbers in `03_anime/PRODUCTION_PROCESS.md`.
  6. Shorter shots: the reference trailers cut about once a second.
- **Start a new chat for this.** The session 2 chat ran out of working room.

## The brief (from the author)

- Bring *Dark Matter: The Magic of Science* to life, starting from the one chapter still online.
- Make an optimised version of the story and explore where it can go.
- Main character: a teen with grey/white hair and "slight crimson and dark violet" eyes.
- Manga colouring: like the Black Clover coloured panels (references 01 and 02).
- Character design: same as or close to the anime *Sasaki and Peeps* (references 03 to 05).
- After a manga panel exists: make an anime of it with Japanese voice lines, sound effects and effects work, using Demon Slayer as the reference for animation quality.

## Done in session 1 (laptop)

1. Fetched and archived the original chapter. It is the only chapter of the book (the site reports 1 of 1): Prologue plus pages 1-2 of Chapter 1, 624 words.
   - `00_source/original_chapter1_webnovel.txt` (clean text)
   - `00_source/webnovel_chapter1_raw.html` (the page as served, kept as a backup because the author's account is gone; laptop only, not in the repository)
2. Copied the five reference images into `00_source/references/` on the laptop. They are not in the repository; `00_source/REFERENCES.md` lists them.
3. Downloaded lettering fonts into `02_manga/_fonts/` (open licence, nothing installed system-wide).
4. Inspected the laptop's hardware and tools.
5. Planned the story optimisation, character design, manga page 1, the tooling for the new PC, and the anime stage. See the folder map in `README.md`.

## Done in session 2 (desktop)

1. Cloned the repository to `D:\JCTalosig\Anime`.
2. Inspected the desktop's hardware and tools. The RTX 5060 Ti is the 16 GB model. See "Hardware verdict".
3. Recorded the author's answers on hair, eyes and the GPU (see "Decided") and carried them through `02_manga/CHARACTER_DESIGN.md`, `02_manga/PAGE_01_PLAN.md`, `01_story/STORY_PLAN.md`, `03_anime/ANIME_PLAN.md` and `PIPELINE_NEW_PC.md`.
4. Saved the five reference images, attached again by the author, to `00_source/references/` (not in the repository).
5. Studied how Demon Slayer is animated: read the staff interviews and measured six clips frame by frame. Result: `03_anime/ANIMATION_PATTERNS.md`, with the tool in `03_anime/tools/frame_study.py`.
6. Studied how the manga pages are built: Yuki Tabata's own lessons, two publishers' courses and the two reference pages. Result: `02_manga/MANGA_PATTERNS.md`, including a check of the page 1 plan.
7. Designed this story's own effect, the command, and made a first test of it: `03_anime/fx_tests/fx_test_01_command_ignition.webp`, built by `03_anime/fx/`.
8. Recorded two more decisions from the author: pure 2D animation, and consistency (see "Decided").
9. Installed the image tools in `_tools/` inside the project: ComfyUI, PyTorch for the graphics card, the Animagine XL 4.0 model and a ControlNet model. One picture takes about 11 seconds.
10. Made a first character sheet, key art and manga page 1. The author approved one picture, the eyes close-up, and rejected the page.
11. Researched how studios plan, keep characters on-model and paint backgrounds, including the author's reference, Makoto Shinkai's films: `03_anime/PRODUCTION_PROCESS.md`. Measured twelve quiet acting clips as well.
13. Researched how anime is really produced, stage by stage (`03_anime/HOW_ANIME_IS_MADE.md`), and wrote the first document of that path, the storyboard of the Prologue.
12. Wrote the containment hall down as one set design (`03_anime/sets/containment_hall.py`) so that every shot's background is drawn from the same place, and tools for character layers (`03_anime/tools/cel.py`).

## Not done

- The optimised story is not written. `01_story/STORY_PLAN.md` is a plan, not the rewrite.
- No character art: no character sheet and no manga page. The only picture made so far is FX test 01, an effects test drawn by code with no character in it.
- Nothing is installed on either PC for image or video generation.
- No anime shots.

## Hardware verdict

Laptop (inspected in session 1):

- Intel Core i5-8250U (4 cores / 8 threads), 19.9 GB RAM
- NVIDIA GeForce MX110 with 2 GB VRAM, plus Intel UHD 620
- D: about 358 GiB free
- Present: Git 2.53, Inkscape 1.4.2, Python, Node. Missing: ffmpeg.

Verdict: fine for writing, scripting, lettering and page assembly. Not usable for local AI image generation at the target quality, and not for video generation at all. The assistant had no image-generation model available in this session, so the only route to artwork here was drawing the page by hand as vector graphics in code (described as route B in `02_manga/PAGE_01_PLAN.md`). That route was being set up when the author decided to move; none of it was written.

Desktop (inspected in session 2):

- AMD Ryzen 7 5700X (8 cores / 16 threads), Gigabyte B450M DS3H WIFI board, Windows 11 Pro
- NVIDIA GeForce RTX 5060 Ti with 16 GB VRAM (`nvidia-smi` reports 16311 MiB), driver 610.88
- 16 GB RAM as two 8 GB DDR4-3200 modules; two of the board's four slots are free
- C: 512 GB NVMe SSD, about 228 GiB free. D: 1 TB SATA SSD, about 519 GiB free. The project is on D:.
- Present: Git 2.55 (a portable copy bundled with another program), Python 3.14, Node. Not found on PATH: ffmpeg, Inkscape.

Verdict: a good fit for local anime image generation, with room for composition guides, reference adapters and upscaling. Video generation is feasible with the smaller or quantised models, and the 16 GB card gives it more headroom than the 8 GB version would have. One thing to know:

- 16 GB of system RAM is the weak point for video models. It is enough to start. Two memory slots are free if an upgrade to 32 GB is wanted later.

Details and the install plan are in `PIPELINE_NEW_PC.md`.

## Next steps, in order

Each step needs the author's approval before the next starts. Details in `03_anime/PRODUCTION_PROCESS.md`. The author chose to follow the real production path, stage by stage: `03_anime/HOW_ANIME_IS_MADE.md`.

**Current goal, set by the author: a trailer.** The whole storyline comes first, so the trailer can show scenes from all of it.

- `01_story/STORYLINE.md`: the complete storyline, four arcs to the ending. Draft 1, waiting for the author's approval.
- `03_anime/trailer/TRAILER_PLAN.md`: what the author's reference trailers show, the trailer's shape, a list of 22 cuts, and what has to be designed before each can be made.
- The author said the storyline is OK but lacked a goal and an enemy; draft 2 adds both. The author also asked for the reference videos to be downloaded and studied, and for decisions to be made by the assistant's judgement.
- A sample of one cut taken through every stage (draft, line, colour, background, layers, finished frame) is in `_work/drafts/stages_sample_hiyugo_close.png` on the desktop, waiting for the author's reaction.
- The author's reason for approving the eyes close-up: it looks like the finished frame of an anime scene. Every cut is held to that.

0. **Storyboard of the Prologue.** Draft 1 is written: 13 cuts, 57 seconds, in `03_anime/prologue/storyboard.json` and `03_anime/prologue/STORYBOARD.md`. The drawn sheets are in `_work/drafts/storyboard/` on the desktop. Waiting for the author's approval or corrections.
1. Character model sheet, multi-angle, to the standard of the approved close-up. A candidate is in `_work/drafts/hiyugo_turnaround_candidate.png` on the desktop, waiting for the author's answer.
2. Train a character model on the approved sheet, so every drawing of Hiyugo comes from one source.
3. Background art direction: one hero background of the containment hall, lit by the rules taken from Makoto Shinkai's films. Then the art boards.
4. Storyboard and page thumbnails for page 1.
5. Final panels, lettering, then the animated cut.
6. The optimised Prologue and Chapter 1 text, from `01_story/STORY_PLAN.md`, can be written at any point.

## Decided

Answered by the author in session 2:

- **Hair.** The rebirth changes him: dark hair before the Incident, white hair after.
- **Eyes.** Hiyugo has normal eyes, before and after the rebirth. Their colour changes only while he is using his powers. This replaces the session 1 idea of eyes that are violet and crimson all the time.
- **GPU.** The RTX 5060 Ti is the 16 GB model, read from the card with `nvidia-smi`.
- **Pure 2D.** The animation is pure 2D. Nothing 3D-rendered appears in the picture, and it must never look like low-budget CG.
- **Consistency.** The animation has to stay consistent. The rules that enforce this are in `03_anime/ANIMATION_PATTERNS.md`, section 4.
- **Method.** Research, find the patterns, apply them, and make our own rather than a copy.
- **Quality bar.** No "AI slop": watchers notice inconsistency. The character, the backgrounds and every element must stay consistent, made the way real animators plan and work.
- **Background reference.** Makoto Shinkai's films (Your Name, Weathering with You).
- **Delegated.** The author asked the assistant to decide what is best on the open points. Used so far: the tools were installed, the timeline fix A was adopted, and the page reads right to left with English dialogue and Japanese sound effects.

## Open decisions for the author

1. **Eye colours.** Two values are assumed and can be settled on the character sheet. The normal colour: dark brown (assumed), or dark grey. The colour while commanding: both eyes dark violet shading into crimson (assumed), or one crimson eye and one violet eye.
2. **Timeline fix.** Move the vehicle and first contact to 3026 so the "five years of research" fits (recommended), or keep 3030 and shorten the research to one year?
3. **Reading direction.** Right-to-left like Japanese manga (assumed), or left-to-right?
4. **Page language.** English dialogue with Japanese sound effects, like the references (assumed)?
5. **NOX.** Do the cells get a voice and a small visible form as Hiyugo's partner? (Proposal, see the story plan.)
6. **Names.** The surveyor, the girl, the project and the consortium all carry placeholder names.
7. **Effect proposals.** Two ideas in the new files need a yes or no: the colour of an effect tells who gave the command (machines cyan, Hiyugo violet and crimson, the thing in Reactor 3 white and orange), and Hiyugo's hair turns white across a single flat-colour flash.

## How to resume

On the desktop, open a chat with `D:\JCTalosig\Anime` as the working folder and say:

> Read HANDOFF.md and continue from "Next steps".

On any other PC, clone the repository first (see below).

## Moving the project

The project is a git repository on branch `main`, hosted at https://github.com/JanClyde05/Anime-Project (public).

On another PC:

```
git clone https://github.com/JanClyde05/Anime-Project.git
```

Two things are deliberately not in the repository, because it is public and they are other people's copyrighted material:

- `00_source/references/`: the five style reference images.
- `00_source/webnovel_chapter1_raw.html`: the raw web page. The chapter's clean text is in the repository.

The reference images are in the project folder on both PCs. The raw web page is only on the laptop (`D:\Antigravity\Projects\Anime`). The clips and pages studied in session 2 are in `_work/research_cache/` on the desktop, which git also ignores. If the repository is made private, they can be added: remove their two lines from `.gitignore`, commit and push.

Because the repository is public, the story plan and its outline are visible to anyone.
