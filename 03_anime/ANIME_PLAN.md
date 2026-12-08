# Anime plan (stage 2)

Status: not started. Begins after manga page 1 and the character sheet are approved.

## What to expect

Demon Slayer is made by a large studio with hand-drawn key animation, 3D camera work and heavy compositing. A one-person local pipeline will not match it, and this plan does not promise that.

What can be borrowed is its visual language:

- strong, directional lighting with deep shadows and coloured rim light
- elemental effects drawn as bold graphic shapes with glow and particles
- camera moves through layered depth
- impact frames, smears and held poses on the big beats
- sound design that carries as much as the picture

How Demon Slayer does these things, measured frame by frame, and the rules taken from it are in `03_anime/ANIMATION_PATTERNS.md`. Rule numbers (R1 to R13) below refer to that file.

Two house rules from the author (session 2):

- **Pure 2D.** Everything in the picture is a 2D drawing or a 2D painted background. No 3D-rendered characters, creatures, effects or backgrounds.
- **Consistency.** Every shot starts from approved key art, and nothing is animated before the character sheet and colour model are approved. The full list is in section 4 of the patterns file.

Realistic first target: a 60 to 90 second Prologue short. Most shots are limited animation: flat layers of approved art moved by pan, zoom and slide, with drawn effects, glow and flash frames. A few hero shots of 3 to 5 seconds get real drawn motion, built from approved key poses. Full Japanese voice-over, sound effects and music.

## Pipeline

1. **Script lock.** Japanese lines from `02_manga/PAGE_01_PLAN.md`, extended as the Prologue grows.
2. **Animatic.** Manga panels as timed stills with temporary audio, to fix pacing before any expensive shot.
3. **Key art per shot** at 16:9, re-framed from the manga panels, with characters, effects and backgrounds on separate layers.
4. **Motion.** Pure 2D.
   - Most shots: layered limited animation. Eyes, mouth, hair, cloth and effects are separate layers of the approved key art.
   - Effects: drawn shapes on twos, built with `03_anime/fx/fx2d.py`. FX test 01 shows the pattern.
   - Hero shots: key poses first, approved by the author, then in-betweens between them. AI in-betweening is used only between approved keys and only if the result passes the consistency check.
   - Every finished shot is measured with `03_anime/tools/frame_study.py`.
5. **Voice.** Japanese text-to-speech, or recorded voice if the author has actors. Every TTS voice has its own usage terms and credit line; check before choosing.
6. **Sound.** Effects for each katakana cue on the page, room tone for the lab, and music.
7. **Edit, composite, grade.** ffmpeg and Python, or a free editor such as DaVinci Resolve.
8. **Export** with burned-in or separate English subtitles.

Tools are listed in `PIPELINE_NEW_PC.md`.

## Prologue shot list (draft)

Line numbers refer to the lettering script in `02_manga/PAGE_01_PLAN.md`.

| Shot | Picture | Motion | Sound | Lines | Rules |
| --- | --- | --- | --- | --- | --- |
| S1 | Containment hall | Slow push-in on a flat painting, near layers sliding faster than far ones. Orbs drift on threes. | ブゥゥゥン hum, quiet pad | 1, 2, 3 | R3, R5, R7 |
| S2 | Hiyugo close | One held drawing. Blink and mouth on their own layers. The cyan light on his face changes in steps. | Hum continues | 4, 5 | R2, R4, R7 |
| S3 | Alarm | Hard cut to red. Beacon sweep on twos. | ビーッ ビーッ | 7 | R5, R9 |
| S4 | Eyes | His normal eyes. Red and cyan alternate across the irises and the reflected orbs all turn one way. The last 12 frames or more are completely still. | Alarm muffled, heartbeat rising | 8, 9 | R8 |
| S5 | Explosion | One black frame, a white flood for 3 or 4 frames, then two-colour burst drawings (white and orange) on twos, with debris. | Half a second of silence, then ドォォォン | none | R6, R7, R9, R10 |
| S6 | Black screen | Wide, dark and still. A single violet point pulses. | ドクン | 10 | R12 |
| S7 | Awakening | The command pattern of FX test 01: light flows in, a hold, ignition, release. Hiyugo is a silhouette in front of it, then repainted in violet and crimson. Eyes open, and hold. | ズズズ, バチバチ, a low choir or drone | 11, 12 | R8, R10, R11 |
| S8 | Title card | Logo resolves out of orbs, then holds. | Hit, then silence | 13 | R12 |

Hiyugo has charcoal hair and normal eyes in S1 to S4. S7 is where the hair turns white and the eyes change for the first time. Proposal: the hair changes across the flat colour flood, charcoal before it and white after, so the change needs no in-between drawings.

## Voice notes

- **Hiyugo:** young male, calm and bright, slightly detached. 僕 (boku). Narration is quieter and older-sounding than his on-screen lines.
- **Loudspeaker:** synthetic female announcer, level and polite even as everything fails.
- **Off-panel colleague:** adult, panicked.
- **NOX** (if the author keeps the idea): flat, childlike, literal.
