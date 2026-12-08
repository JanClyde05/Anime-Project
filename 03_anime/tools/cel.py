"""Character layers ("cels") and the photography step that seats them in a background.

In a studio the character is drawn and painted on its own layer, the background is
painted separately, and the photography department puts them together: it matches the
character's colour to the scene, adds the light that falls on the character, and
softens what is out of focus. These functions do the same jobs.

Needs Pillow and NumPy.
"""

from __future__ import annotations

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

MARKER = (255, 0, 254)


def cut_out(path, tolerance=36, seed_step=20, hole_tolerance=24):
    """Remove the flat backdrop a character was generated on.

    The backdrop is found by flooding inward from the edges of the picture. The flood
    stops at the character's outline, so colours inside the figure that happen to
    resemble the backdrop are kept.
    """
    picture = Image.open(path).convert("RGB")
    flooded = picture.copy()
    width, height = picture.size
    border = [(x, 0) for x in range(0, width, seed_step)] + [(x, height - 1) for x in range(0, width, seed_step)]
    border += [(0, y) for y in range(0, height, seed_step)] + [(width - 1, y) for y in range(0, height, seed_step)]
    corner_colours = [np.array(picture.getpixel(point), dtype=float) for point in ((2, 2), (width - 3, 2))]
    for point in border:
        colour = np.array(flooded.getpixel(point), dtype=float)
        if tuple(int(value) for value in colour) == MARKER:
            continue
        if min(np.abs(colour - corner).max() for corner in corner_colours) > 90:
            continue                                   # the figure touches the edge here; do not flood from it
        ImageDraw.floodfill(flooded, point, MARKER, thresh=tolerance)
    # Pockets of backdrop enclosed by hair or limbs are not reached from the edges; flood those too.
    reached = np.all(np.asarray(flooded) == np.array(MARKER), axis=2)
    if reached.any():
        backdrop_colour = np.median(np.asarray(picture)[reached], axis=0)
        original = np.asarray(picture, dtype=float)
        for y in range(0, height, 5):
            for x in range(0, width, 5):
                if reached[y, x] or np.abs(original[y, x] - backdrop_colour).max() > hole_tolerance:
                    continue
                if tuple(flooded.getpixel((x, y))) != MARKER:
                    ImageDraw.floodfill(flooded, (x, y), MARKER, thresh=hole_tolerance)
    backdrop = np.all(np.asarray(flooded) == np.array(MARKER), axis=2)
    alpha = Image.fromarray(np.where(backdrop, 0, 255).astype(np.uint8))
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    cel = picture.convert("RGBA")
    cel.putalpha(alpha)
    return cel


def tint(cel, ambient, amount=1.0):
    """Match the character to the scene: multiply its colours by the colour of the light in the room."""
    red, green, blue, alpha = cel.split()
    toned = ImageChops.multiply(Image.merge("RGB", (red, green, blue)), Image.new("RGB", cel.size, ambient))
    mixed = Image.blend(Image.merge("RGB", (red, green, blue)), toned, amount)
    mixed.putalpha(alpha)
    return mixed


def rim_light(cel, colour, offset, strength=0.9, softness=2.0):
    """Light on the edge of the figure that faces a light source. `offset` points from the figure toward the light."""
    alpha = cel.getchannel("A")
    shifted = ImageChops.offset(alpha, -offset[0], -offset[1])
    edge = ImageChops.subtract(alpha, shifted).filter(ImageFilter.GaussianBlur(softness))
    edge = edge.point(lambda value: int(min(255, value * strength)))
    glow = Image.composite(Image.new("RGB", cel.size, colour), Image.new("RGB", cel.size, (0, 0, 0)), edge)
    lit = ImageChops.screen(cel.convert("RGB"), glow)
    lit.putalpha(alpha)
    return lit


def place(canvas, cel, feet=None, height=None, center=None, scale=None, flip=False):
    """Put a cel on the canvas. Either stand it on `feet` at a pixel `height`, or centre it at `center` with `scale`."""
    if flip:
        cel = cel.transpose(Image.FLIP_LEFT_RIGHT)
    box = cel.getchannel("A").getbbox()
    cel = cel.crop(box)
    if height is not None:
        scale = height / cel.height
    cel = cel.resize((max(1, round(cel.width * scale)), max(1, round(cel.height * scale))), Image.LANCZOS)
    if feet is not None:
        position = (round(feet[0] - cel.width / 2), round(feet[1] - cel.height))
    else:
        position = (round(center[0] - cel.width / 2), round(center[1] - cel.height / 2))
    canvas.paste(cel, position, cel)
    return position, cel.size


def out_of_focus(picture, radius):
    """Soften a background that sits behind a close-up, as a lens would."""
    return picture.filter(ImageFilter.GaussianBlur(radius))


def bloom(picture, strength=0.5, radius=14, threshold=150):
    """Light spreading from the brightest areas (the diffusion filter of the photography stage)."""
    bright = picture.point(lambda value: 0 if value < threshold else int(min(255, (value - threshold) * 2.0)))
    halo = bright.filter(ImageFilter.GaussianBlur(radius)).point(lambda value: int(value * strength))
    return ImageChops.screen(picture, halo)


def shade(picture, colour, top=0.0, bottom=0.0, left=0.0, right=0.0, edges=0.0):
    """Darken toward chosen sides with a colour (the 'para' gradients of the photography stage)."""
    width, height = picture.size
    ys = np.linspace(0, 1, height)[:, None]
    xs = np.linspace(0, 1, width)[None, :]
    amount = top * (1 - ys) ** 2 + bottom * ys ** 2 + left * (1 - xs) ** 2 + right * xs ** 2
    amount = amount + edges * (((xs - 0.5) * 2) ** 2 + ((ys - 0.5) * 2) ** 2) / 2
    amount = np.clip(amount, 0, 1)[..., None]
    pixels = np.asarray(picture.convert("RGB"), dtype=np.float32)
    shaded = pixels * (1 - amount) + pixels * (np.array(colour, dtype=np.float32) / 255.0) * amount
    return Image.fromarray(np.clip(shaded, 0, 255).astype(np.uint8))


def grain(picture, amount=3, seed=0):
    generator = np.random.default_rng(seed)
    pixels = np.asarray(picture.convert("RGB"), dtype=np.int16)
    noise = generator.integers(-amount, amount + 1, size=pixels.shape[:2] + (1,), dtype=np.int16)
    return Image.fromarray(np.clip(pixels + noise, 0, 255).astype(np.uint8))


VIOLET = (138, 60, 255)
CRIMSON = (255, 46, 99)


def dark_matter_cell(picture, center, radius, rim=1.0, seed=0):
    """The prop used in every shot: a flat black disc with a thin rim of bent light, violet into crimson.

    It is always drawn by this one function, so it looks the same wherever it appears.
    """
    import math
    import random

    scale = 4
    pad = int(radius * 1.25) + 6
    tile = Image.new("RGBA", (pad * 2 * scale, pad * 2 * scale), (0, 0, 0, 0))
    pen = ImageDraw.Draw(tile)
    middle = pad * scale
    generator = random.Random(seed)
    ring = (radius + max(1.5, radius * 0.08)) * scale
    for index in range(36):
        start = index * 10 + generator.uniform(-2, 2)
        blend = 0.5 + 0.5 * math.sin(math.radians(start) + 0.9)
        colour = tuple(int(VIOLET[channel] + (CRIMSON[channel] - VIOLET[channel]) * blend) for channel in range(3))
        pen.arc([middle - ring, middle - ring, middle + ring, middle + ring], start, start + 12, fill=colour + (int(255 * rim),), width=max(2, int(radius * 0.17 * scale)))
    disc = radius * scale
    pen.ellipse([middle - disc, middle - disc, middle + disc, middle + disc], fill=(0, 0, 0, 255))
    tile = tile.resize((pad * 2, pad * 2), Image.LANCZOS)
    picture.paste(tile, (round(center[0] - pad), round(center[1] - pad)), tile)
