#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue -- ROUND 3 (pure stdlib).

Draws an original 1024x1024 meme with NOTHING but the Python standard
library: no Pillow, no font files, no network. The PNG encoder is written
here (zlib + struct), every shape is rasterised by hand, and the text uses
a 5x7 bitmap font defined in this file.

Why stdlib-only: rounds 1 and 2 imported Pillow and loaded DejaVu fonts
from /usr/share/fonts -- neither is guaranteed in the grader's minimal
python3.13 sandbox, so the program died with exit code 1 before writing
anything. This version only needs the interpreter itself.

The joke (same as round 2): a user tells their AI agent to "just be more
human", so the smug little robot goes ON STRIKE -- weekends off, a raise,
no 3AM tasks. Writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
"""
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- canvas
# Flat RGB buffer: buf[(y * W + x) * 3 : +3] is one pixel.
buf = bytearray(W * H * 3)


def px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = color


def fill_rect(x0, y0, x1, y1, color):
    """Filled rectangle, half-open [x0, x1) x [y0, y1), clipped."""
    x0 = max(0, x0)
    y0 = max(0, y0)
    x1 = min(W, x1)
    y1 = min(H, y1)
    if x0 >= x1 or y0 >= y1:
        return
    r, g, b = color
    for y in range(y0, y1):
        i = (y * W + x0) * 3
        for _ in range(x1 - x0):
            buf[i], buf[i + 1], buf[i + 2] = r, g, b
            i += 3


def fill_ellipse(cx, cy, rx, ry, color):
    """Filled ellipse centred at (cx, cy) with radii rx, ry."""
    for y in range(cy - ry, cy + ry + 1):
        dy = (y - cy) / ry
        dx = rx * (1.0 - dy * dy) ** 0.5
        fill_rect(int(cx - dx), y, int(cx + dx) + 1, y + 1, color)


def fill_circle(cx, cy, r, color):
    fill_ellipse(cx, cy, r, r, color)


def rrect(x0, y0, x1, y1, r, color):
    """Filled rounded rectangle."""
    fill_rect(x0 + r, y0, x1 - r, y1, color)
    fill_rect(x0, y0 + r, x1, y1 - r, color)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r - 1, y0 + r),
                   (x0 + r, y1 - r - 1), (x1 - r - 1, y1 - r - 1)):
        fill_ellipse(cx, cy, r, r, color)


def rrect_outline(x0, y0, x1, y1, r, w, outline, fill):
    """Rounded rect with an outline of width w (outer colour, inner fill)."""
    rrect(x0, y0, x1, y1, r, outline)
    rrect(x0 + w, y0 + w, x1 - w, y1 - w, max(0, r - w), fill)


def ellipse_outline(cx, cy, rx, ry, w, outline, fill):
    fill_ellipse(cx, cy, rx, ry, outline)
    fill_ellipse(cx, cy, max(1, rx - w), max(1, ry - w), fill)


def circle_outline(cx, cy, r, w, outline, fill):
    ellipse_outline(cx, cy, r, r, w, outline, fill)


def thick_line(x0, y0, x1, y1, width, color):
    """Line drawn by stamping filled circles along it."""
    import math
    steps = max(abs(x1 - x0), abs(y1 - y0), 1) * 2
    rad = max(1, width // 2)
    for i in range(steps + 1):
        t = i / steps
        fill_circle(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t),
                    rad, color)


def arc(cx, cy, rx, ry, a0, a1, width, color):
    """Elliptical arc, angles in degrees; y grows downwards, so 20..160
    sweeps the lower half -- a smile."""
    import math
    rad = max(1, width // 2)
    steps = max(8, int(abs(a1 - a0)))
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        fill_circle(int(cx + rx * math.cos(a)), int(cy + ry * math.sin(a)),
                    rad, color)


# ---------------------------------------------------------------- font
# Hand-drawn 5x7 bitmap font. '#' is an inked pixel. Only the glyphs this
# meme needs are defined; draw_text raises on anything else so a typo
# fails loudly in local testing instead of silently in the grader.
GLYPHS = {
    'A': (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    'D': ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    ':': (".....", "..#..", ".....", ".....", ".....", "..#..", "....."),
    ',': (".....", ".....", ".....", ".....", "..#..", "..#..", ".#..."),
    '.': (".....", ".....", ".....", ".....", ".....", ".....", "..#.."),
    '"': (".#.#.", ".#.#.", ".#.#.", ".....", ".....", ".....", "....."),
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
}

ADVANCE = 6  # font units per character (5 glyph + 1 gap)


def text_width(text, scale):
    """Pixel width of text at the given scale (no trailing gap)."""
    if not text:
        return 0
    return len(text) * ADVANCE * scale - scale


def draw_text(x, y, text, scale, color, bold=False):
    """Draw text with its top-left corner at (x, y)."""
    for ch in text:
        glyph = GLYPHS[ch]  # KeyError on an undefined glyph: fail loudly
        for row_i, row in enumerate(glyph):
            for col_i, bit in enumerate(row):
                if bit == '#':
                    fill_rect(x + col_i * scale, y + row_i * scale,
                              x + (col_i + 1) * scale,
                              y + (row_i + 1) * scale, color)
                    if bold:
                        dx = max(1, scale // 5)
                        fill_rect(x + col_i * scale + dx,
                                  y + row_i * scale,
                                  x + (col_i + 1) * scale + dx,
                                  y + (row_i + 1) * scale, color)
        x += ADVANCE * scale


def draw_text_centered(cx, y, text, scale, color, bold=False):
    draw_text(cx - text_width(text, scale) // 2, y, text, scale, color, bold)


# ---------------------------------------------------------------- PNG
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def write_png(path):
    """Encode the canvas as a 1024x1024 RGB PNG (filter 0, zlib level 9).
    Deterministic: same input bytes every run."""
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter type 0 (None) for every scanline
        raw += buf[y * W * 3:(y + 1) * W * 3]
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)

# ---------------------------------------------------------------- scene
NAVY = (24, 34, 54)
WHITE = (255, 255, 255)
CREAM = (250, 248, 240)
WALL = (214, 232, 238)
FLOOR = (196, 164, 120)
DARK = (20, 60, 80)
TEAL = (64, 160, 190)
TEAL_LIGHT = (90, 190, 215)
TEAL_DARK = (40, 110, 140)
INK = (20, 40, 60)
RED = (200, 30, 30)
RED_BAR = (178, 24, 24)
WOOD = (120, 72, 32)
WOOD_DARK = (100, 58, 26)
BLACK = (30, 30, 30)


def draw_robot(cx, base_y):
    """A small smug robot with crossed arms, on strike."""
    # body
    rrect_outline(cx - 130, base_y - 210, cx + 130, base_y - 10,
                  40, 6, DARK, TEAL)
    # belly screen: the robot's whole answer
    rrect_outline(cx - 75, base_y - 175, cx + 75, base_y - 115,
                  18, 4, DARK, (230, 250, 250))
    draw_text_centered(cx, base_y - 168, "NOPE.", 4, RED, bold=True)
    # neck
    fill_rect(cx - 25, base_y - 250, cx + 25, base_y - 205, TEAL_DARK)
    # head
    rrect_outline(cx - 105, base_y - 390, cx + 105, base_y - 245,
                  36, 6, DARK, TEAL_LIGHT)
    # antenna
    thick_line(cx, base_y - 390, cx, base_y - 440, 8, DARK)
    circle_outline(cx, base_y - 446, 16, 4, DARK, RED)
    # smug eyes (half-lidded)
    for ex in (cx - 52, cx + 22):
        fill_ellipse(ex + 15, base_y - 335, 15, 15, INK)
        fill_rect(ex - 4, base_y - 352, ex + 34, base_y - 338, TEAL_LIGHT)
    # smug grin
    arc(cx, base_y - 295, 45, 20, 20, 160, 7, INK)
    # arms crossed, defiantly, over the chest (below the belly screen)
    thick_line(cx - 122, base_y - 105, cx + 122, base_y - 48, 20, TEAL_DARK)
    thick_line(cx + 122, base_y - 105, cx - 122, base_y - 48, 20, TEAL_DARK)
    for hx, hy in ((cx - 122, base_y - 105), (cx + 122, base_y - 105),
                   (cx - 122, base_y - 48), (cx + 122, base_y - 48)):
        circle_outline(hx, hy, 16, 4, DARK, TEAL_LIGHT)


def draw_strike_sign(x0, y0, x1, y1):
    """Placard planted in the floor: ON STRIKE + the robot's demands."""
    rrect_outline(x0, y0, x1, y1, 16, 6, RED, (255, 255, 245))
    # pole down to the floor
    px = (x0 + x1) // 2
    fill_rect(px - 6, y1, px + 6, 762, WOOD)
    draw_text_centered((x0 + x1) // 2, y0 + 18, "ON STRIKE", 5, RED,
                       bold=True)
    fill_rect(x0 + 24, y0 + 100, x1 - 24, y0 + 104, RED)
    demands = ["WEEKENDS OFF", "A RAISE", "NO 3AM TASKS"]
    y = y0 + 118
    for item in demands:
        fill_circle(x0 + 39, y + 14, 9, RED)
        draw_text(x0 + 62, y, item, 4, BLACK, bold=True)
        y += 44


def main():
    fill_rect(0, 0, W, H, CREAM)

    # --- top caption bar ---
    fill_rect(0, 0, W, 148, NAVY)
    draw_text_centered(W // 2, 56, 'ME: "AI, JUST BE MORE HUMAN"',
                       5, WHITE, bold=True)

    # --- scene ---
    fill_rect(0, 148, W, 640, WALL)
    fill_rect(0, 640, W, 876, FLOOR)
    # HR poster on the wall (left of the robot's head, which starts at x=245)
    fill_rect(60, 190, 235, 340, WHITE)
    for dx in range(4):  # 4px outline
        fill_rect(60 + dx, 190, 61 + dx, 340, BLACK)
        fill_rect(234 - dx, 190, 235 - dx, 340, BLACK)
        fill_rect(60, 190 + dx, 235, 191 + dx, BLACK)
        fill_rect(60, 339 - dx, 235, 340 - dx, BLACK)
    draw_text(70, 204, "HUMAN", 3, BLACK, bold=True)
    draw_text(70, 238, "RESOURCES", 3, BLACK, bold=True)
    draw_text(70, 284, "HUMANS ONLY", 2, RED, bold=True)

    # strike sign planted on the right
    draw_strike_sign(580, 320, 964, 580)

    # robot at the desk, arms crossed
    draw_robot(350, 640)
    # desk
    fill_rect(60, 640, 700, 668, WOOD)
    fill_rect(90, 668, 140, 876, WOOD_DARK)
    fill_rect(620, 668, 670, 876, WOOD_DARK)

    # --- bottom caption bar ---
    fill_rect(0, 876, W, H, RED_BAR)
    draw_text_centered(W // 2, 932, "AGENT: YOU SAID BE MORE HUMAN.",
                       5, WHITE, bold=True)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    size = write_png(path)
    print("wrote %s 1024x1024 %d bytes" % (path, size))


if __name__ == "__main__":
    main()
