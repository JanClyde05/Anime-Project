"""Art setting of the containment hall, and the layouts drawn from it.

Studios keep a location consistent by designing it once (the art setting, 美術設定) and
drawing every shot's layout from that one design. This file is that design: the hall is
written down as a floor plan with heights, in metres, and projected in perspective for
any camera. It produces three things per shot:

  layout    the line drawing of the background (背景原図)
  block-in  flat colours for the chosen lighting, the base of the painted background
  depth     how far each surface is, for placing layers

Nothing from here appears on screen as it is. The background is painted over the
block-in, and the hall drawn here is only the guide that makes every shot agree.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from PIL import Image, ImageDraw

# ------------------------------------------------------------------ the design, in metres
HALF_WIDTH = 8.0          # the hall is 16 m wide
LENGTH = 36.0             # and 36 m long, from the entrance (z = 0) to the far wall
HEIGHT = 9.0
RIB_POSITIONS = (6.0, 12.0, 18.0, 30.0)
COLUMN_Z = 24.0           # the containment column stands on the centre line
COLUMN_RADIUS = 1.6
PLINTH_RADIUS = 2.3
STRIP_X = 4.6             # light strips in floor and ceiling
CONSOLE_Z = (13.0, 20.0)  # consoles along both walls
HIYUGO_SPOT = (2.0, 0.0, 12.5)   # where he stands in the Prologue
HIYUGO_HEIGHT = 1.65

# Flat colours per lighting state. Keys are surfaces; values are (near colour, far colour).
PALETTES = {
    "normal": {
        "floor": ((150, 160, 172), (96, 108, 124)), "walkway": ((176, 183, 192), (116, 126, 140)), "ceiling": ((122, 132, 147), (72, 82, 98)),
        "wall": ((166, 173, 183), (106, 117, 133)), "far_wall": ((122, 132, 148), (122, 132, 148)), "rib": ((192, 198, 206), (122, 132, 146)),
        "strip": ((238, 249, 255), (214, 238, 250)), "rail": ((205, 232, 246), (150, 190, 214)), "glass": ((150, 202, 228), (150, 202, 228)),
        "glass_edge": ((228, 246, 255), (228, 246, 255)), "metal": ((132, 142, 154), (92, 100, 112)), "screen": ((120, 200, 236), (96, 160, 200)),
        "console": ((98, 107, 121), (72, 80, 92)), "ring": ((112, 152, 182), (112, 152, 182)), "rubble": ((90, 96, 108), (60, 66, 78)),
        "fire": ((255, 122, 26), (255, 122, 26)),
    },
    "alarm": {
        "floor": ((70, 10, 16), (30, 4, 8)), "walkway": ((96, 14, 22), (40, 6, 10)), "ceiling": ((36, 5, 9), (16, 2, 5)), "wall": ((54, 8, 13), (24, 3, 7)),
        "far_wall": ((40, 6, 10), (40, 6, 10)), "rib": ((96, 14, 20), (40, 6, 10)), "strip": ((255, 70, 60), (255, 42, 42)),
        "rail": ((220, 50, 45), (140, 24, 24)), "glass": ((110, 20, 34), (110, 20, 34)), "glass_edge": ((255, 120, 110), (255, 120, 110)),
        "metal": ((90, 16, 22), (50, 8, 12)), "screen": ((255, 90, 80), (190, 40, 40)), "console": ((60, 9, 14), (30, 4, 8)),
        "ring": ((150, 26, 30), (150, 26, 30)), "rubble": ((40, 6, 10), (20, 3, 6)), "fire": ((255, 122, 26), (255, 122, 26)),
    },
    "ruin": {
        "floor": ((22, 12, 44), (9, 5, 20)), "walkway": ((30, 17, 60), (12, 7, 26)), "ceiling": ((6, 3, 14), (3, 2, 8)), "wall": ((16, 9, 34), (7, 4, 16)),
        "far_wall": ((10, 5, 24), (10, 5, 24)), "rib": ((34, 20, 70), (12, 7, 28)), "strip": ((40, 22, 80), (24, 12, 50)),
        "rail": ((30, 16, 60), (16, 8, 34)), "glass": ((60, 30, 120), (60, 30, 120)), "glass_edge": ((170, 110, 255), (170, 110, 255)),
        "metal": ((40, 24, 80), (20, 12, 44)), "screen": ((40, 22, 80), (24, 12, 50)), "console": ((24, 13, 50), (12, 7, 26)),
        "ring": ((50, 24, 100), (50, 24, 100)), "rubble": ((30, 18, 60), (12, 7, 28)), "fire": ((255, 122, 26), (255, 90, 20)),
    },
}


@dataclass
class Camera:
    position: tuple
    target: tuple
    horizontal_view_degrees: float = 60.0
    width: int = 1344
    height: int = 768

    def __post_init__(self):
        position = np.array(self.position, dtype=float)
        forward = np.array(self.target, dtype=float) - position
        self.forward = forward / np.linalg.norm(forward)
        right = np.cross(self.forward, np.array([0.0, 1.0, 0.0]))
        self.right = right / np.linalg.norm(right)
        self.up = np.cross(self.right, self.forward)
        self.origin = position
        self.focal = (self.width / 2) / math.tan(math.radians(self.horizontal_view_degrees) / 2)

    def to_view(self, point):
        offset = np.array(point, dtype=float) - self.origin
        return np.array([offset @ self.right, offset @ self.up, offset @ self.forward])

    def to_screen(self, view_point):
        return (self.width / 2 + self.focal * view_point[0] / view_point[2], self.height / 2 - self.focal * view_point[1] / view_point[2])

    def project(self, point):
        view_point = self.to_view(point)
        return self.to_screen(view_point), view_point[2]


# The shots of the Prologue, each seen from one fixed camera (so a shot can be reused: "multi-use").
CAMERAS = {
    "s1_wide": Camera((3.4, 1.15, 2.6), (-0.6, 4.4, COLUMN_Z), 64.0),
    "s2_behind_hiyugo": Camera((3.5, 1.6, 21.0), (-7.6, 2.1, 15.2), 50.0),
    "s3_alarm": Camera((-3.2, 2.0, 8.5), (2.6, 3.6, COLUMN_Z), 58.0),
    "s7_ruin": Camera((0.9, 1.1, 14.2), (-0.2, 2.5, COLUMN_Z), 62.0),
}


# ---------------------------------------------------------------------------- geometry

def box(x0, x1, y0, y1, z0, z1, surface):
    corners = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    index_sets = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
    return [([corners[index] for index in indices], surface) for indices in index_sets]


def cylinder(center_x, center_z, radius, y0, y1, surface, edge_surface=None, segments=28):
    faces = []
    for index in range(segments):
        angle_a = index / segments * math.tau
        angle_b = (index + 1) / segments * math.tau
        point_a = (center_x + radius * math.cos(angle_a), center_z + radius * math.sin(angle_a))
        point_b = (center_x + radius * math.cos(angle_b), center_z + radius * math.sin(angle_b))
        faces.append(([(point_a[0], y0, point_a[1]), (point_b[0], y0, point_b[1]), (point_b[0], y1, point_b[1]), (point_a[0], y1, point_a[1])], surface if edge_surface is None else (surface, edge_surface, index)))
    return faces


def strips(points_near, points_far, surface, count):
    """Split a long surface into slices from near to far so each can take its own tone."""
    faces = []
    for index in range(count):
        a, b = index / count, (index + 1) / count
        quad = [
            tuple(np.array(points_near[0]) * (1 - a) + np.array(points_far[0]) * a),
            tuple(np.array(points_near[1]) * (1 - a) + np.array(points_far[1]) * a),
            tuple(np.array(points_near[1]) * (1 - b) + np.array(points_far[1]) * b),
            tuple(np.array(points_near[0]) * (1 - b) + np.array(points_far[0]) * b),
        ]
        faces.append((quad, surface))
    return faces


def hall_faces(ruined=False):
    """Every surface of the hall. With ruined=True the column is shattered and the floor is covered in rubble."""
    w, h, length = HALF_WIDTH, HEIGHT, LENGTH
    faces = []
    faces += strips([(-w, 0, 0), (w, 0, 0)], [(-w, 0, length), (w, 0, length)], "floor", 24)
    faces += strips([(-w, h, 0), (w, h, 0)], [(-w, h, length), (w, h, length)], "ceiling", 24)
    faces += strips([(-w, 0, 0), (-w, h, 0)], [(-w, 0, length), (-w, h, length)], "wall", 24)
    faces += strips([(w, 0, 0), (w, h, 0)], [(w, 0, length), (w, h, length)], "wall", 24)
    faces.append(([(-w, 0, length), (w, 0, length), (w, h, length), (-w, h, length)], "far_wall"))
    faces += strips([(-1.5, 0.01, 0), (1.5, 0.01, 0)], [(-1.5, 0.01, COLUMN_Z - 3.6), (1.5, 0.01, COLUMN_Z - 3.6)], "walkway", 12)
    for index in range(40):                                       # the containment ring set into the floor
        angle_a, angle_b = index / 40 * math.tau, (index + 1) / 40 * math.tau
        faces.append(([
            (3.2 * math.cos(angle_a), 0.015, COLUMN_Z + 3.2 * math.sin(angle_a)), (3.6 * math.cos(angle_a), 0.015, COLUMN_Z + 3.6 * math.sin(angle_a)),
            (3.6 * math.cos(angle_b), 0.015, COLUMN_Z + 3.6 * math.sin(angle_b)), (3.2 * math.cos(angle_b), 0.015, COLUMN_Z + 3.2 * math.sin(angle_b)),
        ], "rail"))

    for side in (-1, 1):
        x = side * STRIP_X
        faces += strips([(x - 0.3, 0.02, 0), (x + 0.3, 0.02, 0)], [(x - 0.3, 0.02, length), (x + 0.3, 0.02, length)], "strip", 12)
        if not ruined:
            faces += strips([(x - 0.3, h - 0.02, 0), (x + 0.3, h - 0.02, 0)], [(x - 0.3, h - 0.02, length), (x + 0.3, h - 0.02, length)], "strip", 12)
        wall_x = side * (w - 0.02)
        faces += strips([(wall_x, 4.1, 0), (wall_x, 4.35, 0)], [(wall_x, 4.1, length), (wall_x, 4.35, length)], "rail", 12)

    for z in RIB_POSITIONS:
        if ruined and z in (18.0,):
            continue                                              # one frame has come down
        for side in (-1, 1):
            faces += box(side * w, side * (w - 0.55), 0, h, z - 0.3, z + 0.3, "rib")
        faces += box(-w, w, h - 0.6, h, z - 0.3, z + 0.3, "rib")

    for side in (-1, 1):                                          # consoles and the screens above them
        faces += box(side * 7.5, side * 6.3, 0, 0.95, CONSOLE_Z[0], CONSOLE_Z[1], "console")
        if not ruined:
            for z0 in (13.6, 16.9):
                faces.append(([(side * 6.9, 1.35, z0), (side * 6.9, 1.35, z0 + 2.5), (side * 6.9, 2.75, z0 + 2.5), (side * 6.9, 2.75, z0)], "screen"))

    ring = []                                                     # the conduit ring on the far wall
    for index in range(40):
        angle_a, angle_b = index / 40 * math.tau, (index + 1) / 40 * math.tau
        ring.append(([
            (2.7 * math.cos(angle_a), 4.5 + 2.7 * math.sin(angle_a), length - 0.05), (3.3 * math.cos(angle_a), 4.5 + 3.3 * math.sin(angle_a), length - 0.05),
            (3.3 * math.cos(angle_b), 4.5 + 3.3 * math.sin(angle_b), length - 0.05), (2.7 * math.cos(angle_b), 4.5 + 2.7 * math.sin(angle_b), length - 0.05),
        ], "ring"))
    faces += ring

    faces += cylinder(0, COLUMN_Z, PLINTH_RADIUS, 0, 0.8, "metal")
    if ruined:
        faces += cylinder(0, COLUMN_Z, COLUMN_RADIUS, 0.8, 2.1, "glass", "glass_edge")       # only a broken stump is left
        generator = np.random.default_rng(7)
        for _ in range(46):                                       # rubble
            x, z = generator.uniform(-7, 7), generator.uniform(15, 34)
            size = generator.uniform(0.3, 1.5)
            faces += box(x, x + size * generator.uniform(0.6, 1.6), 0, size * generator.uniform(0.3, 1.0), z, z + size, "rubble")
        for x, z, reach in ((-6.5, 20, 2.4), (6.2, 27, 3.0), (-4.5, 31, 2.0), (5.0, 18.5, 1.6)):
            faces.append(([(x - reach, 0, z), (x + reach, 0, z), (x + reach * 0.3, reach * 1.3, z), (x - reach * 0.4, reach * 0.9, z)], "fire"))
    else:
        faces += cylinder(0, COLUMN_Z, COLUMN_RADIUS, 0.8, 8.2, "glass", "glass_edge")
        faces += cylinder(0, COLUMN_Z, PLINTH_RADIUS, 8.2, h, "metal")
        for y in (2.2, 6.6):
            faces += cylinder(0, COLUMN_Z, COLUMN_RADIUS + 0.18, y, y + 0.28, "metal")
    return faces


# --------------------------------------------------------------------------- rendering

def _clip_to_front(view_points, near=0.15):
    """Cut a polygon at the plane just in front of the camera."""
    clipped = []
    for index, current in enumerate(view_points):
        previous = view_points[index - 1]
        current_in, previous_in = current[2] >= near, previous[2] >= near
        if current_in != previous_in:
            amount = (near - previous[2]) / (current[2] - previous[2])
            clipped.append(previous + (current - previous) * amount)
        if current_in:
            clipped.append(current)
    return clipped


def render(camera, lighting="normal", ruined=False, scale=2):
    """Return (block-in, layout, depth) for one camera."""
    palette = PALETTES[lighting]
    size = (camera.width * scale, camera.height * scale)
    block_in = Image.new("RGB", size, (0, 0, 0))
    layout = Image.new("L", size, 255)
    depth = Image.new("L", size, 0)
    colour_pen, line_pen, depth_pen = ImageDraw.Draw(block_in), ImageDraw.Draw(layout), ImageDraw.Draw(depth)

    prepared = []
    for points, surface in hall_faces(ruined):
        view_points = _clip_to_front([camera.to_view(point) for point in points])
        if len(view_points) < 3:
            continue
        distance = float(np.mean([point[2] for point in view_points]))
        prepared.append((distance, view_points, surface))
    prepared.sort(key=lambda item: -item[0])                      # far surfaces first

    for distance, view_points, surface in prepared:
        screen = [tuple(coordinate * scale for coordinate in camera.to_screen(point)) for point in view_points]
        if isinstance(surface, tuple):                            # the glass column: brighter at its edges
            base, edge, index = surface
            centre = np.mean(view_points, axis=0)
            facing = abs(centre[0] - camera.to_view((0, centre[1] + camera.origin[1], COLUMN_Z))[0]) / COLUMN_RADIUS
            name = edge if facing > 0.72 else base
        else:
            name = surface
        near_colour, far_colour = palette[name]
        amount = min(1.0, max(0.0, (distance - 3.0) / 30.0))
        colour = tuple(int(near_colour[channel] + (far_colour[channel] - near_colour[channel]) * amount) for channel in range(3))
        colour_pen.polygon(screen, fill=colour)
        outlined = name not in ("strip", "rail", "floor", "ceiling", "wall", "walkway", "glass", "glass_edge") and not (name == "metal" and len(view_points) == 4 and abs(view_points[0][1] - view_points[1][1]) < 1e-6)
        line_pen.polygon(screen, fill=255)
        if outlined:
            line_pen.line(screen + [screen[0]], fill=0, width=2 * scale)
        depth_pen.polygon(screen, fill=int(255 * (1.0 - min(1.0, distance / 40.0))))

    # the big edges of the room, which the strips above leave undrawn
    w, h, length = HALF_WIDTH, HEIGHT, LENGTH
    for start, end in (((-w, 0, 0.3), (-w, 0, length)), ((w, 0, 0.3), (w, 0, length)), ((-w, h, 0.3), (-w, h, length)), ((w, h, 0.3), (w, h, length))):
        view_points = _clip_to_front([camera.to_view(start), camera.to_view(end)])
        if len(view_points) == 2:
            line_pen.line([tuple(coordinate * scale for coordinate in camera.to_screen(point)) for point in view_points], fill=0, width=2 * scale)

    def draw_view_line(start, end, width=2):
        view_points = _clip_to_front([camera.to_view(start), camera.to_view(end)])
        if len(view_points) == 2:
            line_pen.line([tuple(coordinate * scale for coordinate in camera.to_screen(point)) for point in view_points], fill=0, width=width * scale)

    cylinders = [(PLINTH_RADIUS, 0.0, 0.8)]
    cylinders += [(COLUMN_RADIUS, 0.8, 2.1)] if ruined else [(COLUMN_RADIUS, 0.8, 8.2), (PLINTH_RADIUS, 8.2, h), (COLUMN_RADIUS + 0.18, 2.2, 2.48), (COLUMN_RADIUS + 0.18, 6.6, 6.88)]
    for radius, bottom, top in cylinders:
        rim_points = {}
        for level in (bottom, top):
            ring_points = [(radius * math.cos(index / 48 * math.tau), level, COLUMN_Z + radius * math.sin(index / 48 * math.tau)) for index in range(49)]
            screen_points = [camera.project(point)[0] for point in ring_points]
            rim_points[level] = screen_points
            facing = [camera.to_view(point)[2] <= camera.to_view((0, level, COLUMN_Z))[2] + 0.05 for point in ring_points]
            for index in range(48):
                if facing[index] and facing[index + 1]:              # only the half of the rim that faces the camera
                    line_pen.line([tuple(value * scale for value in screen_points[index]), tuple(value * scale for value in screen_points[index + 1])], fill=0, width=2 * scale)
        for pick in (min, max):                                       # the two sides of the silhouette
            lower = pick(rim_points[bottom], key=lambda point: point[0])
            upper = pick(rim_points[top], key=lambda point: point[0])
            line_pen.line([tuple(value * scale for value in lower), tuple(value * scale for value in upper)], fill=0, width=2 * scale)

    if not ruined:
        for side in (-1, 1):                                          # panel seams on the walls
            for level in (1.3, 6.9):
                draw_view_line((side * w, level, 0.3), (side * w, level, length), width=1)
            for z in range(3, int(length), 3):
                draw_view_line((side * w, 0, z), (side * w, h, z), width=1)

    final_size = (camera.width, camera.height)
    return block_in.resize(final_size, Image.LANCZOS), layout.resize(final_size, Image.LANCZOS), depth.resize(final_size, Image.LANCZOS)


def figure_box(camera, spot=HIYUGO_SPOT, height=HIYUGO_HEIGHT):
    """Where a standing figure of this height appears: (feet, head) in pixels. Used to scale the character layer."""
    feet, _ = camera.project(spot)
    head, _ = camera.project((spot[0], spot[1] + height, spot[2]))
    return feet, head
