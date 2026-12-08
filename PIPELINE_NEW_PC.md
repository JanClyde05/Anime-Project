# Production pipeline for the RTX 5060 Ti PC

Status: plan only. Nothing is installed. Tool and model names are candidates as of 2026-12-08; confirm each against its current documentation at install time, and ask the author before every download.

## The machine

As described by the author, not inspected: Ryzen 7 5700X, NVIDIA RTX 5060 Ti, 16 GB RAM, 512 GB NVMe SSD, 1 TB SATA SSD.

First check on that PC:

```
nvidia-smi
```

The RTX 5060 Ti exists with 8 GB or 16 GB of VRAM. The answer decides the video stage.

## What fits

| Stage | 8 GB card | 16 GB card |
| --- | --- | --- |
| Anime image generation (SDXL-class models) | Works. May need reduced-precision weights and a base size near 1024 px. | Comfortable, with room for composition guides, reference adapters and upscaling. |
| Training a small character model for Hiyugo | Tight | Feasible |
| Image-to-video | The 5-billion-parameter Wan 2.2 model with offloading; FramePack (stated minimum 6 GB) | The same with more headroom. Larger models only as quantised builds and slowly: to be tested, not promised. |
| Japanese text-to-speech | Fine | Fine |

Published VRAM figures disagree between sources. Treat this table as a starting point and measure on the real card.

**System RAM is the weak point.** Models are moved between RAM and VRAM while running, so 16 GB means slow loading and a real chance of running out during the video stage. To cope: close other programs, keep one model loaded at a time, and set a large fixed page file on the NVMe drive. Going to 32 GB would be the most useful upgrade, but it is not needed to start.

## Storage layout

- NVMe (512 GB): the generation software and its Python environment, the page file, temporary files. Keep at least 60 GB free.
- SATA SSD (1 TB): the model library (image models are roughly 6 to 7 GB each, video models roughly 10 to 30 GB) and rendered output.
- The project repository can live on either drive.

## Software, in install order

1. **Current NVIDIA driver.**
2. **Git.**
3. **ComfyUI.** The usual front end for local image and video models. It has an HTTP API, so the assistant can queue generations and collect results from Python instead of the author clicking through a UI.
   - RTX 50-series cards need a recent PyTorch built for CUDA 12.8 or newer. Older builds do not support them. Check what the ComfyUI package ships with before installing anything else.
4. **One anime image model to start**, chosen after a side-by-side test on Hiyugo's character sheet:
   - Illustrious XL v1.0: the largest set of community add-ons.
   - NoobAI-XL 1.1: strong tag knowledge; its licence restricts commercial use.
   - Animagine XL 4.0: a friendlier licence for commercial use.
   Read each model's licence before publishing or selling anything made with it.
5. **Consistency tools:** a reference adapter and, if needed, a small character model trained only on approved images of Hiyugo; composition guides (line art, depth, pose) to hold the panel layouts.
6. **Video model** for the anime stage: start with the 5-billion-parameter Wan 2.2 image-to-video model; try FramePack as an alternative.
7. **ffmpeg** for encoding and audio.
8. **Inkscape** for page assembly and lettering (the laptop has 1.4.2). The fonts are already in the repository.
9. **Japanese text-to-speech:** VOICEVOX, AivisSpeech or Style-Bert-VITS2. Usage terms and credit rules differ for every voice.

## Order of work on the new PC

1. Confirm GPU and free disk space.
2. Install steps 1 to 4 and generate a first test image.
3. Character sheet for Hiyugo; author approves.
4. Page 1 panels, lettering, assembly.
5. Install the video and audio tools only when the anime stage begins.

## Keeping the work original

The references set the direction: palette logic, line weight, eye construction, page layout. The characters and pages are the author's own. Avoid add-on models built to reproduce a specific existing character or a living artist's exact hand in anything meant for publication.

## Sources checked on 2026-12-08

- ComfyUI documentation, Wan 2.2 tutorial: https://docs.comfy.org/tutorials/video/wan/wan2_2
- FramePack README: https://github.com/lllyasviel/FramePack
- NVIDIA blog on local video generation with RTX cards (2026-01-06): https://blogs.nvidia.com/blog/rtx-ai-garage-ces-2026-open-models-video-generation/
- Round-up of local anime image models (2026-09-27): https://localaimaster.com/blog/best-local-anime-image-model
- Round-up of local video generation and VRAM needs (2026-11-07, Japanese): https://degit.jp/blog/local-video-generation

The two round-ups are secondary sources. The model cards and official documentation take priority wherever they differ.
