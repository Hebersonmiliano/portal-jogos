"""Rebuild the original M3.7 service rooftops. Requires only Python 3."""

import struct
import zlib
from pathlib import Path

WIDTH, HEIGHT = 1200, 90
pixels = bytearray(WIDTH * HEIGHT * 4)

INK = (9, 12, 30, 255)
WALL = (20, 25, 52, 255)
SIDE = (12, 16, 37, 255)
EDGE = (38, 49, 75, 255)
STEEL = (25, 36, 63, 255)
COOL_GLASS = (38, 73, 101, 255)
WARM_GLASS = (112, 69, 63, 255)


def rect(x, y, width, height, rgba):
    left, right = max(0, x), min(WIDTH, x + width)
    if left >= right:
        return
    stripe = bytes(rgba) * (right - left)
    for row in range(max(0, y), min(HEIGHT, y + height)):
        start = (row * WIDTH + left) * 4
        pixels[start : start + len(stripe)] = stripe


def warehouse(x, y, width, lit_columns):
    rect(x, y + 2, width, HEIGHT, WALL)
    rect(x + width - 8, y + 2, 8, HEIGHT, SIDE)
    rect(x - 1, y, width + 2, 3, INK)
    rect(x + 1, y + 2, width - 2, 1, EDGE)
    rect(x + 3, y + 8, width - 12, 2, SIDE)
    for column, left in enumerate(range(x + 7, x + width - 17, 13)):
        rect(left, y + 14, 8, 10, INK)
        color = lit_columns.get(column, STEEL)
        rect(left + 1, y + 15, 5, 3, color)
        rect(left + 1, y + 19, 5, 2, color)
        rect(left + 3, y + 15, 1, 6, SIDE)


def vent(x, y, width, height):
    rect(x, y, width, height, SIDE)
    rect(x + 1, y + 1, width - 2, 1, EDGE)
    for left in range(x + 2, x + width - 1, 3):
        rect(left, y + 3, 1, height - 4, STEEL)


def antenna(x, foot_y, height):
    top = foot_y - height
    rect(x, top, 1, height, EDGE)
    rect(x - 4, top + 5, 9, 1, STEEL)
    rect(x - 2, top + 8, 5, 1, EDGE)
    rect(x, top, 1, 2, WARM_GLASS)


# Service rooftops, lift housings, and water tank across the gap between storefronts.
# Shapes are authored once across the panorama so the visible openings have unique silhouettes.
warehouse(0, 64, 117, {1: COOL_GLASS})
warehouse(119, 56, 123, {0: WARM_GLASS, 3: COOL_GLASS, 6: COOL_GLASS})
warehouse(247, 65, 159, {4: COOL_GLASS, 8: WARM_GLASS})
warehouse(410, 58, 122, {1: COOL_GLASS, 3: WARM_GLASS, 6: COOL_GLASS})
warehouse(526, 65, 159, {2: COOL_GLASS, 8: WARM_GLASS})
warehouse(690, 59, 97, {2: COOL_GLASS, 4: WARM_GLASS})
warehouse(786, 51, 131, {0: WARM_GLASS, 3: COOL_GLASS, 6: COOL_GLASS})
warehouse(920, 63, 153, {4: WARM_GLASS, 7: COOL_GLASS})
warehouse(1076, 56, 124, {2: COOL_GLASS, 5: WARM_GLASS})

for roof_top in [(134, 50, 16, 6), (270, 58, 19, 7), (466, 51, 19, 7),
                 (604, 56, 24, 9), (708, 53, 16, 6), (852, 44, 24, 7),
                 (963, 56, 19, 7), (1119, 47, 23, 9)]:
    vent(*roof_top)
for mast in [(175, 56, 16), (444, 58, 15), (563, 65, 19), (763, 59, 12),
             (816, 51, 15), (887, 51, 14), (1022, 63, 18)]:
    antenna(*mast)

rect(499, 49, 2, 9, STEEL)
rect(511, 49, 2, 9, STEEL)
rect(496, 40, 20, 11, SIDE)
rect(498, 38, 16, 2, INK)
rect(498, 41, 15, 1, EDGE)
rect(497, 48, 18, 1, WALL)
rect(500, 42, 3, 6, STEEL)


def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))


rows = b"".join(
    b"\x00" + pixels[start : start + WIDTH * 4]
    for start in range(0, len(pixels), WIDTH * 4)
)
png = (
    b"\x89PNG\r\n\x1a\n"
    + chunk(b"IHDR", struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 6, 0, 0, 0))
    + chunk(b"IDAT", zlib.compress(rows, 9))
    + chunk(b"IEND", b"")
)
target = Path(__file__).resolve().parents[1] / "assets" / "stages" / "midground-m37.png"
target.write_bytes(png)
