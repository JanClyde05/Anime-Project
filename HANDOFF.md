# Handoff: session 1

Date: 2026-12-08. Machine: the laptop. Written so a fresh chat on another PC can continue without this conversation.

## The brief (from the author)

- Bring *Dark Matter: The Magic of Science* to life, starting from the one chapter still online.
- Make an optimised version of the story and explore where it can go.
- Main character: a teen with grey/white hair and "slight crimson and dark violet" eyes.
- Manga colouring: like the Black Clover coloured panels (references 01 and 02).
- Character design: same as or close to the anime *Sasaki and Peeps* (references 03 to 05).
- After a manga panel exists: make an anime of it with Japanese voice lines, sound effects and effects work, using Demon Slayer as the reference for animation quality.

## Done in this session

1. Fetched and archived the original chapter. It is the only chapter of the book (the site reports 1 of 1): Prologue plus pages 1-2 of Chapter 1, 624 words.
   - `00_source/original_chapter1_webnovel.txt` (clean text)
   - `00_source/webnovel_chapter1_raw.html` (the page as served, kept as a backup because the author's account is gone; laptop only, not in the repository)
2. Copied the five reference images into `00_source/references/` on the laptop. They are not in the repository; `00_source/REFERENCES.md` lists them.
3. Downloaded lettering fonts into `02_manga/_fonts/` (open licence, nothing installed system-wide).
4. Inspected the laptop's hardware and tools.
5. Planned the story optimisation, character design, manga page 1, the tooling for the new PC, and the anime stage. See the folder map in `README.md`.

## Not done

- The optimised story is not written. `01_story/STORY_PLAN.md` is a plan, not the rewrite.
- No artwork: no character sheet, no manga page, no test renders.
- Nothing is installed on either PC for image or video generation.
- No anime work.

## Hardware verdict

Laptop (inspected):

- Intel Core i5-8250U (4 cores / 8 threads), 19.9 GB RAM
- NVIDIA GeForce MX110 with 2 GB VRAM, plus Intel UHD 620
- D: about 358 GiB free
- Present: Git 2.53, Inkscape 1.4.2, Python, Node. Missing: ffmpeg.

Verdict: fine for writing, scripting, lettering and page assembly. Not usable for local AI image generation at the target quality, and not for video generation at all. The assistant had no image-generation model available in this session, so the only route to artwork here was drawing the page by hand as vector graphics in code (described as route B in `02_manga/PAGE_01_PLAN.md`). That route was being set up when the author decided to move; none of it was written.

Desktop (as described by the author, not inspected):

- Ryzen 7 5700X, NVIDIA RTX 5060 Ti, 16 GB RAM, 512 GB NVMe SSD, 1 TB SATA SSD

Verdict: a good fit for local anime image generation. Video generation is feasible with the smaller or quantised models. Two things to know:

- The RTX 5060 Ti is sold with 8 GB or 16 GB of VRAM. Which one it is decides how comfortable the video stage will be. Check with `nvidia-smi` first.
- 16 GB of system RAM is the weak point for video models. It is enough to start.

Details and the install plan are in `PIPELINE_NEW_PC.md`.

## Next steps, in order

1. Author answers the open decisions below.
2. On the new PC: confirm the GPU, then set up the pipeline in `PIPELINE_NEW_PC.md` (each install with the author's go-ahead).
3. Write the optimised Prologue and Chapter 1, and the story bible, from `01_story/STORY_PLAN.md`.
4. Hiyugo's character sheet (front, three-quarter, profile, expressions; before and after the rebirth). Author approves before any page art.
5. Manga page 1: panel art, then lettering, then assembly, following `02_manga/PAGE_01_PLAN.md`. Author approves.
6. Thumbnails for the rest of Chapter 1.
7. Anime stage, following `03_anime/ANIME_PLAN.md`.

## Open decisions for the author

1. **Hair and eyes.** Does Hiyugo have white hair and crimson/violet eyes from the start, or does the rebirth change him (recommended: dark hair and plain violet eyes before, ash-white hair and violet-into-crimson eyes after)?
2. **Eye reading.** Both eyes dark violet shading into crimson (assumed), or one crimson eye and one violet eye?
3. **Timeline fix.** Move the vehicle and first contact to 3026 so the "five years of research" fits (recommended), or keep 3030 and shorten the research to one year?
4. **Reading direction.** Right-to-left like Japanese manga (assumed), or left-to-right?
5. **Page language.** English dialogue with Japanese sound effects, like the references (assumed)?
6. **NOX.** Do the cells get a voice and a small visible form as Hiyugo's partner? (Proposal, see the story plan.)
7. **Names.** The surveyor, the girl, the project and the consortium all carry placeholder names.
8. **GPU.** Is the RTX 5060 Ti the 8 GB or the 16 GB model?

## How to resume

On the new PC, clone the repository, open a chat with that folder as the working folder, attach the five reference images again, and say:

> Read HANDOFF.md and continue from "Next steps".

## Moving the project

The project is a git repository on branch `main`, hosted at https://github.com/JanClyde05/Anime-Project (public).

On the new PC:

```
git clone https://github.com/JanClyde05/Anime-Project.git
```

Two things are deliberately not in the repository, because it is public and they are other people's copyrighted material:

- `00_source/references/`: the five style reference images.
- `00_source/webnovel_chapter1_raw.html`: the raw web page. The chapter's clean text is in the repository.

Both remain in the project folder on the laptop. If the repository is made private, they can be added: remove their two lines from `.gitignore`, commit and push.

Because the repository is public, the story plan and its outline are visible to anyone.
