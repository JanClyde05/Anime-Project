"""Drawn-look 2D effects for "Dark Matter: The Magic of Science".

House rule (author's decision): the picture is pure 2D. Everything in this module is
flat colour shapes, ink lines and held drawings. There is no 3D geometry, no particle
simulation and no smooth interpolation: a shape either holds or is replaced by a new
drawing, the way a hand-drawn effect is.

Needs only Pillow and NumPy.
"""

from __future__ import annotations

import math
import random

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

WIDTH = 960
HEIGHT = 540
SUPERSAMPLE = 2          # drawings are made at twice the output size, then reduced
FRAMES_PER_SECOND = 24

# Palette, taken from 02_manga/CHARACTER_DESIGN.md (colour script for the Prologue).
INK = (5, 1, 13)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
LAB_DARK = (5, 11, 30)          # #050B1E
LAB_NAVY = (10, 26, 58)         # #0A1A3A
LAB_CYAN = (41, 182, 255)       # #29B6FF
LAB_CYAN_HOT = (191, 239, 255)  # #BFEFFF
DEEP_VIOLET = (42, 15, 92)      # #2A0F5C
NIGHT_VIOLET = (26, 6, 51)      # #1A0633
VIOLET = (138, 60, 255)         # #8A3CFF
CRIMSON = (255, 46, 99)         # #FF2E63
EMBER = (255, 122, 26)          # #FF7A1A


def mix(colour_a, colour_b, amount):
    """Blend two RGB colours. amount 0 gives colour_a, 1 gives colour_b."""
    amount = max(0.0, min(1.0, amount))
    return tuple(int(round(a + (b - a) * amount)) for a, b in zip(colour_a, colour_b))


def lerp(start, end, amount):
    return start + (end - start) * amount


def polar(center, radius, angle):
    return (center[0] + radius * math.cos(angle), center[1] + radius * math.sin(angle))


class Drawing:
    """One drawing. Coordinates are in output pixels; the work happens at twice that size."""

    def __init__(self, background):
        self.image = Image.new("RGB", (WIDTH * SUPERSAMPLE, HEIGHT * SUPERSAMPLE), background)
        self.pen = ImageDraw.Draw(self.image)

    @staticmethod
    def _scaled(points):
        return [(x * SUPERSAMPLE, y * SUPERSAMPLE) for x, y in points]

    def fill(self, colour):
        self.pen.rectangle([0, 0, WIDTH * SUPERSAMPLE, HEIGHT * SUPERSAMPLE], fill=colour)

    def polygon(self, points, fill, outline=None, outline_width=0.0):
        scaled = self._scaled(points)
        self.pen.polygon(scaled, fill=fill)
        if outline is not None and outline_width > 0:
            self.pen.line(scaled + [scaled[0]], fill=outline, width=max(1, int(round(outline_width * SUPERSAMPLE))), joint="curve")

    def disc(self, center, radius, fill):
        x, y = center
        box = [(x - radius) * SUPERSAMPLE, (y - radius) * SUPERSAMPLE, (x + radius) * SUPERSAMPLE, (y + radius) * SUPERSAMPLE]
        self.pen.ellipse(box, fill=fill)

    def arc(self, center, radius, start_degrees, end_degrees, colour, width):
        x, y = center
        box = [(x - radius) * SUPERSAMPLE, (y - radius) * SUPERSAMPLE, (x + radius) * SUPERSAMPLE, (y + radius) * SUPERSAMPLE]
        self.pen.arc(box, start_degrees, end_degrees, fill=colour, width=max(1, int(round(width * SUPERSAMPLE))))

    def stroke(self, points, colour, width):
        self.pen.line(self._scaled(points), fill=colour, width=max(1, int(round(width * SUPERSAMPLE))), joint="curve")

    def text(self, position, string, font_path, size, colour, anchor="mm"):
        font = ImageFont.truetype(str(font_path), int(round(size * SUPERSAMPLE)))
        self.pen.text((position[0] * SUPERSAMPLE, position[1] * SUPERSAMPLE), string, font=font, fill=colour, anchor=anchor)

    def finish(self):
        return self.image.resize((WIDTH, HEIGHT), Image.LANCZOS)


# --------------------------------------------------------------------------- shapes

def shard(base, angle, length, width, hook=0.0, samples=16):
    """A flame-like sliver: pointed at both ends, fattest about a third of the way along.

    `hook` bends the tip by that many radians, which gives the claw shape seen in
    hand-drawn fire and in woodblock-print waves.
    """
    left_side = []
    right_side = []
    x, y = base
    step = length / samples
    for index in range(samples + 1):
        position = index / samples
        heading = angle + hook * position * position
        half_width = 0.5 * width * math.sin(math.pi * position ** 0.75) ** 0.9
        normal = (-math.sin(heading), math.cos(heading))
        left_side.append((x + normal[0] * half_width, y + normal[1] * half_width))
        right_side.append((x - normal[0] * half_width, y - normal[1] * half_width))
        x += math.cos(heading) * step
        y += math.sin(heading) * step
    return left_side + right_side[::-1]


def focus_line(center, angle, outer_radius, inner_radius, width):
    """A manga focus line: a thin wedge whose point aims at the centre."""
    outer = polar(center, outer_radius, angle)
    inner = polar(center, inner_radius, angle)
    normal = (-math.sin(angle), math.cos(angle))
    return [
        (outer[0] + normal[0] * width / 2, outer[1] + normal[1] * width / 2),
        (outer[0] - normal[0] * width / 2, outer[1] - normal[1] * width / 2),
        inner,
    ]


def spike(center, angle, inner_radius, outer_radius, width, shoulder=0.16):
    """A ray of energy: a long kite, widest just past its root and needle-thin at the tip."""
    root = polar(center, inner_radius, angle)
    tip = polar(center, outer_radius, angle)
    shoulder_radius = lerp(inner_radius, outer_radius, shoulder)
    normal = (-math.sin(angle), math.cos(angle))
    middle = polar(center, shoulder_radius, angle)
    return [
        root,
        (middle[0] + normal[0] * width / 2, middle[1] + normal[1] * width / 2),
        tip,
        (middle[0] - normal[0] * width / 2, middle[1] - normal[1] * width / 2),
    ]


def spiral_arm(center, start_angle, start_radius, growth, sweep, width, barbs, barb_depth, generator=None, samples=96):
    """A band along a logarithmic spiral, like the arm of a galaxy.

    The band is pointed at both ends and its outer edge is cut into saw teeth, the
    way the crest of a woodblock-print wave breaks into claws.
    """
    # every tooth gets its own size and length, so the edge looks drawn rather than machined
    tooth_sizes = [generator.uniform(0.4, 1.3) if generator else 1.0 for _ in range(barbs)]
    tooth_ends = sorted(generator.uniform(0.0, 1.0) if generator else (number + 1) / barbs for number in range(barbs - 1)) + [1.0]

    inner_edge = []
    outer_edge = []
    for index in range(samples + 1):
        position = index / samples
        angle = start_angle + sweep * position
        radius = start_radius * math.exp(growth * abs(sweep) * position)
        swell = (radius / start_radius) ** 0.55
        half_width = 0.5 * width * swell * math.sin(math.pi * position ** 0.8) ** 0.8

        tooth_number = next(number for number, end in enumerate(tooth_ends) if position <= end)
        tooth_start = tooth_ends[tooth_number - 1] if tooth_number > 0 else 0.0
        along_tooth = (position - tooth_start) / max(1e-6, tooth_ends[tooth_number] - tooth_start)
        tooth = barb_depth * swell * math.sin(math.pi * position) * tooth_sizes[tooth_number] * along_tooth ** 1.6
        inner_edge.append(polar(center, max(1.0, radius - 0.55 * half_width), angle))
        outer_edge.append(polar(center, radius + half_width + tooth, angle))
    return inner_edge + outer_edge[::-1]


def particle_track(start, heading, straight_length, spiral_radius, turns, direction, spacing=3.2):
    """Points along a bubble-chamber track: a nearly straight run that ends in a tightening spiral.

    A charged particle in a magnetic field loses energy, so its circle keeps shrinking.
    The points are evenly spaced so the track can be drawn as a row of bubbles.
    """
    points = []
    x, y = start
    bend = direction * 0.25 / max(1.0, straight_length)           # a slight curve on the straight run
    travelled = 0.0
    local_heading = heading
    while travelled < straight_length:
        points.append((x, y))
        local_heading += bend * spacing
        x += math.cos(local_heading) * spacing
        y += math.sin(local_heading) * spacing
        travelled += spacing
    total_angle = turns * math.tau
    turned = 0.0
    while turned < total_angle:
        points.append((x, y))
        radius = max(1.5, spiral_radius * (1.0 - turned / total_angle))
        step_angle = spacing / radius
        local_heading += direction * step_angle
        x += math.cos(local_heading) * spacing
        y += math.sin(local_heading) * spacing
        turned += step_angle
    return points


def draw_track(drawing, points, reveal, colour, dot_radius=1.25):
    """Ink a particle track as a row of dots, up to `reveal` (0 to 1)."""
    shown = int(len(points) * max(0.0, min(1.0, reveal)))
    for index in range(shown):
        shrink = 1.0 - 0.45 * index / max(1, len(points) - 1)
        drawing.disc(points[index], dot_radius * shrink, colour)


def speckles(drawing, center, count, inner_radius, outer_radius, colours, generator, size_range=(1.2, 3.6)):
    """Scattered ink dots: the speckle texture of the Black Clover colour pages."""
    for _ in range(count):
        radius = lerp(inner_radius, outer_radius, generator.random() ** 0.7)
        angle = generator.uniform(0, math.tau)
        drawing.disc(polar(center, radius, angle), generator.uniform(*size_range), generator.choice(colours))


# ------------------------------------------------------------------------ finishing

def add_glow(frame, strength, radius, threshold=90):
    """Light bloom, as added in the photography stage. Only bright areas glow."""
    if strength <= 0:
        return frame
    bright = frame.point(lambda value: 0 if value < threshold else int(min(255, (value - threshold) * 1.6)))
    halo = bright.filter(ImageFilter.GaussianBlur(radius))
    halo = halo.point(lambda value: int(value * strength))
    return ImageChops.screen(frame, halo)


def add_grain(frame, amount, seed):
    """Fine grain so that flat areas do not look synthetic."""
    if amount <= 0:
        return frame
    generator = np.random.default_rng(seed)
    pixels = np.asarray(frame, dtype=np.int16)
    noise = generator.integers(-amount, amount + 1, size=(HEIGHT, WIDTH, 1), dtype=np.int16)
    return Image.fromarray(np.clip(pixels + noise, 0, 255).astype(np.uint8))


def seeded(*parts):
    """A random generator that always gives the same drawing for the same name and number."""
    return random.Random("|".join(str(part) for part in parts))
