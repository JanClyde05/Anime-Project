"""Assemble Hiyugo's character sheet from the approved pictures.

The pictures are in 02_manga/character_sheets/hiyugo/ together with recipe.json, which
records the prompt and seed of each one. Run:

    python 02_manga/build_character_sheet.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PICTURES = PROJECT_ROOT / "02_manga" / "character_sheets" / "hiyugo"
FONTS = PROJECT_ROOT / "02_manga" / "_fonts"
OUTPUT = PROJECT_ROOT / "02_manga" / "character_sheets" / "hiyugo_sheet_v1.png"

PAPER = (244, 245, 248)
INK = (22, 24, 34)
SOFT_INK = (96, 104, 124)
ACCENT = (138, 60, 255)

# (label, picture, box to sample, how to sample)
PALETTE = [
    ("Hair, before", "state_before_front", (180, 150, 330, 300), "median"),
    ("Hair, after", "state_after_front", (280, 120, 420, 260), "bright"),
    ("Hair shadow, after", "state_after_front", (120, 220, 260, 380), "median"),
    ("Eyes, normal", "state_before_front", (245, 335, 335, 405), "saturated"),
    ("Eyes, commanding", "state_commanding_front", (250, 375, 345, 450), "saturated"),
    ("Eye core, commanding", "state_commanding_front", (265, 390, 330, 440), "bright"),
    ("Skin", "state_before_front", (380, 450, 480, 520), "median"),
    ("Coat", "state_before_front", (60, 1000, 180, 1150), "bright"),
    ("Coat shadow", "state_before_front", (60, 1000, 180, 1150), "dark"),
    ("Trim", "state_before_front", (600, 570, 720, 640), "saturated"),
    ("Turtleneck", "state_before_front", (400, 700, 480, 800), "dark"),
]

STATES = [
    ("state_before_front", "BEFORE THE INCIDENT", "Charcoal hair, normal brown eyes."),
    ("state_after_front", "AFTER THE REBIRTH, AT REST", "White hair. The same brown eyes."),
    ("state_commanding_front", "AFTER, WHILE COMMANDING", "Eyes turn violet with a crimson core and glow. Marks appear."),
]
SMALL_ROW = [
    ("view_profile", "PROFILE"),
    ("view_three_quarter", "THREE-QUARTER"),
    ("view_back", "BACK"),
    ("face_surprised", "SURPRISED"),
    ("face_serious", "SERIOUS"),
    ("face_fascinated", "FASCINATED"),
    ("face_after_calm", "AFTER: CALM"),
]


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def picture(name):
    return Image.open(PICTURES / f"{name}.png").convert("RGB")


def sample_colour(name, box, mode):
    pixels = np.asarray(picture(name).crop(box), dtype=np.float32).reshape(-1, 3)
    value = pixels.max(axis=1)
    saturation = (value - pixels.min(axis=1)) / np.maximum(value, 1)
    if mode == "median":
        chosen = np.median(pixels, axis=0)
    elif mode == "saturated":
        chosen = pixels[np.argsort(saturation)[-max(1, len(pixels) // 7):]].mean(axis=0)
    elif mode == "dark":
        chosen = pixels[np.argsort(value)[:max(1, len(pixels) // 5)]].mean(axis=0)
    else:
        chosen = pixels[np.argsort(value)[-max(1, len(pixels) // 5):]].mean(axis=0)
    return tuple(int(round(channel)) for channel in chosen)


def framed(image, size):
    resized = image.resize(size, Image.LANCZOS)
    pen = ImageDraw.Draw(resized)
    pen.rectangle([0, 0, size[0] - 1, size[1] - 1], outline=INK, width=3)
    return resized


def build():
    sheet = Image.new("RGB", (3200, 2130), PAPER)
    pen = ImageDraw.Draw(sheet)

    pen.text((60, 34), "HIYUGO SHIGARAKI", font=font("Anton-Regular.ttf", 96), fill=INK)
    pen.text((800, 60), "信楽ヒユゴ", font=font("DelaGothicOne-Regular.ttf", 54), fill=ACCENT)
    pen.text((1130, 76), "CHARACTER SHEET V1   /   DARK MATTER: THE MAGIC OF SCIENCE", font=font("Rajdhani-Bold.ttf", 36), fill=SOFT_INK)

    # the three states
    state_size = (620, 906)
    for index, (name, title, note) in enumerate(STATES):
        left = 60 + index * 660
        sheet.paste(framed(picture(name), state_size), (left, 180))
        pen.text((left, 1098), title, font=font("Rajdhani-Bold.ttf", 40), fill=INK)
        pen.text((left, 1144), note, font=font("Rajdhani-Bold.ttf", 26), fill=SOFT_INK)

    # full figure
    sheet.paste(framed(picture("view_full_body"), state_size), (2040, 180))
    pen.text((2040, 1098), "FULL FIGURE", font=font("Rajdhani-Bold.ttf", 40), fill=INK)
    pen.text((2040, 1144), "15 years old, about 165 cm, slim.", font=font("Rajdhani-Bold.ttf", 26), fill=SOFT_INK)

    # colour model
    pen.text((2720, 180), "COLOUR MODEL", font=font("Rajdhani-Bold.ttf", 40), fill=INK)
    for index, (label, name, box, mode) in enumerate(PALETTE):
        colour = sample_colour(name, box, mode)
        top = 240 + index * 78
        pen.rectangle([2720, top, 2790, top + 62], fill=colour, outline=INK, width=2)
        pen.text((2806, top + 2), label, font=font("Rajdhani-Bold.ttf", 28), fill=INK)
        pen.text((2806, top + 34), "#{:02X}{:02X}{:02X}".format(*colour), font=font("ShareTechMono-Regular.ttf", 24), fill=SOFT_INK)

    # views and expressions
    small_size = (420, 614)
    for index, (name, title) in enumerate(SMALL_ROW):
        left = 60 + index * 440
        sheet.paste(framed(picture(name), small_size), (left, 1250))
        pen.text((left, 1876), title, font=font("Rajdhani-Bold.ttf", 34), fill=INK)

    notes = [
        "Design rules: hair in large pointed clumps with one clump between the eyes. White coat with a high collar and aqua trim over a black turtleneck.",
        "The three states share one pose and one outfit, so the change can be animated by swapping the hair and the eyes while everything else holds.",
        "Made with Animagine XL 4.0 Opt. Prompts and seeds: 02_manga/character_sheets/hiyugo/recipe.json.",
    ]
    for index, line in enumerate(notes):
        pen.text((60, 1960 + index * 44), line, font=font("Rajdhani-Bold.ttf", 30), fill=SOFT_INK)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(build())
