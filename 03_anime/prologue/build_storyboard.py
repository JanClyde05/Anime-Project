"""Draw the storyboard sheets (絵コンテ) of the Prologue from storyboard.json.

A storyboard gives every cut a number, a rough picture, stage directions, dialogue and
sound, and a length. The pictures here are deliberately rough: the hall's line layouts
from the set design, with simple marks for figures and camera moves. They fix staging
and timing, not drawing.

    python 03_anime/prologue/build_storyboard.py

Writes the sheets to _work/drafts/storyboard/ and the cut list to 03_anime/prologue/STORYBOARD.md.
"""

from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / "03_anime" / "sets"))
import containment_hall as hall

HERE = Path(__file__).resolve().parent
FONTS = PROJECT_ROOT / "02_manga" / "_fonts"
SHEETS = PROJECT_ROOT / "_work" / "drafts" / "storyboard"
APPROVED_EYES = PROJECT_ROOT / "02_manga" / "approved" / "hiyugo_eyes_close_up.png"
CELS = PROJECT_ROOT / "02_manga" / "page_01" / "cels"          # drafts on the desktop; a placeholder is drawn if absent

PICTURE = (560, 315)
PENCIL = 70
CLOSE_CAMERA = hall.Camera((1.6, 1.6, 15.5), (0.0, 4.6, hall.COLUMN_Z), 55.0)


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def frames(time_text):
    seconds, extra = time_text.split("+")
    return int(seconds) * 24 + int(extra)


def wrap(text, text_font, width):
    """Wrap text that may mix English words and Japanese, which has no spaces."""
    lines, line = [], ""
    for token in text.split(" "):
        pieces = [token] if text_font.getlength(token) <= width else list(token)
        for index, piece in enumerate(pieces):
            joiner = " " if (line and index == 0) else ""
            if text_font.getlength(line + joiner + piece) <= width:
                line += joiner + piece
            else:
                lines.append(line)
                line = piece
    if line:
        lines.append(line)
    return lines


# ---------------------------------------------------------------------- rough pictures

def layout_picture(camera, ruined=False):
    _, layout, _ = hall.render(camera, "ruin" if ruined else "normal", ruined)
    rough = layout.resize(PICTURE, Image.LANCZOS).point(lambda value: 255 if value > 200 else PENCIL + 40)
    return rough.convert("RGB")


def sketch_of(path, crop=None):
    """Turn a finished picture into a rough pencil sketch, for a storyboard panel."""
    if not Path(path).exists():
        return None
    picture = Image.open(path)
    if picture.mode == "RGBA":
        backdrop = Image.new("RGBA", picture.size, (255, 255, 255, 255))
        backdrop.alpha_composite(picture)
        picture = backdrop
    picture = picture.convert("L")
    if crop:
        picture = picture.crop(crop)
    picture = ImageOps.fit(picture, PICTURE, Image.LANCZOS, centering=(0.5, 0.35))
    edges = picture.filter(ImageFilter.GaussianBlur(1.2)).filter(ImageFilter.FIND_EDGES)
    edges = ImageOps.invert(ImageOps.autocontrast(edges)).point(lambda value: 255 if value > 215 else max(PENCIL, value - 60))
    return edges.convert("RGB")


def figure(pen, feet, head, fill=(190, 190, 190)):
    height = feet[1] - head[1]
    width = height * 0.30
    pen.polygon([(feet[0] - width * 0.5, feet[1]), (feet[0] + width * 0.5, feet[1]), (feet[0] + width * 0.4, head[1] + height * 0.2), (feet[0] - width * 0.4, head[1] + height * 0.2)], fill=fill, outline=(PENCIL,) * 3)
    radius = height * 0.11
    pen.ellipse([feet[0] - radius, head[1], feet[0] + radius, head[1] + 2 * radius], fill=fill, outline=(PENCIL,) * 3)


def scaled_point(camera, point):
    (x, y), _ = camera.project(point)
    return (x * PICTURE[0] / camera.width, y * PICTURE[1] / camera.height)


def cells(pen, centers, radius):
    for x, y in centers:
        pen.ellipse([x - radius - 2, y - radius - 2, x + radius + 2, y + radius + 2], outline=(PENCIL,) * 3, width=2)
        pen.ellipse([x - radius, y - radius, x + radius, y + radius], fill=(20, 20, 20))


def placeholder_bust(pen):
    pen.ellipse([210, 40, 370, 210], outline=(PENCIL,) * 3, width=3)
    pen.polygon([(150, 315), (430, 315), (380, 215), (200, 215)], outline=(PENCIL,) * 3)


def picture_for(name):
    generator = random.Random(name)
    if name in ("hall_wide", "hall_wide_alarm"):
        camera = hall.CAMERAS["s1_wide"]
        picture = layout_picture(camera)
        pen = ImageDraw.Draw(picture)
        figure(pen, scaled_point(camera, hall.HIYUGO_SPOT), scaled_point(camera, (hall.HIYUGO_SPOT[0], hall.HIYUGO_HEIGHT, hall.HIYUGO_SPOT[2])))
        cells(pen, [scaled_point(camera, (0.7 * math.cos(i * 0.9), 1.6 + i * 0.5, hall.COLUMN_Z + 0.7 * math.sin(i * 0.9))) for i in range(12)], 3)
        if name == "hall_wide_alarm":
            for spot in ((-3.5, 0, 9.0), (-1.0, 0, 15.0), (4.5, 0, 17.0)):
                feet = scaled_point(camera, spot)
                head = scaled_point(camera, (spot[0], 1.7, spot[2]))
                figure(pen, feet, head, fill=(60, 60, 60))
                pen.line([(feet[0] - 8, (feet[1] + head[1]) / 2), (feet[0] - 44, (feet[1] + head[1]) / 2)], fill=(PENCIL,) * 3, width=3)
                pen.polygon([(feet[0] - 44, (feet[1] + head[1]) / 2 - 7), (feet[0] - 58, (feet[1] + head[1]) / 2), (feet[0] - 44, (feet[1] + head[1]) / 2 + 7)], fill=(PENCIL,) * 3)
        return picture
    if name == "column_close":
        picture = layout_picture(CLOSE_CAMERA)
        pen = ImageDraw.Draw(picture)
        cells(pen, [scaled_point(CLOSE_CAMERA, (0.85 * math.cos(i * 0.9 + (math.pi if i % 2 else 0)), 1.5 + i * 0.34, hall.COLUMN_Z + 0.85 * math.sin(i * 0.9))) for i in range(18)], 6)
        return picture
    if name in ("hiyugo_bust", "hiyugo_face", "hiyugo_after"):
        source = CELS / ("hiyugo_after_front.png" if name == "hiyugo_after" else "hiyugo_before_bust.png")
        crop = (120, 60, 900, 500) if name == "hiyugo_face" else None
        picture = sketch_of(source, crop)
        if picture is None:
            picture = Image.new("RGB", PICTURE, "white")
            placeholder_bust(ImageDraw.Draw(picture))
        return picture
    if name == "cells_insert":
        picture = Image.new("RGB", PICTURE, (232, 232, 232))
        cells(ImageDraw.Draw(picture), [(170, 180), (290, 130), (400, 190)], 44)
        return picture
    if name == "alarm":
        picture = layout_picture(hall.CAMERAS["s3_alarm"])
        pen = ImageDraw.Draw(picture)
        pen.line([(178, 70), (268, 215), (88, 215), (178, 70)], fill=(PENCIL,) * 3, width=5)
        pen.line([(178, 115), (178, 170)], fill=(PENCIL,) * 3, width=7)
        pen.ellipse([171, 182, 185, 196], fill=(PENCIL,) * 3)
        return picture
    if name == "eyes":
        return sketch_of(APPROVED_EYES) or Image.new("RGB", PICTURE, "white")
    if name == "explosion":
        picture = Image.new("RGB", PICTURE, "white")
        pen = ImageDraw.Draw(picture)
        for index in range(46):
            angle = index / 46 * math.tau + generator.uniform(-0.05, 0.05)
            inner = generator.uniform(40, 110)
            pen.line([(280 + inner * math.cos(angle), 157 + inner * 0.6 * math.sin(angle)), (280 + 420 * math.cos(angle), 157 + 420 * math.sin(angle))], fill=(PENCIL,) * 3, width=generator.choice((2, 3, 5)))
        return picture
    if name == "black_point":
        picture = Image.new("RGB", PICTURE, (18, 18, 18))
        ImageDraw.Draw(picture).ellipse([272, 149, 288, 165], fill=(200, 160, 255))
        return picture
    if name == "ruin":
        picture = layout_picture(hall.CAMERAS["s7_ruin"], ruined=True)
        pen = ImageDraw.Draw(picture)
        pen.polygon([(330, 315), (470, 315), (452, 268), (420, 250), (386, 262), (350, 256)], fill=(205, 205, 205), outline=(PENCIL,) * 3)
        cells(pen, [(250 - i * 26, 240 + i * 6) for i in range(7)], 5)
        return picture
    picture = Image.new("RGB", PICTURE, (18, 18, 18))                # title
    ImageDraw.Draw(picture).text((280, 157), "DARK MATTER", font=font("Anton-Regular.ttf", 64), fill=(235, 235, 235), anchor="mm")
    return picture


def camera_marks(picture, camera):
    pen = ImageDraw.Draw(picture)
    if camera.startswith("T.U"):
        inset = 46 if "slight" not in camera else 20
        box = [inset * 16 / 9, inset, PICTURE[0] - inset * 16 / 9, PICTURE[1] - inset]
        pen.rectangle(box, outline=(200, 40, 40), width=3)
        for corner, target in (((4, 4), (box[0], box[1])), ((PICTURE[0] - 4, 4), (box[2], box[1])), ((4, PICTURE[1] - 4), (box[0], box[3])), ((PICTURE[0] - 4, PICTURE[1] - 4), (box[2], box[3]))):
            pen.line([corner, target], fill=(200, 40, 40), width=2)
    pen.rectangle([0, 0, PICTURE[0] - 1, PICTURE[1] - 1], outline=(30, 30, 30), width=3)


# ------------------------------------------------------------------------------ sheets

def build():
    board = json.loads((HERE / "storyboard.json").read_text(encoding="utf-8"))
    cuts = board["cuts"]
    total = sum(frames(cut["time"]) for cut in cuts)
    SHEETS.mkdir(parents=True, exist_ok=True)

    page_size, per_page, row_height, top = (1654, 2339), 5, 420, 190
    columns = {"cut": 50, "picture": 150, "action": 730, "dialogue": 1150, "time": 1530}
    paths, running = [], 0
    for page_number in range(math.ceil(len(cuts) / per_page)):
        sheet = Image.new("RGB", page_size, (250, 249, 244))
        pen = ImageDraw.Draw(sheet)
        pen.text((50, 44), "STORYBOARD  絵コンテ", font=font("RocknRollOne-Regular.ttf", 44), fill=(20, 20, 30))
        pen.text((50, 108), f"{board['title']}   /   {board['status']}", font=font("Rajdhani-Bold.ttf", 28), fill=(90, 96, 112))
        pen.text((page_size[0] - 50, 52), f"PAGE {page_number + 1} / {math.ceil(len(cuts) / per_page)}", font=font("Rajdhani-Bold.ttf", 32), fill=(20, 20, 30), anchor="ra")
        pen.text((page_size[0] - 50, 104), f"TOTAL {total // 24}+{total % 24:02d}", font=font("Rajdhani-Bold.ttf", 28), fill=(90, 96, 112), anchor="ra")
        for label, x in (("CUT", columns["cut"]), ("PICTURE", columns["picture"]), ("ACTION AND CAMERA", columns["action"]), ("DIALOGUE AND SOUND", columns["dialogue"]), ("TIME", columns["time"])):
            pen.text((x, top - 34), label, font=font("Rajdhani-Bold.ttf", 22), fill=(120, 126, 140))

        for row, cut in enumerate(cuts[page_number * per_page:(page_number + 1) * per_page]):
            y = top + row * row_height
            pen.line([(40, y), (page_size[0] - 40, y)], fill=(170, 170, 170), width=2)
            pen.text((columns["cut"], y + 24), cut["cut"], font=font("ShareTechMono-Regular.ttf", 30), fill=(20, 20, 30))

            picture = picture_for(cut["picture"])
            camera_marks(picture, cut["camera"])
            sheet.paste(picture, (columns["picture"], y + 24))
            pen.text((columns["picture"], y + 348), f"CAMERA: {cut['camera']}", font=font("Rajdhani-Bold.ttf", 24), fill=(200, 40, 40))

            action_font = font("Rajdhani-Bold.ttf", 23)
            line_y = y + 24
            for line in wrap(cut["action"], action_font, 395):
                pen.text((columns["action"], line_y), line, font=action_font, fill=(30, 30, 40))
                line_y += 28
            layer_font = font("Rajdhani-Bold.ttf", 19)
            line_y = max(line_y + 10, y + 250)
            for line in wrap("LAYERS: " + cut["layers"], layer_font, 395):
                pen.text((columns["action"], line_y), line, font=layer_font, fill=(40, 90, 160))
                line_y += 23

            dialogue_font = font("RocknRollOne-Regular.ttf", 21)
            line_y = y + 24
            for entry in cut["dialogue"]:
                for line in wrap(entry, dialogue_font, 355):
                    pen.text((columns["dialogue"], line_y), line, font=dialogue_font, fill=(30, 30, 40))
                    line_y += 30
                line_y += 10

            length = frames(cut["time"])
            running += length
            pen.text((columns["time"], y + 24), cut["time"], font=font("ShareTechMono-Regular.ttf", 30), fill=(20, 20, 30))
            pen.text((columns["time"], y + 66), f"{length} f", font=font("Rajdhani-Bold.ttf", 22), fill=(120, 126, 140))
            pen.text((columns["time"], y + 96), f"at {running // 24}+{running % 24:02d}", font=font("Rajdhani-Bold.ttf", 22), fill=(120, 126, 140))

        path = SHEETS / f"storyboard_p{page_number + 1}.png"
        sheet.save(path)
        paths.append(path)

    lines = [
        "# Storyboard of the Prologue", "",
        f"Status: {board['status']}. Total length {total // 24}+{total % 24:02d} (seconds + frames, 24 frames a second).", "",
        "The cut list is `storyboard.json`. This table and the drawn sheets are made from it by `build_storyboard.py`.", "",
        "| Cut | Time | Camera | Action | Dialogue and sound | Layers |", "| --- | --- | --- | --- | --- | --- |",
    ]
    for cut in cuts:
        lines.append(f"| {cut['cut']} | {cut['time']} | {cut['camera']} | {cut['action']} | {'<br>'.join(cut['dialogue'])} | {cut['layers']} |")
    (HERE / "STORYBOARD.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return paths, total


if __name__ == "__main__":
    sheet_paths, total_frames = build()
    for sheet_path in sheet_paths:
        print(sheet_path)
    print("total", total_frames, "frames")
