"""Frame-by-frame study of an animation clip.

Used for two jobs:

1. Research: measure how a reference clip is timed (how long each picture is held,
   where the flash frames are) and lay its frames out for reading.
2. Quality control: run the same measurements on our own shots and compare.

Needs PyAV (`av`), NumPy and Pillow.

    python 03_anime/tools/frame_study.py path/to/clip.mp4 --sheet 180 220

What "picture" means here: the finished frame. A camera move, a screen shake or a
light change makes a new picture even when the character drawing underneath is held,
so the rate of pictures is an upper limit on the rate of drawings.
"""

from __future__ import annotations

import argparse
import io
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

SMALL_SIZE = (142, 80)          # pictures are compared at this size
SAME_PICTURE_LIMIT = 1.0        # mean difference (0 to 255) below which two frames count as one picture


def analyse_clip(clip_path):
    """Decode every frame and record how much it differs from the one before, and its palette."""
    container = av.open(str(clip_path))
    stream = container.streams.video[0]
    frames_per_second = float(stream.average_rate)

    thumbnails, small_frames = [], []
    luma, low_saturation, dark, white = [], [], [], []
    for frame in container.decode(video=0):
        picture = Image.fromarray(frame.to_ndarray(format="rgb24"))
        half = picture.resize((picture.width // 2, picture.height // 2), Image.BILINEAR)
        buffer = io.BytesIO()
        half.save(buffer, format="JPEG", quality=85)
        thumbnails.append(buffer.getvalue())

        small = np.asarray(half.resize(SMALL_SIZE, Image.BILINEAR), dtype=np.float32)
        small_frames.append(small.mean(axis=2))
        maximum = small.max(axis=2)
        minimum = small.min(axis=2)
        saturation = np.where(maximum > 0, (maximum - minimum) / np.maximum(maximum, 1), 0)
        value = maximum / 255.0
        luma.append(float(small.mean()))
        low_saturation.append(float((saturation < 0.12).mean()))
        dark.append(float((value < 0.14).mean()))
        white.append(float(((value > 0.90) & (saturation < 0.15)).mean()))
    container.close()

    differences = np.abs(np.diff(np.stack(small_frames), axis=0)).mean(axis=(1, 2))
    return {
        "fps": frames_per_second,
        "frame_count": len(thumbnails),
        "thumbnails": thumbnails,
        "differences": np.concatenate([[255.0], differences]),     # frame 0 always starts a picture
        "luma": np.array(luma),
        "low_saturation": np.array(low_saturation),
        "dark": np.array(dark),
        "white": np.array(white),
    }


def exposure_lengths(differences, limit=SAME_PICTURE_LIMIT):
    """How many frames each picture stays on screen: 1 is "on ones", 2 "on twos", and so on."""
    lengths = []
    current = 1
    for difference in differences[1:]:
        if difference >= limit:
            lengths.append(current)
            current = 1
        else:
            current += 1
    lengths.append(current)
    return np.array(lengths)


def exposure_shares(lengths):
    """Share of screen time spent on ones, twos, threes, fours, short holds and long holds."""
    total = lengths.sum()
    groups = {
        "ones": lengths == 1,
        "twos": lengths == 2,
        "threes": lengths == 3,
        "fours": lengths == 4,
        "5 to 8": (lengths >= 5) & (lengths <= 8),
        "9 plus": lengths >= 9,
    }
    return {name: float(lengths[selector].sum() / total) for name, selector in groups.items()}


def find_flash_events(analysis, window=8, longest=5):
    """Runs of up to `longest` frames whose brightness or colourfulness breaks from the frames before."""
    luma, low_saturation = analysis["luma"], analysis["low_saturation"]
    dark, white = analysis["dark"], analysis["white"]
    unusual = np.zeros(analysis["frame_count"], dtype=bool)
    for index in range(window, analysis["frame_count"]):
        brightness_jump = abs(luma[index] - np.median(luma[index - window:index])) > 55
        colour_drop = low_saturation[index] - np.median(low_saturation[index - window:index]) > 0.45
        black_and_white = dark[index] + white[index] > 0.80 and dark[index] > 0.1 and white[index] > 0.1
        unusual[index] = brightness_jump or colour_drop or black_and_white

    events = []
    index = 0
    while index < len(unusual):
        if not unusual[index]:
            index += 1
            continue
        end = index
        while end + 1 < len(unusual) and unusual[end + 1]:
            end += 1
        if end - index + 1 <= longest:
            events.append((index, end))
        index = end + 1
    return events


def palette_concentration(picture, colours=6, top=3):
    """Share of the frame covered by its `top` most common colours after reducing it to a few colours."""
    quantised = picture.convert("RGB").quantize(colors=colours, method=Image.MEDIANCUT)
    counts = sorted(quantised.getcolors(), reverse=True)[:top]
    palette = quantised.getpalette()
    total = picture.width * picture.height
    names = ["#{:02X}{:02X}{:02X}".format(*palette[index * 3:index * 3 + 3]) for _, index in counts]
    return sum(count for count, _ in counts) / total, names


def contact_sheet(analysis, frame_numbers, columns=8, cell_width=212):
    """Frames laid out in reading order. Grey labels mark frames that repeat the picture before them."""
    cell_height = int(cell_width * 240 / 427)
    label_height = 16
    rows = (len(frame_numbers) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * cell_width, rows * (cell_height + label_height)), (24, 24, 24))
    pen = ImageDraw.Draw(sheet)
    for position, frame_number in enumerate(frame_numbers):
        thumbnail = Image.open(io.BytesIO(analysis["thumbnails"][frame_number])).resize((cell_width - 2, cell_height), Image.BILINEAR)
        left = (position % columns) * cell_width
        top = (position // columns) * (cell_height + label_height)
        sheet.paste(thumbnail, (left + 1, top + label_height))
        is_new = analysis["differences"][frame_number] >= SAME_PICTURE_LIMIT
        pen.text((left + 3, top + 2), f"f{frame_number} " + ("NEW" if is_new else "hold"), fill=(235, 235, 235) if is_new else (120, 120, 120))
    return sheet


def report(clip_path):
    analysis = analyse_clip(clip_path)
    lengths = exposure_lengths(analysis["differences"])
    seconds = analysis["frame_count"] / analysis["fps"]
    print(f"{Path(clip_path).name}: {analysis['frame_count']} frames at {analysis['fps']:.3f} fps = {seconds:.1f} s")
    print(f"  {len(lengths)} pictures, {len(lengths) / seconds:.1f} per second")
    print("  screen time: " + ", ".join(f"{name} {share * 100:.0f}%" for name, share in exposure_shares(lengths).items()))
    print("  flash events: " + ", ".join(f"{start}-{end}" for start, end in find_flash_events(analysis)))
    return analysis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("clip", help="video file to study")
    parser.add_argument("--sheet", nargs=2, type=int, metavar=("FIRST", "LAST"), help="also save a contact sheet of these frames next to the clip")
    arguments = parser.parse_args()

    result = report(arguments.clip)
    if arguments.sheet:
        first, last = arguments.sheet
        sheet_path = Path(arguments.clip).with_name(f"{Path(arguments.clip).stem}_frames_{first}_{last}.png")
        contact_sheet(result, list(range(first, min(last, result["frame_count"] - 1) + 1))).save(sheet_path)
        print(f"  contact sheet: {sheet_path}")
