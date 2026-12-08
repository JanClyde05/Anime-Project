"""Compose the key art of the Prologue: painted background + character layer + drawn props and effects.

This is the photography step. Every shot is assembled from the same parts:

  backgrounds  03_anime/sets/containment_hall/backgrounds/   one set design, four cameras
  cels         02_manga/page_01/cels/                        the character, cut out, per the character sheet
  the cell     tools/cel.py: dark_matter_cell()              one function draws it everywhere
  effects      fx/fx2d.py                                     flat drawn shapes

The results go to 02_manga/page_01/key_art/ and are used by both the manga page and the
animated cut, so the two always show the same pictures.

    python 03_anime/build_key_art.py
"""

from __future__ import annotations

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "03_anime" / "tools"))
sys.path.insert(0, str(PROJECT_ROOT / "03_anime" / "sets"))
sys.path.insert(0, str(PROJECT_ROOT / "03_anime" / "fx"))

import cel as cel_tools
import containment_hall as hall
import fx2d

BACKGROUNDS = PROJECT_ROOT / "03_anime" / "sets" / "containment_hall" / "backgrounds"
CELS = PROJECT_ROOT / "02_manga" / "page_01" / "cels"
KEY_ART = PROJECT_ROOT / "02_manga" / "page_01" / "key_art"
FONTS = PROJECT_ROOT / "02_manga" / "_fonts"

SIZE = (2016, 1152)
CAMERA_SCALE = SIZE[0] / 1344          # the layouts were drawn at 1344 x 768

VIOLET = (138, 60, 255)
CRIMSON = (255, 46, 99)
CYAN = (90, 216, 255)


def background(name):
    return Image.open(BACKGROUNDS / f"{name}.png").convert("RGB").resize(SIZE, Image.LANCZOS)


def cel(name):
    return Image.open(CELS / f"{name}.png").convert("RGBA")


def on_screen(camera_name, point):
    """Where a point of the hall (in metres) lands in the picture, and how far away it is."""
    (x, y), distance = hall.CAMERAS[camera_name].project(point)
    return (x * CAMERA_SCALE, y * CAMERA_SCALE), distance


def cells_in_column(picture, camera_name, count=18, hero=True):
    """The swarm inside the containment column: a double helix, far cells drawn first."""
    camera = hall.CAMERAS[camera_name]
    swarm = []
    for index in range(count):
        angle = index * 0.9 + (math.pi if index % 2 else 0.0)
        point = (0.85 * math.cos(angle), 1.5 + index * 0.34, hall.COLUMN_Z + 0.85 * math.sin(angle))
        swarm.append((point, 0.13 + 0.07 * (index % 3)))
    if hero:
        swarm.append(((0.0, 4.5, hall.COLUMN_Z), 0.42))
    drawn = []
    for point, size in swarm:
        screen, distance = on_screen(camera_name, point)
        drawn.append((distance, screen, camera.focal * CAMERA_SCALE * size / distance))
    for number, (distance, screen, radius) in enumerate(sorted(drawn, key=lambda item: -item[0])):
        cel_tools.dark_matter_cell(picture, screen, radius, seed=number)


# ------------------------------------------------------------------------------ shots

def wide_hall():
    """S1 / P1. The hall, the cells in the column, and Hiyugo small in the foreground, seen from behind."""
    picture = background("s1_wide")
    cells_in_column(picture, "s1_wide")

    feet, _ = on_screen("s1_wide", hall.HIYUGO_SPOT)
    head, _ = on_screen("s1_wide", (hall.HIYUGO_SPOT[0], hall.HIYUGO_HEIGHT, hall.HIYUGO_SPOT[2]))
    figure_height = feet[1] - head[1]
    figure = cel_tools.tint(cel("hiyugo_before_back"), (120, 150, 225), 0.72)
    figure = cel_tools.rim_light(figure, CYAN, (-5, -3), strength=0.8, softness=2.5)

    # his reflection in the polished floor, then the figure itself
    mirrored = figure.transpose(Image.FLIP_TOP_BOTTOM)
    faded = mirrored.getchannel("A").point(lambda value: value // 5)
    mirrored.putalpha(faded)
    reflection_layer = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    box = mirrored.getchannel("A").getbbox()
    mirrored = mirrored.crop(box)
    scale = figure_height / mirrored.height
    mirrored = mirrored.resize((round(mirrored.width * scale), round(mirrored.height * scale)), Image.LANCZOS)
    reflection_layer.paste(mirrored, (round(feet[0] - mirrored.width / 2), round(feet[1])), mirrored)
    picture.paste(reflection_layer.filter(ImageFilter.GaussianBlur(3)), (0, 0), reflection_layer.filter(ImageFilter.GaussianBlur(3)))
    cel_tools.place(picture, figure, feet=feet, height=figure_height)

    picture = cel_tools.bloom(picture, strength=0.42, radius=18, threshold=165)
    picture = cel_tools.shade(picture, (4, 8, 30), top=0.35, edges=0.45)
    return cel_tools.grain(picture, 3, 1)


def hiyugo_close():
    """S2 / P2. Hiyugo in close-up. The consoles behind him are out of focus."""
    picture = cel_tools.out_of_focus(background("s2_behind_hiyugo"), 9)
    picture = cel_tools.shade(picture, (4, 8, 30), edges=0.5, bottom=0.3)
    figure = cel_tools.tint(cel("hiyugo_before_bust"), (165, 190, 240), 0.55)
    figure = cel_tools.rim_light(figure, CYAN, (-7, -2), strength=1.0, softness=3.0)
    cel_tools.place(picture, figure, center=(1180, 640), scale=1.22)
    picture = cel_tools.bloom(picture, strength=0.35, radius=20, threshold=170)
    return cel_tools.grain(picture, 3, 2)


def alarm():
    """S3 / P3. The same hall under the alarm, with the warning projected in front of the column."""
    picture = background("s3_alarm")
    layer = Image.new("RGB", SIZE, (0, 0, 0))
    pen = ImageDraw.Draw(layer)
    cx, cy, reach = 640, 560, 250
    corners = [(cx, cy - reach), (cx + reach * 0.95, cy + reach * 0.72), (cx - reach * 0.95, cy + reach * 0.72)]
    pen.line(corners + [corners[0]], fill=(255, 236, 236), width=26, joint="curve")
    pen.rectangle([cx - 17, cy - 105, cx + 17, cy + 55], fill=(255, 236, 236))
    pen.ellipse([cx - 22, cy + 84, cx + 22, cy + 128], fill=(255, 236, 236))
    label = ImageFont.truetype(str(FONTS / "Rajdhani-Bold.ttf"), 76)
    pen.text((cx, cy + 250), "REACTOR 03", font=label, fill=(255, 236, 236), anchor="mm")
    pen.text((cx, cy + 330), "CRITICAL", font=label, fill=(255, 190, 190), anchor="mm")
    for stripe in range(0, SIZE[1], 8):                           # scan lines, so it reads as a projection
        pen.line([(cx - 330, stripe), (cx + 330, stripe)], fill=(0, 0, 0), width=2)
    halo = layer.filter(ImageFilter.GaussianBlur(26))
    red_halo = Image.merge("RGB", (halo.getchannel("R"), halo.getchannel("G").point(lambda value: value // 6), halo.getchannel("B").point(lambda value: value // 6)))
    picture = ImageChops.screen(ImageChops.screen(picture, red_halo), layer)
    picture = cel_tools.bloom(picture, strength=0.4, radius=18, threshold=170)
    picture = cel_tools.shade(picture, (30, 0, 4), edges=0.5)
    return cel_tools.grain(picture, 3, 3)


def lightning(pen, start, end, generator, colour, width, jitter=38, steps=9):
    points = []
    for index in range(steps + 1):
        amount = index / steps
        wobble = 0 if index in (0, steps) else jitter
        points.append((start[0] + (end[0] - start[0]) * amount + generator.uniform(-wobble, wobble), start[1] + (end[1] - start[1]) * amount + generator.uniform(-wobble, wobble)))
    pen.line(points, fill=colour, width=width, joint="curve")
    return points


def awakening():
    """S7 / P6. The ruin, the command effect drawn flat behind him, Hiyugo after the rebirth, the cells closing in."""
    picture = background("s7_ruin")
    picture = cel_tools.shade(picture, (6, 0, 20), top=0.5, edges=0.35)
    generator = random.Random(11)
    center = (1008, 520)

    # the command effect: spiral arms and rays, flat colour, behind the figure
    scale = 2
    effect = Image.new("RGBA", (SIZE[0] * scale, SIZE[1] * scale), (0, 0, 0, 0))
    pen = ImageDraw.Draw(effect)

    def scaled(points):
        return [(x * scale, y * scale) for x, y in points]

    for arm in range(3):
        start = 0.6 + arm * math.tau / 3
        pen.polygon(scaled(fx2d.spiral_arm(center, start, 150, 0.36, 3.5, 150, 8, 70, random.Random(arm))), fill=(26, 6, 51, 255))
        pen.polygon(scaled(fx2d.spiral_arm(center, start + 0.2, 150, 0.36, 3.3, 70, 7, 40, random.Random(10 + arm))), fill=VIOLET + (255,))
        pen.polygon(scaled(fx2d.spiral_arm(center, start + 0.42, 150, 0.36, 3.0, 20, 5, 10, random.Random(20 + arm))), fill=CRIMSON + (255,))
    for _ in range(18):
        angle = generator.uniform(0, math.tau)
        pen.polygon(scaled(fx2d.spike(center, angle, generator.uniform(230, 330), generator.uniform(620, 1150), generator.uniform(12, 34))), fill=(CRIMSON if generator.random() < 0.5 else VIOLET) + (255,))
    effect = effect.resize(SIZE, Image.LANCZOS)
    picture.paste(effect, (0, 0), effect)

    # violet lightning from the two large cells
    bolts = Image.new("RGB", SIZE, (0, 0, 0))
    bolt_pen = ImageDraw.Draw(bolts)
    large_cells = [((430, 420), 84), ((1610, 380), 70)]
    for (cell_center, _), target in zip(large_cells, ((800, 930), (1215, 930))):
        for _ in range(2):
            lightning(bolt_pen, cell_center, target, generator, (236, 214, 255), 7)
    glow = bolts.filter(ImageFilter.GaussianBlur(14))
    violet_glow = Image.merge("RGB", (glow.getchannel("R").point(lambda value: int(value * 0.62)), glow.getchannel("G").point(lambda value: int(value * 0.3)), glow.getchannel("B")))
    picture = ImageChops.screen(ImageChops.screen(picture, violet_glow), bolts)

    figure = cel_tools.rim_light(cel("hiyugo_after_front"), VIOLET, (6, -3), strength=1.0, softness=3.0)
    figure = cel_tools.rim_light(figure, CRIMSON, (-6, -3), strength=0.8, softness=3.0)
    cel_tools.place(picture, figure, center=(1008, 632), scale=0.86)

    # the cells: two large ones, and a spiral of small ones closing on his chest
    for number, (cell_center, radius) in enumerate(large_cells):
        cel_tools.dark_matter_cell(picture, cell_center, radius, seed=number)
    for index in range(12):
        turn = index / 12
        angle = 2.3 + turn * 4.8
        distance = 620 * (1 - turn) + 110
        cel_tools.dark_matter_cell(picture, (1008 + distance * math.cos(angle), 1000 + distance * 0.34 * math.sin(angle)), 8 + 20 * (1 - turn), seed=30 + index)

    embers = ImageDraw.Draw(picture)
    for _ in range(90):
        x, y = generator.uniform(0, SIZE[0]), generator.uniform(0, SIZE[1])
        radius = generator.uniform(1.5, 4.5)
        embers.ellipse([x - radius, y - radius, x + radius, y + radius], fill=generator.choice(((255, 122, 26), (255, 190, 90), CRIMSON)))

    picture = cel_tools.bloom(picture, strength=0.45, radius=18, threshold=175)
    return cel_tools.grain(picture, 3, 6)


SHOTS = {"k1_hall": wide_hall, "k2_hiyugo_close": hiyugo_close, "k3_alarm": alarm, "k6_awakening": awakening}


def build():
    KEY_ART.mkdir(parents=True, exist_ok=True)
    paths = {}
    for name, compose in SHOTS.items():
        paths[name] = KEY_ART / f"{name}.png"
        compose().save(paths[name])
    return paths


if __name__ == "__main__":
    for name, path in build().items():
        print(name, path)
