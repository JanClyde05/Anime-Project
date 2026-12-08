"""Build the Prologue as a film, cut by cut, from the storyboard.

Every cut is assembled from fixed parts: one painted background, one character layer,
the cell prop and drawn effects. A drawing is never redrawn from frame to frame; it holds,
or it is swapped on twos or threes, so the character cannot drift.

    python 03_anime/prologue/build_prologue.py

Writes prologue.mp4 and a contact sheet to 03_anime/prologue/output/. No sound yet.
"""

from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
for folder in ("03_anime/tools", "03_anime/sets", "03_anime/fx"):
    sys.path.insert(0, str(ROOT / folder))
import cel as cel_tools
import containment_hall as hall
import fx2d

W, H, FPS = 960, 540, 24
FONTS = ROOT / "02_manga" / "_fonts"
BACKGROUNDS = ROOT / "03_anime" / "sets" / "containment_hall" / "backgrounds"
APPROVED = ROOT / "02_manga" / "approved"
DRAFT_CELS = ROOT / "02_manga" / "page_01" / "cels"
OUTPUT = ROOT / "03_anime" / "prologue" / "output"

VIOLET, CRIMSON, CYAN = (138, 60, 255), (255, 46, 99), (90, 216, 255)


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def subtitle(frame, words):
    if words:
        ImageDraw.Draw(frame).text((W / 2, H - 44), words, font=font("ComicNeue-Bold.ttf", 26), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    return frame


def zoomed(picture, zoom):
    crop_w, crop_h = picture.width / zoom, picture.height / zoom
    left, top = (picture.width - crop_w) / 2, (picture.height - crop_h) / 2
    return picture.resize((W, H), Image.LANCZOS, box=(left, top, left + crop_w, top + crop_h))


def ease(amount):
    amount = max(0.0, min(1.0, amount))
    return amount * amount * (3 - 2 * amount)


def brown_eyes(cel):
    """Colour correction to the approved close-up: his irises are brown."""
    pixels = np.asarray(cel.convert("RGBA")).astype(np.float32)
    rgb = pixels[..., :3] / 255.0
    value, low = rgb.max(axis=2), rgb.min(axis=2)
    delta = np.maximum(value - low, 1e-6)
    saturation = delta / np.maximum(value, 1e-6)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    hue = np.where(value == red, ((green - blue) / delta) % 6, np.where(value == green, (blue - red) / delta + 2, (red - green) / delta + 4)) * 60
    rows = np.arange(pixels.shape[0])[:, None]
    iris = (hue > 40) & (hue < 110) & (saturation > 0.12) & (value > 0.25) & (pixels[..., 3] > 0) & (rows < pixels.shape[0] * 0.6)
    brown = np.stack([value * 0.80, value * 0.48, value * 0.30], axis=2) * 255.0
    pixels[..., :3] = np.where(iris[..., None], np.clip(brown, 0, 255), pixels[..., :3])
    return Image.fromarray(pixels.astype(np.uint8), "RGBA")


def cells_layer(size, items, scale=2):
    """Cells drawn on a clear layer. items: (x, y, radius)."""
    layer = Image.new("RGBA", (size[0] * scale, size[1] * scale), (0, 0, 0, 0))
    pen = ImageDraw.Draw(layer)
    for x, y, radius in items:
        x, y, radius = x * scale, y * scale, radius * scale
        ring = radius * 1.12 + scale
        pen.ellipse([x - ring, y - ring, x + ring, y + ring], fill=VIOLET + (255,))
        pen.pieslice([x - ring, y - ring, x + ring, y + ring], 300, 120, fill=CRIMSON + (255,))
        pen.ellipse([x - radius, y - radius, x + radius, y + radius], fill=(0, 0, 0, 255))
    return layer.resize(size, Image.LANCZOS)


def dual_neon(picture):
    """ENV_02 of the consistency bible: a dark room, cyan light from the left and red from the right, as in the approved close-up."""
    base = np.asarray(ImageChops.multiply(picture, Image.new("RGB", picture.size, (70, 84, 118))), dtype=np.float32)
    xs = np.linspace(0, 1, picture.width, dtype=np.float32)[None, :, None]
    cyan = (np.clip((0.6 - xs) / 0.6, 0, 1) ** 1.6) * np.array([0, 229, 255], dtype=np.float32) * 0.45
    red = (np.clip((xs - 0.4) / 0.6, 0, 1) ** 1.6) * np.array([255, 0, 21], dtype=np.float32) * 0.50
    lit = 255 - (255 - base) * (1 - cyan / 255) * (1 - red / 255)
    return Image.fromarray(np.clip(lit, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------------------- cuts

def hall_with_hiyugo():
    picture = Image.open(BACKGROUNDS / "s1_wide_v2.png").convert("RGB").resize((1344, 768), Image.LANCZOS)
    camera = hall.CAMERAS["s1_wide"]
    feet, head = hall.figure_box(camera)
    figure = cel_tools.tint(Image.open(DRAFT_CELS / "hiyugo_before_back.png").convert("RGBA"), (205, 215, 235), 0.5)
    figure = cel_tools.rim_light(figure, CYAN, (-4, -2), strength=0.6, softness=2.0)
    cel_tools.place(picture, figure, feet=feet, height=feet[1] - head[1])
    return picture


def cut_hall(frames_count=120):
    """C001. The hall, wide. Slow track-up; the cells turn in the column on threes."""
    base = hall_with_hiyugo()
    camera = hall.CAMERAS["s1_wide"]
    frames, cached, cached_number = [], None, -1
    for frame_number in range(frames_count):
        drawing = frame_number // 3
        if drawing != cached_number:
            items = []
            for index in range(18):
                angle = index * 0.9 + drawing * 0.10 + (math.pi if index % 2 else 0.0)
                point = (0.85 * math.cos(angle), 1.5 + index * 0.34, hall.COLUMN_Z + 0.85 * math.sin(angle))
                (x, y), distance = camera.project(point)
                items.append((distance, x, y, camera.focal * (0.13 + 0.07 * (index % 3)) / distance))
            layer = cells_layer(base.size, [(x, y, radius) for _, x, y, radius in sorted(items, reverse=True)])
            cached = base.copy()
            cached.paste(layer, (0, 0), layer)
            cached = cached.crop((0, 6, 1344, 762))
            cached_number = drawing
        frame = zoomed(cached, 1.0 + 0.07 * ease(frame_number / frames_count))
        words = "Year 3031." if frame_number < 40 else ("Five years ago, humanity found it drifting in the dark between the stars." if frame_number >= 46 else "")
        frames.append(subtitle(frame, words))
    return frames


def cut_bust(frames_count=96):
    """C003. Hiyugo close. One held drawing; the light on him steps twice a second."""
    room = Image.open(BACKGROUNDS / "s1_wide_v2.png").convert("RGB").resize((1344, 768), Image.LANCZOS)
    back = cel_tools.out_of_focus(room.crop((760, 250, 1344, 579)).resize((W, H), Image.LANCZOS), 5)
    back = cel_tools.shade(back, (40, 60, 110), edges=0.45, bottom=0.25)
    bible_bust = ROOT / "03_anime" / "prologue" / "cels" / "hiyugo_bust_bible.png"       # drawn to 02_manga/CONSISTENCY_BIBLE.json
    figure = Image.open(bible_bust).convert("RGBA") if bible_bust.exists() else brown_eyes(Image.open(APPROVED / "hiyugo_bust_character_layer.png"))
    figure = cel_tools.tint(figure, (201, 217, 232), 0.30)                                # ENV_01: shadows take the lab's ice-blue
    cel_tools.place(back, figure, center=(610, 330), scale=0.62)
    states = [back, back.point(lambda value: int(min(255, value * 1.04)))]
    frames = []
    for frame_number in range(frames_count):
        frame = zoomed(states[(frame_number // 12) % 2], 1.0 + 0.03 * ease(frame_number / frames_count))
        frames.append(subtitle(frame, "This isn't matter... it's magic we haven't finished the math for." if 10 <= frame_number < 90 else ""))
    return frames


def cut_alarm(frames_count=60):
    """C007. The same hall and the same painting, under the alarm. Shake on the cut; the warning blinks on sixes."""
    base = hall_with_hiyugo().crop((0, 6, 1344, 762)).resize((W, H), Image.LANCZOS)
    red = dual_neon(base)
    warning = red.copy()
    pen = ImageDraw.Draw(warning)
    pen.line([(250, 150), (350, 320), (150, 320), (250, 150)], fill=(255, 236, 236), width=10, joint="curve")
    pen.rectangle([244, 205, 256, 265], fill=(255, 236, 236))
    pen.ellipse([242, 278, 258, 294], fill=(255, 236, 236))
    pen.text((250, 356), "REACTOR 03  CRITICAL", font=font("Rajdhani-Bold.ttf", 30), fill=(255, 236, 236), anchor="mm")
    warning = cel_tools.bloom(warning, strength=0.5, radius=10, threshold=200)
    generator = random.Random(7)
    frames = []
    for frame_number in range(frames_count):
        frame = (warning if (frame_number // 6) % 2 == 0 else red).copy()
        if frame_number < 6:
            frame = ImageChops.offset(frame, generator.randint(-9, 9), generator.randint(-6, 6))
        frames.append(subtitle(frame, "WARNING. Dark matter cell detected inside Reactor 3."))
    return frames


def cut_eyes(frames_count=108, still_from=84):
    """C008. The approved close-up. Red and cyan trade places on sixes; the last second is still."""
    picture = Image.open(APPROVED / "hiyugo_eyes_close_up.png").convert("RGB")
    width, height = picture.size
    top = (height - width * 9 // 16) // 2
    picture = picture.crop((0, top, width, top + width * 9 // 16))
    base = np.asarray(picture, dtype=np.float32)
    xs = np.linspace(0, 1, picture.width, dtype=np.float32)[None, :, None]
    red = (np.clip((xs - 0.45) / 0.55, 0, 1) ** 1.5) * np.array([255, 40, 40], dtype=np.float32)
    cyan = (np.clip((0.55 - xs) / 0.55, 0, 1) ** 1.5) * np.array([40, 190, 255], dtype=np.float32)
    lit = []
    for red_strength, cyan_strength in ((0.30, 0.06), (0.06, 0.30)):
        values = 255 - (255 - base) * (1 - red * red_strength / 255) * (1 - cyan * cyan_strength / 255)
        lit.append(Image.fromarray(np.clip(values, 0, 255).astype(np.uint8)))
    frames = []
    for frame_number in range(frames_count):
        moving = min(frame_number, still_from)
        frame = zoomed(lit[(moving // 6) % 2], 1.0 + 0.04 * ease(moving / still_from))
        frames.append(subtitle(frame, "...Then what command did it hear in there?" if 12 <= frame_number < 84 else ""))
    return frames


def cut_explosion(frames_count=60):
    """C009. One black frame, four white, then burst drawings on twos."""
    def burst(number):
        generator = random.Random(number)
        scale = 2
        picture = Image.new("RGB", (W * scale, H * scale), (255, 122, 26))
        pen = ImageDraw.Draw(picture)
        cx, cy = W * scale / 2, H * scale / 2
        for reach, colour in ((1.0, (255, 170, 70)), (0.74, (255, 226, 122)), (0.46, (255, 250, 228)), (0.26, (255, 255, 255))):
            pen.ellipse([cx - W * scale * 0.62 * reach, cy - H * scale * 0.62 * reach, cx + W * scale * 0.62 * reach, cy + H * scale * 0.62 * reach], fill=colour)
        for index in range(90):
            angle = index / 90 * math.tau + generator.uniform(-0.03, 0.03)
            polygon = fx2d.focus_line((cx, cy), angle, 1400 * scale, generator.uniform(150, 330) * scale + number * 14 * scale, generator.uniform(6, 26) * scale)
            pen.polygon(polygon, fill=(10, 8, 16) if generator.random() < 0.7 else (150, 34, 0))
        for _ in range(40):
            angle, distance = generator.uniform(0, math.tau), generator.uniform(90, 430) * scale + number * 20 * scale
            pen.polygon(fx2d.spike((cx, cy), angle, distance, distance + generator.uniform(14, 50) * scale, generator.uniform(8, 24) * scale, shoulder=0.4), fill=(10, 8, 16))
        return picture.resize((W, H), Image.LANCZOS)

    generator = random.Random(3)
    frames = [Image.new("RGB", (W, H), (0, 0, 0))] + [Image.new("RGB", (W, H), (255, 255, 255)) for _ in range(4)]
    drawings = [burst(number) for number in range(18)]
    for frame_number in range(36):
        frame = drawings[frame_number // 2]
        if frame_number < 8:
            frame = ImageChops.offset(frame, generator.randint(-12, 12), generator.randint(-8, 8))
        frames.append(frame)
    last = drawings[-1]
    for level in (0.55, 0.28, 0.0):
        frames += [last.point(lambda value, level=level: int(value * level))] * 6
    frames += [Image.new("RGB", (W, H), (0, 0, 0))] * (frames_count - len(frames))
    return frames[:frames_count]


def cut_black_point(frames_count=72):
    """C010. Black. One violet point, pulsing twice."""
    frames = []
    for frame_number in range(frames_count):
        pulse = max(0.0, 1 - abs(frame_number - 16) / 6, 1 - abs(frame_number - 40) / 6)
        radius = 5 + 16 * pulse
        frame = Image.new("RGB", (W, H), (0, 0, 0))
        ImageDraw.Draw(frame).ellipse([W / 2 - radius, H / 2 - radius, W / 2 + radius, H / 2 + radius], fill=VIOLET)
        frame = cel_tools.bloom(frame, strength=0.9, radius=14, threshold=40)
        frames.append(subtitle(frame, "That day, I died." if 18 <= frame_number < 66 else ""))
    return frames


def cut_awakening(frames_count=120):
    """C012. A dark hold, a flat violet flood, then Hiyugo after the rebirth with the command effect and the cells closing in."""
    ruin = cel_tools.out_of_focus(Image.open(BACKGROUNDS / "s7_ruin.png").convert("RGB").resize((W, H), Image.LANCZOS), 4)
    ruin = cel_tools.shade(ruin, (6, 0, 20), top=0.4, edges=0.4)
    figure = Image.open(DRAFT_CELS / "hiyugo_after_front.png").convert("RGBA")
    lit_figure = cel_tools.rim_light(cel_tools.rim_light(figure, VIOLET, (5, -3), 1.0, 2.5), CRIMSON, (-5, -3), 0.8, 2.5)
    center = (W / 2, 250)

    dark = ruin.copy()
    cel_tools.place(dark, cel_tools.tint(figure, (26, 16, 60), 1.0), center=(W / 2, 318), scale=0.43)

    def drawing(arm_step, cell_step):
        picture = ruin.copy()
        scale = 2
        effect = Image.new("RGBA", (W * scale, H * scale), (0, 0, 0, 0))
        pen = ImageDraw.Draw(effect)
        for arm in range(3):
            start = 0.6 + arm * math.tau / 3 + arm_step * 0.16
            for width, barbs, depth, colour, shift in ((70, 8, 34, (26, 6, 51), 0.0), (34, 7, 20, VIOLET, 0.2), (10, 5, 5, CRIMSON, 0.42)):
                polygon = fx2d.spiral_arm(center, start + shift, 72, 0.36, 3.4, width, barbs, depth, random.Random(arm * 10 + width))
                pen.polygon([(x * scale, y * scale) for x, y in polygon], fill=colour + (255,))
        effect = effect.resize((W, H), Image.LANCZOS)
        picture.paste(effect, (0, 0), effect)
        cel_tools.place(picture, lit_figure, center=(W / 2, 318), scale=0.43)
        progress = cell_step / 17
        items = []
        for index in range(12):
            turn = index / 12
            angle = 2.3 + turn * 4.8 + progress * 0.9
            distance = (300 * (1 - turn) + 60) * (1.35 - 0.35 * progress)
            items.append((W / 2 + distance * math.cos(angle), 470 + distance * 0.32 * math.sin(angle), 4 + 9 * (1 - turn)))
        layer = cells_layer((W, H), items)
        picture.paste(layer, (0, 0), layer)
        return cel_tools.bloom(picture, strength=0.4, radius=9, threshold=180)

    frames = [dark] * 24 + [Image.new("RGB", (W, H), colour) for colour in ((138, 60, 255), (122, 47, 234), (104, 38, 205), (88, 30, 176))]
    cache = {}
    for frame_number in range(28, frames_count):
        local = frame_number - 28
        key = (min(local // 2, 11), min(local // 2, 17))
        if key not in cache:
            cache[key] = drawing(*key)
        frames.append(cache[key])
    words = lambda number: "And the dark obeyed a command no machine had ever given it." if 2 <= number < 24 else ("Live." if 40 <= number < 110 else "")
    return [subtitle(frame.copy(), words(number)) for number, frame in enumerate(frames)]


def cut_title(frames_count=96):
    """C013. The cells gather, one white flash, the title, and a hold."""
    frames = []
    for frame_number in range(24):
        progress = (frame_number // 2) / 11
        items = [(W / 2 + (1 - progress) * 420 * math.cos(index * 0.52 + progress * 2), H / 2 + (1 - progress) * 240 * math.sin(index * 0.52 + progress * 2), 9) for index in range(12)]
        frame = Image.new("RGB", (W, H), (0, 0, 0))
        layer = cells_layer((W, H), items)
        frame.paste(layer, (0, 0), layer)
        frames.append(frame)
    frames += [Image.new("RGB", (W, H), (255, 255, 255))] * 2
    title = Image.new("RGB", (W, H), (0, 0, 0))
    pen = ImageDraw.Draw(title)
    pen.text((W / 2, 220), "DARK MATTER", font=font("Anton-Regular.ttf", 118), fill=(255, 255, 255), anchor="mm")
    pen.text((W / 2, 312), "THE MAGIC OF SCIENCE", font=font("Rajdhani-Bold.ttf", 38), fill=(220, 200, 255), anchor="mm")
    pen.text((W / 2, 362), "暗黒物質 ― 科学の魔法 ―", font=font("ShipporiMinchoB1-ExtraBold.ttf", 26), fill=(170, 130, 255), anchor="mm")
    title = cel_tools.bloom(title, strength=0.35, radius=12, threshold=170)
    for frame_number in range(26, frames_count):
        frames.append(subtitle(title.copy(), "That was the day science became magic." if 34 <= frame_number < 90 else ""))
    return frames


CUTS = [("C001", cut_hall), ("C003", cut_bust), ("C007", cut_alarm), ("C008", cut_eyes), ("C009", cut_explosion), ("C010", cut_black_point), ("C012", cut_awakening), ("C013", cut_title)]


def build():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    frames, marks = [], []
    for name, make in CUTS:
        cut_frames = make()
        marks.append((name, len(frames), len(cut_frames)))
        frames += cut_frames

    import av
    film = OUTPUT / "prologue.mp4"
    container = av.open(str(film), "w")
    stream = container.add_stream("libx264", rate=FPS)
    stream.width, stream.height, stream.pix_fmt = W, H, "yuv420p"
    stream.options = {"crf": "17", "preset": "medium"}
    for frame in frames:
        for packet in stream.encode(av.VideoFrame.from_image(frame.convert("RGB"))):
            container.mux(packet)
    for packet in stream.encode():
        container.mux(packet)
    container.close()

    picks = [start + length * share // 100 for _, start, length in marks for share in ((50,) if length < 100 else (25, 80))]
    sheet = Image.new("RGB", (4 * 320, ((len(picks) + 3) // 4) * 180), (0, 0, 0))
    for position, index in enumerate(picks):
        sheet.paste(frames[index].resize((320, 180), Image.LANCZOS), ((position % 4) * 320, (position // 4) * 180))
    sheet_path = OUTPUT / "prologue_sheet.png"
    sheet.save(sheet_path)
    return film, sheet_path, marks, len(frames)


if __name__ == "__main__":
    film_path, sheet, cut_marks, total = build()
    print(film_path, sheet, total, cut_marks)
