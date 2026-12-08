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

Realistic first target: a 60 to 90 second Prologue short. Most shots are limited animation (camera moves over layered stills, parallax, particles, glow, impact frames). A few hero shots of 3 to 5 seconds get real motion from an image-to-video model. Full Japanese voice-over, sound effects and music.

## Pipeline

1. **Script lock.** Japanese lines from `02_manga/PAGE_01_PLAN.md`, extended as the Prologue grows.
2. **Animatic.** Manga panels as timed stills with temporary audio, to fix pacing before any expensive shot.
3. **Key art per shot** at 16:9, re-framed from the manga panels, with characters, effects and backgrounds on separate layers.
4. **Motion.**
   - Layered 2.5D compositing for most shots.
   - Image-to-video for hero shots, from the approved key art.
5. **Voice.** Japanese text-to-speech, or recorded voice if the author has actors. Every TTS voice has its own usage terms and credit line; check before choosing.
6. **Sound.** Effects for each katakana cue on the page, room tone for the lab, and music.
7. **Edit, composite, grade.** ffmpeg and Python, or a free editor such as DaVinci Resolve.
8. **Export** with burned-in or separate English subtitles.

Tools are listed in `PIPELINE_NEW_PC.md`.

## Prologue shot list (draft)

Line numbers refer to the lettering script in `02_manga/PAGE_01_PLAN.md`.

| Shot | Picture | Motion | Sound | Lines |
| --- | --- | --- | --- | --- |
| S1 | Containment hall | Slow push-in, drifting orbs, dust in the light | ブゥゥゥン hum, quiet pad | 1, 2, 3 |
| S2 | Hiyugo close | Cyan light flickers on his face, eye highlights move | Hum continues | 4, 5 |
| S3 | Alarm | Hard cut to red, beacon sweep | ビーッ ビーッ | 7 |
| S4 | Eyes | Red and cyan alternate across the irises, the reflected orbs all turn one way | Alarm muffled, heartbeat rising | 8, 9 |
| S5 | Explosion | White impact frame, then debris | Half a second of silence, then ドォォォン | none |
| S6 | Black screen | A single violet point pulses | ドクン | 10 |
| S7 | Awakening | Orbs spiral in, marks spread, eyes open and glow (hero shot) | ズズズ, バチバチ, a low choir or drone | 11, 12 |
| S8 | Title card | Logo resolves out of orbs | Hit, then silence | 13 |

Hiyugo has charcoal hair and normal eyes in S1 to S4. S7 is where the hair turns white and the eyes change for the first time.

## Voice notes

- **Hiyugo:** young male, calm and bright, slightly detached. 僕 (boku). Narration is quieter and older-sounding than his on-screen lines.
- **Loudspeaker:** synthetic female announcer, level and polite even as everything fails.
- **Off-panel colleague:** adult, panicked.
- **NOX** (if the author keeps the idea): flat, childlike, literal.
