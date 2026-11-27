#!/usr/bin/env python3
"""news-image-20261126: one image summing up Thursday 26 November 2026.

A pure-standard-library Python program. It draws a newspaper front page
(1024x1024 PNG) from fixed data baked into this file: no network, no
randomness, no clock, so every run writes the same bytes to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Design: masthead with the date, one lead story, six short stories in a
list, and a footer. Text is drawn with a small 5x7 bitmap font defined
below, scaled up, so every letter is crisp and exactly as written.
"""

import os
import struct
import zlib

W = 1024
H = 1024

# ------------------------------------------------------------------ palette
PAPER = (248, 244, 233)   # warm newsprint
INK = (24, 24, 24)       # near-black ink
RED = (178, 34, 34)      # accent red
GREY = (96, 96, 96)      # secondary text

# ------------------------------------------------------------------ font
# 5x7 bitmap font. Each glyph is 7 rows of 5 characters; '#' is ink.
# Only the characters this image uses are defined (A-Z, 0-9 and a few
# punctuation marks); everything is uppercase by design.
FONT = {
    'A': (
        ".###.",
        "#...#",
        "#...#",
        "#####",
        "#...#",
        "#...#",
        "#...#",
    ),
    'B': (
        "####.",
        "#...#",
        "#...#",
        "####.",
        "#...#",
        "#...#",
        "####.",
    ),
    'C': (
        ".####",
        "#....",
        "#....",
        "#....",
        "#....",
        "#....",
        ".####",
    ),
    'D': (
        "####.",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "####.",
    ),
    'E': (
        "#####",
        "#....",
        "#....",
        "####.",
        "#....",
        "#....",
        "#####",
    ),
    'F': (
        "#####",
        "#....",
        "#....",
        "####.",
        "#....",
        "#....",
        "#....",
    ),
    'G': (
        ".####",
        "#....",
        "#....",
        "#.###",
        "#...#",
        "#...#",
        ".###.",
    ),
    'H': (
        "#...#",
        "#...#",
        "#...#",
        "#####",
        "#...#",
        "#...#",
        "#...#",
    ),
    'I': (
        "#####",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "#####",
    ),
    'J': (
        "..###",
        "...#.",
        "...#.",
        "...#.",
        "...#.",
        "#..#.",
        ".##..",
    ),
    'K': (
        "#...#",
        "#..#.",
        "#.#..",
        "##...",
        "#.#..",
        "#..#.",
        "#...#",
    ),
    'L': (
        "#....",
        "#....",
        "#....",
        "#....",
        "#....",
        "#....",
        "#####",
    ),
    'M': (
        "#...#",
        "##.##",
        "#.#.#",
        "#.#.#",
        "#...#",
        "#...#",
        "#...#",
    ),
    'N': (
        "#...#",
        "##..#",
        "##..#",
        "#.#.#",
        "#..##",
        "#..##",
        "#...#",
    ),
    'O': (
        ".###.",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ),
    'P': (
        "####.",
        "#...#",
        "#...#",
        "####.",
        "#....",
        "#....",
        "#....",
    ),
    'Q': (
        ".###.",
        "#...#",
        "#...#",
        "#...#",
        "#.#.#",
        "#..#.",
        ".##.#",
    ),
    'R': (
        "####.",
        "#...#",
        "#...#",
        "####.",
        "#.#..",
        "#..#.",
        "#...#",
    ),
    'S': (
        ".####",
        "#....",
        "#....",
        ".###.",
        "....#",
        "....#",
        "####.",
    ),
    'T': (
        "#####",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
    ),
    'U': (
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ),
    'V': (
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
    ),
    'W': (
        "#...#",
        "#...#",
        "#...#",
        "#.#.#",
        "#.#.#",
        "##.##",
        "#...#",
    ),
    'X': (
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
        ".#.#.",
        "#...#",
        "#...#",
    ),
    'Y': (
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
    ),
    'Z': (
        "#####",
        "....#",
        "...#.",
        "..#..",
        ".#...",
        "#....",
        "#####",
    ),
    '0': (
        ".###.",
        "#...#",
        "#..##",
        "#.#.#",
        "##..#",
        "#...#",
        ".###.",
    ),
    '1': (
        "..#..",
        ".##..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        ".###.",
    ),
    '2': (
        ".###.",
        "#...#",
        "....#",
        "...#.",
        "..#..",
        ".#...",
        "#####",
    ),
    '3': (
        "####.",
        "....#",
        "....#",
        ".###.",
        "....#",
        "....#",
        "####.",
    ),
    '4': (
        "...#.",
        "..##.",
        ".#.#.",
        "#..#.",
        "#####",
        "...#.",
        "...#.",
    ),
    '5': (
        "#####",
        "#....",
        "####.",
        "....#",
        "....#",
        "#...#",
        ".###.",
    ),
    '6': (
        ".###.",
        "#....",
        "#....",
        "####.",
        "#...#",
        "#...#",
        ".###.",
    ),
    '7': (
        "#####",
        "....#",
        "...#.",
        "...#.",
        "..#..",
        "..#..",
        "..#..",
    ),
    '8': (
        ".###.",
        "#...#",
        "#...#",
        ".###.",
        "#...#",
        "#...#",
        ".###.",
    ),
    '9': (
        ".###.",
        "#...#",
        "#...#",
        ".####",
        "....#",
        "....#",
        ".###.",
    ),
    ' ': (
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
    ),
    ',': (
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        ".##..",
        ".#...",
    ),
    '.': (
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        "..#..",
    ),
    "'": (
        "..#..",
        "..#..",
        ".#...",
        ".....",
        ".....",
        ".....",
        ".....",
    ),
    '-': (
        ".....",
        ".....",
        ".....",
        ".###.",
        ".....",
        ".....",
        ".....",
    ),
    '%': (
        "#...#",
        "#..##",
        "...#.",
        "..#..",
        ".#...",
        "##..#",
        "#...#",
    ),
}

# ------------------------------------------------------------------ canvas
# RGB bytearray, row-major, pre-filled with the paper colour.
canvas = bytearray(bytes(PAPER) * (W * H))


def _px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        canvas[i] = color[0]
        canvas[i + 1] = color[1]
        canvas[i + 2] = color[2]


def rect(x, y, w, h, color):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes(color) * (x1 - x0)
    for yy in range(y0, y1):
        s = (yy * W + x0) * 3
        canvas[s:s + len(row)] = row


def disc(cx, cy, r, color):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            if (xx - cx) * (xx - cx) + (yy - cy) * (yy - cy) <= r * r:
                _px(xx, yy, color)


def text_width(text, scale):
    if not text:
        return 0
    return len(text) * 6 * scale - scale


def draw_text(text, x, y, scale, color):
    cx = x
    for ch in text:
        glyph = FONT.get(ch)
        if glyph is None:
            cx += 6 * scale
            continue
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == '#':
                    rect(cx + col * scale, y + row * scale, scale, scale, color)
        cx += 6 * scale


def draw_text_centered(text, cx, y, scale, color):
    draw_text(text, cx - text_width(text, scale) // 2, y, scale, color)


def wrap_text(text, max_width, scale):
    words = text.split(' ')
    lines = []
    cur = ''
    for w in words:
        # A single word wider than the line is split so it can never
        # overflow the content width.
        while text_width(w, scale) > max_width:
            cut = max_width // (6 * scale)
            lines.append(w[:cut])
            w = w[cut:]
        trial = w if not cur else cur + ' ' + w
        if text_width(trial, scale) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ content
MASTHEAD = "THE WORLD TODAY"
DATE_LINE = "THURSDAY, 26 NOVEMBER 2026"
LEAD_HEAD = ["FUEL TANKER BLAST", "KILLS 31 IN CAIRO"]
LEAD_BODY = ("A FUEL TANKER OVERTURNED AND EXPLODED ON CAIRO'S RING ROAD, "
             "CHARRING 27 VEHICLES. THE DRIVER WAS ARRESTED.")
STORIES = [
    ("US UNVEILS TARIFFS ON 14 NATIONS",
     "CHINA CAPPED AT 20%, INDIA 25%, VIETNAM 35%. HEARING JANUARY 25."),
    ("MINES HIT TANKERS IN STRAIT OF HORMUZ",
     "TWO TANKERS, ONE A SUPERTANKER, STRUCK MINES OFF OMAN. OIL PRICES JUMP."),
    ("RUSSIAN MISSILES HIT KYIV MALL",
     "SEVEN WOUNDED IN DESNIANSKYI DISTRICT AS 113 DRONES FLEW OVERNIGHT."),
    ("MACY'S PARADE POSTPONED BY STORM",
     "FIRST POSTPONEMENT IN THE PARADE'S 100-YEAR HISTORY. NOW ON SATURDAY."),
    ("UK NET MIGRATION FALLS TO 77,000",
     "LOWEST SINCE 1997 OUTSIDE THE PANDEMIC, IN THE YEAR TO JUNE 2026."),
    ("HOUTHIS STRIKE SAUDI REFINERY",
     "PROJECTILE HITS JAZAN PLANT, KILLING ONE WORKER. RIYADH INTERCEPTS MISSILES."),
]
FOOTER = "26 NOVEMBER 2026 - THE WORLD IN ONE IMAGE"


# ------------------------------------------------------------------ layout
def draw():
    # masthead
    draw_text_centered(MASTHEAD, W // 2, 24, 8, INK)
    draw_text_centered(DATE_LINE, W // 2, 88, 3, RED)
    rect(40, 118, 944, 4, RED)
    rect(40, 126, 944, 2, INK)
    # lead story
    draw_text("TOP STORY", 40, 140, 3, RED)
    draw_text(LEAD_HEAD[0], 40, 168, 7, INK)
    draw_text(LEAD_HEAD[1], 40, 222, 7, INK)
    # death-toll badge
    disc(880, 220, 55, RED)
    draw_text_centered("31", 880, 199, 6, PAPER)
    # lead summary, wrapped to the content width (at most 3 lines, so it
    # never reaches the divider below)
    y = 282
    for ln in wrap_text(LEAD_BODY, 944, 4)[:3]:
        draw_text(ln, 40, y, 4, INK)
        y += 36
    # divider, then the six short stories
    rect(40, 394, 944, 2, INK)
    y = 410
    for head, body in STORIES:
        draw_text(head, 40, y, 4, INK)
        by = y + 34
        # at most 2 summary lines per story, so rows never overlap
        for ln in wrap_text(body, 944, 3)[:2]:
            draw_text(ln, 40, by, 3, GREY)
            by += 26
        y += 88
    # footer
    rect(40, 945, 944, 2, INK)
    draw_text_centered(FOOTER, W // 2, 955, 3, GREY)


# ------------------------------------------------------------------ png
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)
    return out


def png_bytes():
    raw = bytearray()
    for yy in range(H):
        raw.append(0)  # filter: none
        raw += canvas[yy * W * 3:(yy + 1) * W * 3]
    comp = zlib.compress(bytes(raw), 6)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + _chunk(b"IHDR", ihdr)
            + _chunk(b"IDAT", comp)
            + _chunk(b"IEND", b""))


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    draw()
    data = png_bytes()
    with open(os.path.join(outdir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
