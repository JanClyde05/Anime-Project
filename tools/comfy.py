"""Drive the local ComfyUI install from Python.

ComfyUI and its Python environment live in `_tools/` inside the project (not in git).
This module starts and stops the server and queues the three jobs the project needs:
text to image, image to image, and inpainting.

    import comfy
    comfy.start_server()
    paths = comfy.text_to_image("1boy, ...", width=832, height=1216, seed=1)
    comfy.stop_server()
"""

from __future__ import annotations

import json
import shutil
import subprocess
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
COMFY_ROOT = PROJECT_ROOT / "_tools" / "ComfyUI"
VENV_PYTHON = PROJECT_ROOT / "_tools" / "comfy-venv" / "Scripts" / "python.exe"
SERVER_LOG = PROJECT_ROOT / "_tools" / "comfy_server.log"
SERVER_PID = PROJECT_ROOT / "_tools" / "comfy_server.pid"
SERVER = "http://127.0.0.1:8188"

CHECKPOINT = "animagine-xl-4.0-opt.safetensors"

# Recommended by the Animagine XL 4.0 model card.
QUALITY_TAGS = "masterpiece, high score, great score, absurdres"
NEGATIVE = (
    "lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, fewer digits, cropped, "
    "worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry"
)
STEPS = 28
CFG = 5.0
SAMPLER = "euler_ancestral"


def _request(path, payload=None, timeout=30):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(SERVER + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def server_is_up():
    try:
        _request("/system_stats", timeout=3)
        return True
    except (urllib.error.URLError, OSError, ValueError):
        return False


def start_server(wait_seconds=180):
    """Start ComfyUI in the background and wait until it answers."""
    if server_is_up():
        return
    log = open(SERVER_LOG, "w", encoding="utf-8")
    process = subprocess.Popen(
        [str(VENV_PYTHON), "main.py", "--listen", "127.0.0.1", "--port", "8188", "--disable-auto-launch"],
        cwd=str(COMFY_ROOT),
        stdout=log,
        stderr=subprocess.STDOUT,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_NO_WINDOW,   # no console window on the desktop
    )
    SERVER_PID.write_text(str(process.pid), encoding="utf-8")
    deadline = time.time() + wait_seconds
    while time.time() < deadline:
        if server_is_up():
            return
        if process.poll() is not None:
            raise RuntimeError(f"ComfyUI stopped while starting. See {SERVER_LOG}")
        time.sleep(2)
    raise TimeoutError(f"ComfyUI did not answer within {wait_seconds} s. See {SERVER_LOG}")


def stop_server():
    """Stop the server started by start_server, which frees the graphics memory."""
    if SERVER_PID.exists():
        process_id = SERVER_PID.read_text(encoding="utf-8").strip()
        subprocess.run(["taskkill", "/PID", process_id, "/T", "/F"], capture_output=True)
        SERVER_PID.unlink()


def run(workflow, timeout=900):
    """Queue a workflow, wait for it, and return the paths of the images it saved."""
    prompt_id = _request("/prompt", {"prompt": workflow, "client_id": uuid.uuid4().hex})["prompt_id"]
    deadline = time.time() + timeout
    while time.time() < deadline:
        history = _request(f"/history/{prompt_id}")
        if prompt_id in history:
            entry = history[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(f"ComfyUI reported an error: {json.dumps(status.get('messages', []))[:1500]}")
            paths = []
            for node_output in entry.get("outputs", {}).values():
                for picture in node_output.get("images", []):
                    paths.append(COMFY_ROOT / "output" / picture.get("subfolder", "") / picture["filename"])
            return paths
        time.sleep(1.0)
    raise TimeoutError("the image job did not finish in time")


def _sampling_nodes(positive, negative, seed, denoise, latent_source, steps, cfg):
    return {
        "checkpoint": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": CHECKPOINT}},
        "positive": {"class_type": "CLIPTextEncode", "inputs": {"text": positive, "clip": ["checkpoint", 1]}},
        "negative": {"class_type": "CLIPTextEncode", "inputs": {"text": negative, "clip": ["checkpoint", 1]}},
        "sampler": {
            "class_type": "KSampler",
            "inputs": {
                "seed": seed, "steps": steps, "cfg": cfg, "sampler_name": SAMPLER, "scheduler": "normal", "denoise": denoise,
                "model": ["checkpoint", 0], "positive": ["positive", 0], "negative": ["negative", 0], "latent_image": latent_source,
            },
        },
        "decode": {"class_type": "VAEDecode", "inputs": {"samples": ["sampler", 0], "vae": ["checkpoint", 2]}},
    }


def text_to_image(positive, width, height, seed, negative=NEGATIVE, batch=1, prefix="dm", steps=STEPS, cfg=CFG):
    workflow = _sampling_nodes(positive, negative, seed, 1.0, ["latent", 0], steps, cfg)
    workflow["latent"] = {"class_type": "EmptyLatentImage", "inputs": {"width": width, "height": height, "batch_size": batch}}
    workflow["save"] = {"class_type": "SaveImage", "inputs": {"filename_prefix": prefix, "images": ["decode", 0]}}
    return run(workflow)


def _send_to_input_folder(image_path):
    """ComfyUI loads pictures from its own input folder."""
    target = COMFY_ROOT / "input" / f"{uuid.uuid4().hex[:10]}_{Path(image_path).name}"
    shutil.copy2(image_path, target)
    return target.name


def image_to_image(image_path, positive, seed, denoise, negative=NEGATIVE, width=None, height=None, prefix="dm_i2i", steps=STEPS, cfg=CFG):
    """Redraw a picture. With width and height given it is enlarged first, which adds detail at the new size."""
    workflow = _sampling_nodes(positive, negative, seed, denoise, ["encode", 0], steps, cfg)
    workflow["load"] = {"class_type": "LoadImage", "inputs": {"image": _send_to_input_folder(image_path)}}
    pixels = ["load", 0]
    if width and height:
        workflow["scale"] = {
            "class_type": "ImageScale",
            "inputs": {"image": ["load", 0], "upscale_method": "lanczos", "width": width, "height": height, "crop": "disabled"},
        }
        pixels = ["scale", 0]
    workflow["encode"] = {"class_type": "VAEEncode", "inputs": {"pixels": pixels, "vae": ["checkpoint", 2]}}
    workflow["save"] = {"class_type": "SaveImage", "inputs": {"filename_prefix": prefix, "images": ["decode", 0]}}
    return run(workflow)


def inpaint(image_path, mask_path, positive, seed, denoise, negative=NEGATIVE, prefix="dm_inpaint", steps=STEPS, cfg=CFG):
    """Redraw only the white area of the mask. The rest of the picture is kept."""
    workflow = _sampling_nodes(positive, negative, seed, denoise, ["masked", 0], steps, cfg)
    workflow["load"] = {"class_type": "LoadImage", "inputs": {"image": _send_to_input_folder(image_path)}}
    workflow["mask"] = {"class_type": "LoadImageMask", "inputs": {"image": _send_to_input_folder(mask_path), "channel": "red"}}
    workflow["encode"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["load", 0], "vae": ["checkpoint", 2]}}
    workflow["masked"] = {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["encode", 0], "mask": ["mask", 0]}}
    workflow["save"] = {"class_type": "SaveImage", "inputs": {"filename_prefix": prefix, "images": ["decode", 0]}}
    return run(workflow)


CONTROLNET = "controlnet-union-sdxl-promax.safetensors"


def paint_background(block_in_path, layout_path, positive, seed, denoise=0.6, line_strength=0.7, line_until=0.8,
                     negative=NEGATIVE, width=None, height=None, prefix="dm_bg", steps=STEPS, cfg=CFG):
    """Paint a background over a flat-colour block-in while the layout's lines hold the perspective.

    `layout_path` is the line drawing with white lines on black. This is the digital form of
    the studio process: the layout fixes the drawing, the block-in fixes colour and light,
    and the painting adds material and detail on top.
    """
    workflow = _sampling_nodes(positive, negative, seed, denoise, ["encode", 0], steps, cfg)
    workflow["load"] = {"class_type": "LoadImage", "inputs": {"image": _send_to_input_folder(block_in_path)}}
    workflow["lines"] = {"class_type": "LoadImage", "inputs": {"image": _send_to_input_folder(layout_path)}}
    pixels, lines = ["load", 0], ["lines", 0]
    if width and height:
        for name, source in (("scale", "load"), ("scale_lines", "lines")):
            workflow[name] = {
                "class_type": "ImageScale",
                "inputs": {"image": [source, 0], "upscale_method": "lanczos", "width": width, "height": height, "crop": "disabled"},
            }
        pixels, lines = ["scale", 0], ["scale_lines", 0]
    workflow["encode"] = {"class_type": "VAEEncode", "inputs": {"pixels": pixels, "vae": ["checkpoint", 2]}}
    workflow["controlnet"] = {"class_type": "ControlNetLoader", "inputs": {"control_net_name": CONTROLNET}}
    workflow["line_control"] = {"class_type": "SetUnionControlNetType", "inputs": {"control_net": ["controlnet", 0], "type": "canny/lineart/anime_lineart/mlsd"}}
    workflow["guided"] = {
        "class_type": "ControlNetApplyAdvanced",
        "inputs": {
            "positive": ["positive", 0], "negative": ["negative", 0], "control_net": ["line_control", 0], "image": lines,
            "strength": line_strength, "start_percent": 0.0, "end_percent": line_until, "vae": ["checkpoint", 2],
        },
    }
    workflow["sampler"]["inputs"]["positive"] = ["guided", 0]
    workflow["sampler"]["inputs"]["negative"] = ["guided", 1]
    workflow["save"] = {"class_type": "SaveImage", "inputs": {"filename_prefix": prefix, "images": ["decode", 0]}}
    return run(workflow)
