# Production pipeline for the RTX 5060 Ti PC

Status: the image tools are installed and working (see "Installed"). Video and voice tools are not. The hardware was inspected on 2026-12-08 (session 2). Tool and model names are candidates as of 2026-12-08; confirm each against its current documentation at install time, and ask the author before every download.

## The machine

Inspected on the PC itself in session 2:

| Part | Found |
| --- | --- |
| GPU | NVIDIA GeForce RTX 5060 Ti with 16 GB VRAM (`nvidia-smi` reports 16311 MiB), driver 610.88 |
| CPU | AMD Ryzen 7 5700X, 8 cores / 16 threads |
| RAM | 16 GB as two 8 GB DDR4-3200 modules. The board (Gigabyte B450M DS3H WIFI) has four slots, so two are free. |
| C: | 512 GB NVMe SSD, about 228 GiB free. Windows and the page file (about 11.5 GB) are here. |
| D: | 1 TB SATA SSD, about 519 GiB free. The project is here, in `D:\JCTalosig\Anime`. |
| System | Windows 11 Pro |
| Tools on PATH | Git 2.55 (a portable copy bundled with another program), Python 3.14, Node. Not found: ffmpeg, Inkscape. |

The RTX 5060 Ti is sold with 8 GB or 16 GB of VRAM. This one is the 16 GB version, which is the comfortable case for the video stage.

## Installed (session 2)

Everything is inside the project, in `_tools/` (ignored by git). Nothing was installed system-wide.

| Part | Version | Where |
| --- | --- | --- |
| ComfyUI | 0.47.0 | `_tools/ComfyUI/` |
| Python environment | Python 3.14.6, PyTorch 2.14.1 with CUDA 13.0 | `_tools/comfy-venv/` |
| Image model | Animagine XL 4.0 Opt, 6.9 GB, licence CreativeML Open RAIL++-M | `_tools/ComfyUI/models/checkpoints/` |
| ControlNet | xinsir ControlNet Union SDXL (promax), 2.5 GB, Apache 2.0 | `_tools/ComfyUI/models/controlnet/` |

- Start, use and stop it from Python with `tools/comfy.py`. It is not left running.
- Measured: 11 seconds for an 832 x 1216 picture, about 30 seconds for an enlargement to 2016 x 1152.
- **Windows Smart App Control is on** on this PC and blocks program files it does not know. Two effects: the newest PyAV was blocked, so version 18.0.0 is installed instead, and ComfyUI's optional memory helper (comfy-aimdo) does not load. ComfyUI runs without it. Expect the same check on anything else installed here.
- pip must be pointed at the CUDA index alone (`--index-url https://download.pytorch.org/whl/cu130`), or it installs a CPU-only PyTorch.

## What fits on the 16 GB card

| Stage | Expectation |
| --- | --- |
| Anime image generation (SDXL-class models) | Comfortable, with room for composition guides, reference adapters and upscaling. |
| Training a small character model for Hiyugo | Feasible |
| Image-to-video | The 5-billion-parameter Wan 2.2 model and FramePack (stated minimum 6 GB), with more headroom than an 8 GB card would give. Larger models only as quantised builds and slowly: to be tested, not promised. |
| Japanese text-to-speech | Fine |

Published VRAM figures disagree between sources. Treat this table as a starting point and measure on the real card.

**System RAM is the weak point.** Models are moved between RAM and VRAM while running, so 16 GB means slow loading and a real chance of running out during the video stage. To cope: close other programs, keep one model loaded at a time, and set a large fixed page file on the NVMe drive. Going to 32 GB would be the most useful upgrade, but it is not needed to start. Two memory slots are free, so the upgrade can be a second pair of modules; check the board's memory support list before buying.

## Storage layout

- C: (NVMe, 512 GB): the generation software and its Python environment, the page file, temporary files. Keep at least 60 GB free.
- D: (SATA SSD, 1 TB): the model library (image models are roughly 6 to 7 GB each, video models roughly 10 to 30 GB) and rendered output.
- Option: C: has room for the one or two models in daily use. The NVMe drive reads faster, and with 16 GB of RAM models will be reloaded from disk more often.
- The project repository is on D:, in `D:\JCTalosig\Anime`.

## Software, in install order

1. **Current NVIDIA driver.** Installed: 610.88. Check whether a newer one is out before starting.
2. **Git.** Present: 2.55, as a portable copy that came with another program. Install Git for Windows if that copy ever goes away.
3. **ComfyUI.** The usual front end for local image and video models. It has an HTTP API, so the assistant can queue generations and collect results from Python instead of the author clicking through a UI.
   - RTX 50-series cards need a recent PyTorch built for CUDA 12.8 or newer. Older builds do not support them. Check what the ComfyUI package ships with before installing anything else.
   - The PC's own Python is 3.14. Check which Python the ComfyUI package expects or brings with it before installing.
4. **One anime image model to start**, chosen after a side-by-side test on Hiyugo's character sheet:
   - Illustrious XL v1.0: the largest set of community add-ons.
   - NoobAI-XL 1.1: strong tag knowledge; its licence restricts commercial use.
   - Animagine XL 4.0: a friendlier licence for commercial use.
   Read each model's licence before publishing or selling anything made with it.
5. **Consistency tools:** a reference adapter and, if needed, a small character model trained only on approved images of Hiyugo; composition guides (line art, depth, pose) to hold the panel layouts.
6. **Video model** for the anime stage: start with the 5-billion-parameter Wan 2.2 image-to-video model; try FramePack as an alternative.
   - Its only job is in-betweening between approved key drawings, and every result has to pass the consistency check in `03_anime/ANIMATION_PATTERNS.md`, section 4. The animation is pure 2D, so no 3D software is part of this pipeline.
   - Candidates named by a search in session 2 and not yet checked against their own documentation: a first-and-last-frame mode for Wan 2.2, ToonComposer (in-betweening for cartoons; reported to need 24 GB and to carry a research-only clause) and Index-AniSora (an anime video model; reported to have no reduced-size build).
7. **ffmpeg** for encoding and audio. Not on this PC yet.
8. **Inkscape** for page assembly and lettering (the laptop has 1.4.2; not found on this PC). The fonts are already in the repository.
9. **Japanese text-to-speech:** VOICEVOX, AivisSpeech or Style-Bert-VITS2. Usage terms and credit rules differ for every voice.

## Already working without any install

- `03_anime/fx/` draws 2D effects with Pillow and NumPy.
- `03_anime/tools/frame_study.py` reads video frames with PyAV, which the assistant's own Python already has.

## Order of work on the new PC

1. Confirm GPU and free disk space. Done in session 2: see "The machine".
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
