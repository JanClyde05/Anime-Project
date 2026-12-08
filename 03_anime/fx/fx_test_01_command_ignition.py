"""FX test 01: command ignition.

A first application of the rules in 03_anime/ANIMATION_PATTERNS.md to this story's own
effect. It shows the beats every command follows:

    idle -> fuel (the cells eat the light) -> hold -> ignition -> release -> aftermath

Everything is a flat 2D drawing. Effect drawings change on twos, bursts on ones, and
holds are true holds. Run this file to rebuild the test:

    python 03_anime/fx/fx_test_01_command_ignition.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fx2d
from fx2d import (
    BLACK, CRIMSON, DEEP_VIOLET, EMBER, INK, LAB_CYAN, LAB_CYAN_HOT, LAB_NAVY, NIGHT_VIOLET, VIOLET, WHITE,
    Drawing, lerp, mix, polar, seeded,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FONTS = PROJECT_ROOT / "02_manga" / "_fonts"
FORMULA_FONT = FONTS / "RocknRollOne-Regular.ttf"
LABEL_FONT = FONTS / "ShareTechMono-Regular.ttf"
OUTPUT_FOLDER = PROJECT_ROOT / "03_anime" / "fx_tests"

CENTER = (480.0, 248.0)
NEAR_FRAME = (-40.0, -20.0, 1000.0, 560.0)   # the hall opening, just outside the picture
FAR_WALL = (400.0, 205.0, 560.0, 295.0)

# (name, number of frames). 24 frames per second.
BEAT_LENGTHS = [
    ("IDLE", 18),      # the cell at rest; rim redrawn on threes
    ("FUEL", 24),      # light is pulled in on twos; the room dims in steps
    ("HOLD", 12),      # one held drawing in the dark (the measured holds before a hit were 12 and 16 frames)
    ("LINE", 1),       # a single hairline ring on black
    ("GROW", 3),       # three drawings on ones
    ("FLOOD", 3),      # flat colour fills the frame
    ("RELEASE", 20),   # graphic burst drawings on twos
    ("WHITE", 1),
    ("BLACK", 1),
    ("AFTER", 31),     # dark, still, embers on twos; the lights come back in steps
]
BEATS = []             # (name, first frame, number of frames)
_first_frame = 0
for _name, _length in BEAT_LENGTHS:
    BEATS.append((_name, _first_frame, _length))
    _first_frame += _length
FRAME_COUNT = _first_frame

FORMULAS = [
    ("E = hν", (300, 150)),
    ("λ = h / p", (664, 166)),
    ("α = 4GM / c²b", (652, 352)),
    ("∇²Φ = 4πGρ", (300, 356)),
]


def beat_at(frame_number):
    for name, first_frame, length in BEATS:
        if first_frame <= frame_number < first_frame + length:
            return name, frame_number - first_frame
    raise ValueError(f"frame {frame_number} is outside the test")


# ------------------------------------------------------------------ the containment hall

def depth_rectangle(amount):
    return tuple(lerp(near, far, amount) for near, far in zip(NEAR_FRAME, FAR_WALL))


def draw_hall(drawing, light):
    """A flat-colour, one-point-perspective hall. `light` runs from 0 (dark) to 1 (lit)."""
    lit = 0.30 + 0.70 * light
    ceiling = mix((2, 4, 11), (7, 16, 41), lit)
    floor = mix((3, 6, 15), (11, 26, 61), lit)
    wall = mix((2, 5, 13), (9, 21, 50), lit)
    far_wall = mix((3, 7, 18), (14, 33, 80), lit)
    rib = mix((5, 10, 24), (22, 48, 104), lit)
    strip = mix((6, 16, 38), LAB_CYAN, light)
    strip_core = mix(strip, LAB_CYAN_HOT, 0.85)

    near_left, near_top, near_right, near_bottom = NEAR_FRAME
    far_left, far_top, far_right, far_bottom = FAR_WALL

    drawing.fill(wall)
    drawing.polygon([(near_left, near_top), (near_right, near_top), (far_right, far_top), (far_left, far_top)], ceiling)
    drawing.polygon([(near_left, near_bottom), (near_right, near_bottom), (far_right, far_bottom), (far_left, far_bottom)], floor)
    drawing.polygon([(far_left, far_top), (far_right, far_top), (far_right, far_bottom), (far_left, far_bottom)], far_wall)

    for amount in (0.30, 0.52, 0.68, 0.80, 0.89):
        left, top, right, bottom = depth_rectangle(amount)
        drawing.stroke([(left, top), (right, top), (right, bottom), (left, bottom), (left, top)], rib, lerp(4.0, 1.5, amount))

    near_half_width = (near_right - near_left) / 2
    far_half_width = (far_right - far_left) / 2
    middle = (near_left + near_right) / 2

    def strip_on_plane(inner, outer, near_y, far_y, colour):
        drawing.polygon(
            [
                (middle + inner * near_half_width, near_y),
                (middle + outer * near_half_width, near_y),
                (middle + outer * far_half_width, far_y),
                (middle + inner * far_half_width, far_y),
            ],
            colour,
        )

    for side in (-1, 1):
        for near_y, far_y in ((near_bottom, far_bottom), (near_top, far_top)):
            strip_on_plane(0.50 * side, 0.60 * side, near_y, far_y, strip)
            if light > 0.6:
                strip_on_plane(0.535 * side, 0.565 * side, near_y, far_y, strip_core)

        # a rail of light along each side wall
        wall_near_x = near_left if side < 0 else near_right
        wall_far_x = far_left if side < 0 else far_right
        upper, lower = 0.452, 0.476
        drawing.polygon(
            [
                (wall_near_x, lerp(near_top, near_bottom, upper)),
                (wall_near_x, lerp(near_top, near_bottom, lower)),
                (wall_far_x, lerp(far_top, far_bottom, lower)),
                (wall_far_x, lerp(far_top, far_bottom, upper)),
            ],
            mix(wall, strip, 0.75),
        )

    # the containment collar on the far wall, above and below the cell
    for bar_top in (211, 285):
        drawing.polygon([(432, bar_top), (528, bar_top), (528, bar_top + 4), (432, bar_top + 4)], mix(far_wall, strip, 0.9))


# ------------------------------------------------------------------------------ the cell

def draw_cell(drawing, center, radius, rim, drawing_number, surroundings=LAB_NAVY):
    """The dark matter cell: a flat black disc with a thin rim of bent light. It is never shaded."""
    generator = seeded("cell", drawing_number)

    for ring_number, factor in enumerate((1.5, 1.95)):       # broken arcs of light bending around it
        for _ in range(3):
            start = generator.uniform(0, 360)
            sweep = generator.uniform(26, 70)
            colour = mix(surroundings, VIOLET if ring_number == 0 else CRIMSON, 0.5 * rim)
            drawing.arc(center, radius * factor + generator.uniform(-1.5, 1.5), start, start + sweep, colour, 1.6)

    drawing.disc(center, radius, BLACK)
    segments = 36
    wobble = generator.uniform(-0.6, 0.6)
    for index in range(segments):
        start = 360 * index / segments + generator.uniform(-2, 2)
        blend = 0.5 + 0.5 * math.sin(math.radians(start) + 0.9)
        colour = mix(BLACK, mix(VIOLET, CRIMSON, blend), rim)
        drawing.arc(center, radius + 1.4 + wobble, start, start + 360 / segments + 2, colour, 2.6)


def draw_fuel_lines(drawing, center, drawing_number, cell_radius):
    """Focus lines that travel inward: the room's light being eaten."""
    line_count = 10 + 3 * drawing_number
    for line_number in range(line_count):
        fixed = seeded("fuel-line", line_number)
        angle = fixed.uniform(0, math.tau)
        phase = fixed.random()
        speed = fixed.uniform(0.15, 0.24)
        travel = (phase + drawing_number * speed) % 1.0
        wobble = seeded("fuel-wobble", line_number, drawing_number).uniform(-0.025, 0.025)

        inner_radius = lerp(520.0, cell_radius + 9.0, travel ** 0.8)
        length = lerp(170.0, 24.0, travel)
        width = lerp(10.0, 2.2, travel)
        if travel < 0.45:
            colour = (90, 216, 255)
        elif travel < 0.75:
            colour = (76, 125, 255)
        else:
            colour = VIOLET
        swirl = angle + 0.55 * travel + wobble
        drawing.polygon(fx2d.focus_line(center, swirl, inner_radius + length, inner_radius, width), colour)


def draw_formulas(drawing, shown, colour_a, colour_b, drawing_number):
    for index, (formula, position) in enumerate(FORMULAS[:shown]):
        colour = colour_a if (index + drawing_number) % 2 == 0 else colour_b
        drawing.text(position, formula, FORMULA_FONT, 17, colour)


# ------------------------------------------------------------------------ the big beats

def draw_grow(drawing, step):
    """Three drawings on ones: the ring throws out spiral arms and rays that reach for the frame."""
    reach = (0.2, 0.5, 1.0)[step]
    drawing.fill((BLACK, INK, NIGHT_VIOLET)[step])
    generator = seeded("grow", step)

    for arm in range(3):
        start_angle = step * 0.5 + arm * math.tau / 3
        polygon = fx2d.spiral_arm(CENTER, start_angle, 34, 0.42, reach * 3.4, 10 + 44 * reach, 6, 30 * reach, seeded("grow-arm", step, arm))
        drawing.polygon(polygon, VIOLET, outline=INK, outline_width=1.4)

    for index in range(22):
        angle = index / 22 * math.tau + generator.uniform(-0.12, 0.12)
        outer_radius = 34 + reach * generator.uniform(240, 520)
        drawing.polygon(fx2d.spike(CENTER, angle, 34, outer_radius, 4 + reach * generator.uniform(8, 20)), CRIMSON)

    drawing.disc(CENTER, 34, WHITE)
    drawing.disc(CENTER, 29, BLACK)


def draw_release(drawing, drawing_number, drawing_count, center):
    """The release, drawn in four flat colours and held two frames per drawing.

    From back to front: black focus lines closing in from the edges (the manga "beta
    flash"), violet spiral arms, crimson rays, ink flecks, particle tracks, and the cell.
    """
    progress = drawing_number / (drawing_count - 1)
    generator = seeded("release", drawing_number)
    drawing.fill(WHITE)

    # black focus lines from the edges; they pull back as the burst opens
    line_count = 84
    for index in range(line_count):
        fixed = seeded("flash-line", index)
        angle = index / line_count * math.tau + fixed.uniform(-0.03, 0.03)
        start_reach = fixed.uniform(105, 260)
        inner_radius = lerp(start_reach, 520, progress ** 0.8) + generator.uniform(-10, 10)
        colour = INK if fixed.random() < 0.7 else DEEP_VIOLET
        drawing.polygon(fx2d.focus_line(center, angle, 700, inner_radius, fixed.uniform(8, 30)), colour)

    # spiral arms: the "living galactic cell" opening up, turning a little with every drawing
    for arm in range(3):
        start_angle = drawing_number * 0.35 + arm * math.tau / 3
        polygon = fx2d.spiral_arm(center, start_angle, lerp(40, 70, progress), lerp(0.40, 0.50, progress), 3.6, lerp(46, 70, progress), 8, lerp(24, 44, progress), seeded("arm", drawing_number, arm))
        drawing.polygon(polygon, VIOLET, outline=INK, outline_width=1.6)
        inner_polygon = fx2d.spiral_arm(center, start_angle + 0.32, lerp(40, 70, progress), lerp(0.40, 0.50, progress), 3.0, lerp(12, 18, progress), 5, 8, seeded("inner-arm", drawing_number, arm))
        drawing.polygon(inner_polygon, CRIMSON, outline=INK, outline_width=1.0)

    # rays thrown outward
    for index in range(26):
        fixed = seeded("ray", index)
        angle = fixed.uniform(0, math.tau) + generator.uniform(-0.04, 0.04)
        inner_radius = lerp(60, 150, progress) * fixed.uniform(0.8, 1.3)
        outer_radius = inner_radius + lerp(160, 420, progress) * fixed.uniform(0.5, 1.2)
        colour = CRIMSON if fixed.random() < 0.6 else VIOLET
        drawing.polygon(fx2d.spike(center, angle, inner_radius, outer_radius, fixed.uniform(10, 26)), colour, outline=INK, outline_width=1.1)

    # ink flecks and speckle
    for index in range(46):
        fixed = seeded("fleck", index)
        angle = fixed.uniform(0, math.tau) + generator.uniform(-0.03, 0.03)
        radius = (0.16 + fixed.random()) * lerp(190, 640, progress)
        polygon = fx2d.shard(polar(center, radius, angle), angle, fixed.uniform(9, 26), fixed.uniform(2.5, 6), fixed.uniform(-0.4, 0.4), samples=6)
        drawing.polygon(polygon, INK)
    fx2d.speckles(drawing, center, 90, lerp(70, 160, progress), lerp(300, 560, progress), (VIOLET, CRIMSON, INK), generator)

    # particle tracks, inked on as rows of bubbles; three of them are pairs that curl opposite ways
    track_number = 0
    for index in range(6):
        fixed = seeded("track", index)
        angle = fixed.uniform(0, math.tau)
        start = polar(center, fixed.uniform(95, 170), angle)
        partners = (-1, 1) if index < 3 else (fixed.choice((-1, 1)),)
        for direction in partners:
            heading = angle + direction * fixed.uniform(0.22, 0.45)
            path = fx2d.particle_track(start, heading, fixed.uniform(90, 220), fixed.uniform(14, 34), fixed.uniform(2.0, 3.2), direction)
            reveal = (drawing_number + 1 - track_number * 0.5) / 4.0
            fx2d.draw_track(drawing, path, reveal, INK)
            track_number += 1

    # the cell itself: a black hole in the white, with a ragged ink corona
    cell_radius = lerp(54, 30, progress)
    for index in range(18):
        angle = index / 18 * math.tau + generator.uniform(-0.15, 0.15)
        drawing.polygon(fx2d.spike(center, angle, cell_radius * 0.7, cell_radius * generator.uniform(1.35, 1.9), cell_radius * 0.34, shoulder=0.35), BLACK)
    drawing.disc(center, cell_radius, BLACK)


def draw_embers(drawing, drawing_number):
    """What is left afterwards: a few dots drifting up, redrawn on twos, cooling in flat steps."""
    for index in range(48):
        fixed = seeded("ember", index)
        life = fixed.randint(5, 13)
        if drawing_number >= life:
            continue
        angle = fixed.uniform(0, math.tau)
        radius = fixed.uniform(50, 380)
        x, y = polar(CENTER, radius, angle)
        y -= drawing_number * fixed.uniform(2.0, 5.0)
        x += drawing_number * fixed.uniform(-1.2, 1.2)
        age = drawing_number / life
        colour = fixed.choice((CRIMSON, VIOLET, EMBER))
        if age > 0.66:
            colour = mix(colour, BLACK, 0.6)
        elif age > 0.33:
            colour = mix(colour, BLACK, 0.3)
        drawing.disc((x, y), fixed.uniform(1.6, 3.8) * (1.0 - 0.5 * age), colour)


# ----------------------------------------------------------------------------- assembly

def label(frame, beat, frame_number, light_background):
    """A small slate in the corner, as on a pencil test."""
    pen = ImageDraw.Draw(frame)
    font = ImageFont.truetype(str(LABEL_FONT), 13)
    colour = (96, 78, 128) if light_background else (104, 120, 158)
    pen.text((16, fx2d.HEIGHT - 26), f"FX TEST 01  COMMAND IGNITION   {beat:<8} f{frame_number:03d}", font=font, fill=colour)
    return frame


def render_frame(frame_number):
    beat, local = beat_at(frame_number)
    glow_strength, glow_radius, light_background = 0.9, 9, False

    if beat == "IDLE":
        drawing_number = local // 3                              # on threes
        bob = round(3 * math.sin(math.tau * (drawing_number * 3) / 36))
        drawing = Drawing(BLACK)
        draw_hall(drawing, 1.0)
        draw_cell(drawing, (CENTER[0], CENTER[1] + bob), 26, 0.5, drawing_number)

    elif beat == "FUEL":
        drawing_number = local // 2                              # on twos
        light = (1.0, 0.75, 0.75, 0.5, 0.5, 0.5, 0.3, 0.3, 0.3, 0.12, 0.12, 0.12)[drawing_number]
        cell_radius = lerp(26, 35, drawing_number / 11)
        drawing = Drawing(BLACK)
        draw_hall(drawing, light)
        draw_fuel_lines(drawing, CENTER, drawing_number, cell_radius)
        draw_formulas(drawing, max(0, (drawing_number - 2) // 2), (90, 216, 255), (60, 120, 190), drawing_number)
        draw_cell(drawing, CENTER, cell_radius, lerp(0.55, 1.0, drawing_number / 11), 100 + drawing_number)

    elif beat == "HOLD":
        drawing = Drawing(BLACK)                                 # one drawing, held for the whole beat
        draw_hall(drawing, 0.0)
        draw_formulas(drawing, 4, CRIMSON, CRIMSON, 0)
        draw_cell(drawing, CENTER, 35, 1.0, 200, surroundings=(4, 8, 20))

    elif beat == "LINE":
        drawing = Drawing(BLACK)
        for index in range(36):
            blend = 0.5 + 0.5 * math.sin(math.radians(index * 10) + 0.9)
            drawing.arc(CENTER, 30, index * 10, index * 10 + 11, mix(VIOLET, CRIMSON, blend), 1.4)
        glow_strength = 0.6

    elif beat == "GROW":
        drawing = Drawing(BLACK)
        draw_grow(drawing, local)                                # on ones
        glow_strength = 0.7

    elif beat == "FLOOD":
        drawing = Drawing(((138, 60, 255), (122, 47, 234), (104, 38, 205))[local])
        drawing.disc(CENTER, 64, WHITE)
        drawing.disc(CENTER, 59, BLACK)
        glow_strength, light_background = 0.0, True

    elif beat == "RELEASE":
        drawing_number = local // 2                              # on twos
        shake_generator = seeded("shake", local)
        amplitude = max(0.0, 14.0 * (1.0 - local / 9.0))         # the whole picture is shaken for the first frames
        center = (CENTER[0] + shake_generator.uniform(-amplitude, amplitude), CENTER[1] + shake_generator.uniform(-amplitude, amplitude))
        drawing = Drawing(WHITE)
        draw_release(drawing, drawing_number, 10, center)
        glow_strength, light_background = 0.0, True

    elif beat == "WHITE":
        drawing = Drawing(WHITE)
        glow_strength, light_background = 0.0, True

    elif beat == "BLACK":
        drawing = Drawing(BLACK)
        glow_strength = 0.0

    else:  # AFTER
        drawing_number = local // 2                              # on twos
        if local < 12:
            light = 0.0
        elif local < 15:
            light = 0.12                                         # one flicker
        elif local < 18:
            light = 0.0
        elif local < 24:
            light = 0.3
        elif local < 28:
            light = 0.5
        else:
            light = 0.75
        drawing = Drawing(BLACK)
        draw_hall(drawing, light)
        draw_embers(drawing, drawing_number)
        draw_cell(drawing, CENTER, 26, lerp(0.35, 0.5, local / 30), 300 + local // 3, surroundings=mix((4, 8, 20), LAB_NAVY, light))

    frame = drawing.finish()
    frame = fx2d.add_glow(frame, glow_strength, glow_radius)
    frame = fx2d.add_grain(frame, 3, frame_number)
    return label(frame, beat, frame_number, light_background)


def contact_sheet(frames, frame_numbers, columns=6, cell_width=320):
    cell_height = int(cell_width * fx2d.HEIGHT / fx2d.WIDTH)
    rows = (len(frame_numbers) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * cell_width, rows * cell_height), (16, 16, 20))
    for position, frame_number in enumerate(frame_numbers):
        cell = frames[frame_number].resize((cell_width - 4, cell_height - 4), Image.LANCZOS)
        sheet.paste(cell, ((position % columns) * cell_width + 2, (position // columns) * cell_height + 2))
    return sheet


def main():
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    frames = [render_frame(frame_number) for frame_number in range(FRAME_COUNT)]

    animation_path = OUTPUT_FOLDER / "fx_test_01_command_ignition.webp"
    frames[0].save(
        animation_path,
        save_all=True,
        append_images=frames[1:],
        duration=round(1000 / fx2d.FRAMES_PER_SECOND),
        loop=0,
        quality=86,
        method=4,
    )

    key_frames = [0, 9, 20, 28, 36, 41, 47, 54, 55, 56, 57, 58, 61, 63, 67, 71, 75, 79, 81, 82, 86, 96, 102, 112]
    sheet_path = OUTPUT_FOLDER / "fx_test_01_command_ignition_sheet.png"
    contact_sheet(frames, key_frames).save(sheet_path)
    return frames, animation_path, sheet_path


if __name__ == "__main__":
    _, animation, sheet = main()
    print(animation)
    print(sheet)
