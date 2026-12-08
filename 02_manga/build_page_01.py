"""Build manga page 1 (the Prologue in one page) from the key art.

Layout, script and sound effects follow 02_manga/PAGE_01_PLAN.md. The page reads
right to left. Lettering is always added here, never generated with the art.

    python 02_manga/build_page_01.py
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

PROJECT_ROOT = Path(__file__).resolve().parents[1]
KEY_ART = PROJECT_ROOT / "02_manga" / "page_01" / "key_art"
FONTS = PROJECT_ROOT / "02_manga" / "_fonts"
OUTPUT = PROJECT_ROOT / "02_manga" / "page_01" / "page_01.png"

PAGE_WIDTH, PAGE_HEIGHT = 2000, 2900
GUTTER = 18
BORDER = 5
SAFE = 150                       # lettering keeps this far from the page edge (rule M12)

BLACK = (10, 8, 16)
WHITE = (255, 255, 255)
VIOLET = (138, 60, 255)
CRIMSON = (255, 46, 99)
CYAN = (41, 182, 255)

DIALOGUE = FONTS / "ComicNeue-Bold.ttf"
SHOUT = FONTS / "Bangers-Regular.ttf"
HEAVY_KANA = FONTS / "DelaGothicOne-Regular.ttf"
ROUGH_KANA = FONTS / "ReggaeOne-Regular.ttf"
LOGO = FONTS / "Anton-Regular.ttf"
SCREEN = FONTS / "ShareTechMono-Regular.ttf"
LABEL = FONTS / "Rajdhani-Bold.ttf"
MINCHO = FONTS / "ShipporiMinchoB1-ExtraBold.ttf"


# ------------------------------------------------------------------------------ layout

def panel_one_bottom(x):
    return 892 - 40 * x / PAGE_WIDTH


def divider(y):
    """Right edge of the left column: it leans, following the left edge of panel 2."""
    return 900 - 60 * (y - 892) / (1570 - 892) - GUTTER


def strip_bottom(x):
    return 1800 + 80 * (x - 40) / 1920


PANELS = {
    "P1": [(0, 0), (PAGE_WIDTH, 0), (PAGE_WIDTH, panel_one_bottom(PAGE_WIDTH)), (0, panel_one_bottom(0))],
    "P2": [(900, panel_one_bottom(900) + GUTTER), (1960, panel_one_bottom(1960) + GUTTER), (1960, 1570), (840, 1570)],
    "P3": [(40, panel_one_bottom(40) + GUTTER), (882, panel_one_bottom(882) + GUTTER), (divider(1215), 1215), (40, 1215)],
    "P4": [(40, 1233), (divider(1233), 1233), (divider(1570), 1570), (40, 1570)],
    "P5": [(40, 1588), (1960, 1588), (1960, strip_bottom(1960)), (40, strip_bottom(40))],
    "P6": [(0, strip_bottom(0) + GUTTER), (PAGE_WIDTH, strip_bottom(PAGE_WIDTH) + GUTTER), (PAGE_WIDTH, PAGE_HEIGHT), (0, PAGE_HEIGHT)],
}


def bounds(polygon):
    xs = [point[0] for point in polygon]
    ys = [point[1] for point in polygon]
    return int(math.floor(min(xs))), int(math.floor(min(ys))), int(math.ceil(max(xs))), int(math.ceil(max(ys)))


def cover(picture, size, focus=(0.5, 0.5), zoom=1.0):
    """Scale and crop a picture so it fills `size`. `focus` is the point kept in view, as fractions."""
    target_width, target_height = size
    scale = max(target_width / picture.width, target_height / picture.height) * zoom
    resized = picture.resize((round(picture.width * scale), round(picture.height * scale)), Image.LANCZOS)
    left = round((resized.width - target_width) * focus[0])
    top = round((resized.height - target_height) * focus[1])
    return resized.crop((left, top, left + target_width, top + target_height))


def place_panel(page, name, art):
    polygon = PANELS[name]
    left, top, right, bottom = bounds(polygon)
    mask = Image.new("L", (right - left, bottom - top), 0)
    ImageDraw.Draw(mask).polygon([(x - left, y - top) for x, y in polygon], fill=255)
    page.paste(art, (left, top), mask)


def draw_borders(page):
    pen = ImageDraw.Draw(page)
    for polygon in PANELS.values():
        pen.line(polygon + [polygon[0]], fill=BLACK, width=BORDER, joint="curve")


# --------------------------------------------------------------------------- lettering

def font(path, size):
    return ImageFont.truetype(str(path), size)


def wrap(text, text_font, max_width):
    lines, current = [], ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if text_font.getlength(candidate) <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit(text, font_path, max_width, max_height, largest, smallest=18, spacing=1.14):
    for size in range(largest, smallest - 1, -1):
        text_font = font(font_path, size)
        lines = wrap(text, text_font, max_width)
        if len(lines) * size * spacing <= max_height and all(text_font.getlength(line) <= max_width for line in lines):
            return text_font, lines, size
    text_font = font(font_path, smallest)
    return text_font, wrap(text, text_font, max_width), smallest


def write_lines(pen, lines, text_font, size, center, fill, spacing=1.14, stroke=0, stroke_fill=None):
    total = len(lines) * size * spacing
    y = center[1] - total / 2 + size * spacing / 2
    for line in lines:
        pen.text((center[0], y), line, font=text_font, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=stroke_fill)
        y += size * spacing


def speech_balloon(page, center, size, text, tail=None, largest=40):
    """A white oval with a black outline and an optional tail pointing at the speaker."""
    pen = ImageDraw.Draw(page)
    cx, cy = center
    half_width, half_height = size[0] / 2, size[1] / 2
    outline = 5
    tail_polygon = None
    if tail:
        angle = math.atan2(tail[1] - cy, tail[0] - cx)
        base = (cx + half_width * 0.82 * math.cos(angle), cy + half_height * 0.82 * math.sin(angle))
        normal = (-math.sin(angle), math.cos(angle))
        spread = 26
        tail_polygon = [
            (base[0] + normal[0] * spread, base[1] + normal[1] * spread),
            (base[0] - normal[0] * spread, base[1] - normal[1] * spread),
            tail,
        ]
        pen.polygon(tail_polygon, fill=BLACK)
        pen.line(tail_polygon + [tail_polygon[0]], fill=BLACK, width=outline * 2, joint="curve")
    pen.ellipse([cx - half_width - outline, cy - half_height - outline, cx + half_width + outline, cy + half_height + outline], fill=BLACK)
    pen.ellipse([cx - half_width, cy - half_height, cx + half_width, cy + half_height], fill=WHITE)
    if tail_polygon:
        pen.polygon(tail_polygon, fill=WHITE)
    text_font, lines, text_size = fit(text, DIALOGUE, size[0] * 0.74, size[1] * 0.70, largest)
    write_lines(pen, lines, text_font, text_size, center, BLACK)


def burst_balloon(page, center, size, text, spikes=18, depth=0.24, seed=1, largest=46, text_font_path=SHOUT, fill=WHITE, ink=BLACK):
    """A spiky balloon for shouts and loudspeakers."""
    pen = ImageDraw.Draw(page)
    generator = random.Random(seed)
    points = []
    for index in range(spikes * 2):
        angle = index / (spikes * 2) * math.tau
        reach = 1.0 if index % 2 == 0 else 1.0 - depth * generator.uniform(0.7, 1.2)
        points.append((center[0] + size[0] / 2 * reach * math.cos(angle), center[1] + size[1] / 2 * reach * math.sin(angle)))
    pen.polygon(points, fill=fill)
    pen.line(points + [points[0]], fill=ink, width=5, joint="curve")
    text_font, lines, text_size = fit(text, text_font_path, size[0] * 0.60, size[1] * 0.56, largest)
    write_lines(pen, lines, text_font, text_size, center, ink, spacing=1.08)


def caption(page, box, text, fill=WHITE, ink=BLACK, edge=None, largest=38, font_path=DIALOGUE):
    pen = ImageDraw.Draw(page)
    left, top, right, bottom = box
    pen.rectangle(box, fill=fill, outline=edge or ink, width=4)
    text_font, lines, text_size = fit(text, font_path, right - left - 36, bottom - top - 22, largest)
    write_lines(pen, lines, text_font, text_size, ((left + right) / 2, (top + bottom) / 2), ink)


def sound_effect(page, characters, start, step, sizes, angle, font_path=HEAVY_KANA, fill=BLACK, edge=WHITE, edge_width=8, tilt_step=0.0):
    """Hand-lettered sound effect: each character is placed and turned on its own."""
    x, y = start
    for index, character in enumerate(characters):
        size = sizes[min(index, len(sizes) - 1)]
        text_font = font(font_path, size)
        tile = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((size, size), character, font=text_font, fill=fill, anchor="mm", stroke_width=edge_width, stroke_fill=edge)
        tile = tile.rotate(angle + tilt_step * index, resample=Image.BICUBIC, expand=True)
        page.paste(tile, (round(x - tile.width / 2), round(y - tile.height / 2)), tile)
        x += step[0] * size / sizes[0]
        y += step[1] * size / sizes[0]


def glow_text(page, position, text, font_path, size, fill, glow, anchor="la", radius=10):
    layer = Image.new("RGB", page.size, (0, 0, 0))
    ImageDraw.Draw(layer).text(position, text, font=font(font_path, size), fill=glow, anchor=anchor)
    page.paste(ImageChops.screen(page, layer.filter(ImageFilter.GaussianBlur(radius))))
    ImageDraw.Draw(page).text(position, text, font=font(font_path, size), fill=fill, anchor=anchor)


# ------------------------------------------------------------------------- drawn parts

def explosion_strip(size, seed=5):
    """Panel 5, drawn flat: white heat, two warm bands, black focus lines, debris and glass in silhouette."""
    scale = 2
    width, height = size[0] * scale, size[1] * scale
    strip = Image.new("RGB", (width, height), (255, 122, 26))
    pen = ImageDraw.Draw(strip)
    generator = random.Random(seed)
    cx, cy = width * 0.56, height * 0.5

    for reach, colour in ((1.05, (255, 160, 60)), (0.78, (255, 226, 122)), (0.50, (255, 250, 225)), (0.30, WHITE)):
        pen.ellipse([cx - width * 0.62 * reach, cy - height * 1.7 * reach, cx + width * 0.62 * reach, cy + height * 1.7 * reach], fill=colour)

    for index in range(150):                                      # focus lines closing on the flash
        angle = index / 150 * math.tau + generator.uniform(-0.02, 0.02)
        outer = max(width, height) * 1.2
        inner = generator.uniform(0.16, 0.42) * width
        spread = generator.uniform(4, 16) * scale
        normal = (-math.sin(angle), math.cos(angle))
        far = (cx + outer * math.cos(angle), cy + outer * math.sin(angle))
        near = (cx + inner * math.cos(angle), cy + inner * 0.55 * math.sin(angle))
        colour = BLACK if generator.random() < 0.72 else (140, 30, 0)
        pen.polygon([(far[0] + normal[0] * spread, far[1] + normal[1] * spread), (far[0] - normal[0] * spread, far[1] - normal[1] * spread), near], fill=colour)

    for _ in range(70):                                           # debris
        angle = generator.uniform(0, math.tau)
        distance = generator.uniform(0.10, 0.50) * width
        x, y = cx + distance * math.cos(angle), cy + distance * 0.5 * math.sin(angle)
        reach = generator.uniform(6, 30) * scale
        corners = [(x + reach * generator.uniform(0.3, 1.0) * math.cos(angle + turn), y + reach * generator.uniform(0.3, 1.0) * math.sin(angle + turn)) for turn in (0.0, 1.7, 3.1, 4.6)]
        pen.polygon(corners, fill=BLACK)

    for _ in range(26):                                           # glass
        angle = generator.uniform(0, math.tau)
        distance = generator.uniform(0.08, 0.40) * width
        x, y = cx + distance * math.cos(angle), cy + distance * 0.5 * math.sin(angle)
        reach = generator.uniform(14, 44) * scale
        corners = [(x, y), (x + reach * math.cos(angle + 0.5), y + reach * math.sin(angle + 0.5)), (x + reach * 0.45 * math.cos(angle - 0.9), y + reach * 0.45 * math.sin(angle - 0.9))]
        pen.polygon(corners, fill=WHITE)
        pen.line(corners + [corners[0]], fill=BLACK, width=2 * scale, joint="curve")

    return strip.resize(size, Image.LANCZOS)


# ----------------------------------------------------------------------------- the page

def art(name):
    return Image.open(KEY_ART / f"{name}.png").convert("RGB")


def panel_size(name):
    left, top, right, bottom = bounds(PANELS[name])
    return right - left, bottom - top


def build():
    """Place the six panels and letter the page.

    The pictures are the composed key art (03_anime/build_key_art.py). Nothing is added to
    the art here except the explosion strip, which is drawn flat, and the lettering.
    """
    page = Image.new("RGB", (PAGE_WIDTH, PAGE_HEIGHT), WHITE)
    place_panel(page, "P1", cover(art("k1_hall"), panel_size("P1"), focus=(0.5, 0.58)))
    place_panel(page, "P2", cover(art("k2_hiyugo_close"), panel_size("P2"), focus=(0.72, 0.5)))
    place_panel(page, "P3", cover(art("k3_alarm"), panel_size("P3"), focus=(0.5, 0.71)))
    place_panel(page, "P4", cover(art("k4_eyes"), panel_size("P4"), focus=(0.5, 0.80)))
    place_panel(page, "P5", explosion_strip(panel_size("P5")))
    place_panel(page, "P6", cover(art("k6_awakening"), panel_size("P6"), focus=(0.5, 0.5)))
    draw_borders(page)
    letter(page)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    page.save(OUTPUT)
    return OUTPUT


def letter(page):
    pen = ImageDraw.Draw(page)

    # ---- P1: title, captions, screen label, hum
    glow_text(page, (150, 140), "DARK MATTER", LOGO, 160, WHITE, VIOLET, radius=18)
    pen.text((150, 140), "DARK MATTER", font=font(LOGO, 160), fill=WHITE, stroke_width=6, stroke_fill=BLACK)
    pen.text((156, 330), "THE MAGIC OF SCIENCE", font=font(LABEL, 56), fill=WHITE, stroke_width=5, stroke_fill=BLACK)
    pen.text((156, 418), "暗黒物質 ― 科学の魔法 ―", font=font(MINCHO, 44), fill=(220, 200, 255), stroke_width=4, stroke_fill=BLACK)
    pen.text((156, 398), "ダークマター", font=font(MINCHO, 20), fill=(220, 200, 255), stroke_width=3, stroke_fill=BLACK)

    caption(page, (1560, 150, 1850, 226), "YEAR 3031.", largest=44)
    caption(page, (1400, 250, 1850, 420), "FIVE YEARS AGO, HUMANITY FOUND IT DRIFTING IN THE DARK BETWEEN THE STARS.", largest=36)
    caption(page, (150, 630, 640, 790), "A LIVING CELL OF THE GALAXY, ONE THAT DOES ANYTHING IT IS COMMANDED TO.", largest=36)

    for line_number, line in enumerate(("DARK MATTER CELL", "CONTAINMENT 01", "STATUS: STABLE")):
        pen.text((1150, 470 + line_number * 30), line, font=font(SCREEN, 26), fill=(150, 235, 255), stroke_width=2, stroke_fill=(0, 20, 50))
    sound_effect(page, "ブゥゥゥン", (760, 520), (0, 62), [60, 52, 46, 40, 36], 0, font_path=ROUGH_KANA, fill=(160, 235, 255), edge=(0, 22, 60), edge_width=5)

    # ---- P2: two balloons, read from the top down, and the name tag
    speech_balloon(page, (1130, 1030), (500, 250), "LIGHT. HEAT. EVEN GRAVITY. GIVE IT THE RIGHT COMMAND AND IT REWRITES THEM ALL.", tail=(1440, 1190), largest=34)
    speech_balloon(page, (1090, 1370), (450, 240), "THIS ISN'T MATTER... IT'S MAGIC WE HAVEN'T FINISHED THE MATH FOR.", tail=(1420, 1260), largest=34)
    caption(page, (1400, 1470, 1850, 1546), "HIYUGO SHIGARAKI (15)  GENIUS INVENTOR", fill=BLACK, ink=WHITE, edge=CYAN, largest=28, font_path=LABEL)

    # ---- P3: the loudspeaker and the alarm
    burst_balloon(page, (640, 1070), (400, 262), "WARNING. DARK MATTER CELL DETECTED INSIDE REACTOR 3. ALL PERSONNEL, EVACUATE IMMEDIATELY.", spikes=20, depth=0.14, seed=3, largest=26, text_font_path=DIALOGUE)
    sound_effect(page, "ビーッ", (95, 960), (46, 4), [52, 46, 42], -8, font_path=HEAVY_KANA, fill=(255, 60, 60), edge=WHITE, edge_width=5)

    # ---- P4: the shout from off-panel and his thought
    burst_balloon(page, (456, 1292), (400, 124), "HIYUGO! WHAT ARE YOU DOING?! RUN!!", spikes=16, depth=0.26, seed=8, largest=34)
    caption(page, (270, 1500, 640, 1560), "...THEN WHAT COMMAND DID IT HEAR IN THERE?", largest=22)

    # ---- P5: only the sound
    sound_effect(page, "ドォォォン", (560, 1716), (236, 10), [200, 176, 156, 176, 220], -4, font_path=HEAVY_KANA, fill=BLACK, edge=WHITE, edge_width=12, tilt_step=-1.5)
    sound_effect(page, "カッ", (215, 1668), (76, -8), [82, 70], 10, font_path=ROUGH_KANA, fill=WHITE, edge=BLACK, edge_width=7)

    # ---- P6: narration and sound, read from the right
    caption(page, (1440, 1990, 1850, 2076), "THAT DAY, I DIED.", fill=BLACK, ink=WHITE, edge=VIOLET, largest=44)
    caption(page, (150, 2420, 610, 2590), "AND THE DARK OBEYED A COMMAND NO MACHINE HAD EVER GIVEN IT.", fill=BLACK, ink=WHITE, edge=VIOLET, largest=34)
    glow_text(page, (1530, 2610), "LIVE.", LOGO, 210, WHITE, CRIMSON, anchor="mm", radius=22)
    pen.text((1530, 2610), "LIVE.", font=font(LOGO, 210), fill=WHITE, stroke_width=8, stroke_fill=BLACK, anchor="mm")
    caption(page, (150, 2690, 780, 2776), "THAT WAS THE DAY SCIENCE BECAME MAGIC.", fill=BLACK, ink=WHITE, edge=CRIMSON, largest=36)

    sound_effect(page, "ドクン", (1210, 2420), (70, 16), [80, 72, 66], -10, font_path=HEAVY_KANA, fill=CRIMSON, edge=BLACK, edge_width=7)
    sound_effect(page, "バチバチ", (1560, 2250), (58, -22), [62, 56, 62, 56], 14, font_path=ROUGH_KANA, fill=(225, 190, 255), edge=BLACK, edge_width=6, tilt_step=7)
    # ズズズ follows the cells spiralling in, each letter turned a little further inward (rule M5)
    sound_effect(page, "ズズズ", (300, 2130), (84, 52), [96, 80, 64], -18, font_path=ROUGH_KANA, fill=BLACK, edge=VIOLET, edge_width=7, tilt_step=-14)


if __name__ == "__main__":
    print(build())
