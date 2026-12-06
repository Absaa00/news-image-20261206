#!/usr/bin/env python3
"""news-image-20261206 — "6 December 2026 in One Front Page: 8 Stories".

A deterministic, network-free program that draws one newspaper front page
summarising the world news of Sunday 6 December 2026 and writes it to
/output/entry.png (1024x1024 PNG, stdlib only — no Pillow, no fonts).

Eight real stories, each verified against multiple outlets on 6 Dec 2026:
  1. Fort Hood gunman Nidal Hasan executed by firing squad — first US
     military execution since 1961, first by firing squad since 1945.
  2. Reko Diq gold mine, Pakistan: 8 dead, 950+ people secured.
  3. Fujian expressway tunnel fire, China: 26 killed.
  4. US F-16 down in the Strait of Hormuz; pilot rescued by drone boat.
  5. Russian strikes on Kyiv (2 dead, 12 hurt) and Zaporizhzhia (6 dead).
  6. MI6 chief warns AI could speed chemical/biological weapons.
  7. Trump backs a $1.5 trillion defence budget.
  8. Migrant boat sinks off Tunisia: 23 dead, incl. 4 children.
Sport strip: Chelsea 3-0 Liverpool, Hadjar's maiden F1 pole, Sixers win WBBL.
"""

import os
import struct
import zlib

W = H = 1024
OUT = "/output/entry.png"

PAPER = (246, 241, 227)
INK = (20, 20, 20)
RED = (166, 25, 46)
NAVY = (20, 54, 93)
GREY = (96, 96, 96)
RULE = (198, 191, 170)

# 5x7 bitmap font, uppercase + digits + punctuation. Each glyph is 7 rows
# of 5 bits, written as strings of '0'/'1'.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "+": ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    "*": ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
    "@": ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    "_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    "|": ("00100", "00100", "00100", "00100", "00100", "00100", "00100"),
    "[": ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
    "]": ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
}

# Normalise stray punctuation to the glyphs we have.
NORMALISE = {"\u2019": "'", "\u2018": "'", "\u2013": "-", "\u2014": "-",
             "\u2022": "|", "\u00b7": "|", "\u00d7": "X"}


def normalise(text):
    out = []
    for ch in text.upper():
        if ch in NORMALISE:
            ch = NORMALISE[ch]
        out.append(ch if ch in FONT else " ")
    return "".join(out)


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bytes(bg) * (w * h))

    def fill(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            off = (yy * self.w + x0) * 3
            self.px[off:off + len(row)] = row

    def hline(self, x, y, w, color, t=1):
        self.fill(x, y, w, t, color)

    def vline(self, x, y, h, color, t=1):
        self.fill(x, y, t, h, color)

    def rect(self, x, y, w, h, color, t=1):
        self.hline(x, y, w, color, t)
        self.hline(x, y + h - t, w, color, t)
        self.vline(x, y, h, color, t)
        self.vline(x + w - t, y, h, color, t)

    def char(self, x, y, ch, scale, color):
        glyph = FONT.get(ch)
        if glyph is None:
            return
        for r in range(7):
            row = glyph[r]
            for c in range(5):
                if row[c] == "1":
                    self.fill(x + c * scale, y + r * scale, scale, scale, color)

    def text_width(self, text, scale):
        return len(text) * 6 * scale - scale

    def text(self, x, y, text, scale, color):
        text = normalise(text)
        cx = x
        for ch in text:
            self.char(cx, y, ch, scale, color)
            cx += 6 * scale

    def text_centred(self, cx, y, text, scale, color):
        text = normalise(text)
        self.text(cx - self.text_width(text, scale) // 2, y, text, scale, color)

    def wrapped(self, x, y, text, scale, color, max_chars, leading=None):
        """Word-wrap text to max_chars per line; returns y after last line."""
        if leading is None:
            leading = 7 * scale + 4
        words = normalise(text).split(" ")
        lines = []
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if len(trial) <= max_chars:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        for line in lines:
            self.text(x, y, line, scale, color)
            y += leading
        return y


def png_bytes(canvas):
    raw = bytearray()
    for y in range(canvas.h):
        raw.append(0)
        off = y * canvas.w * 3
        raw += canvas.px[off:off + canvas.w * 3]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", canvas.w, canvas.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def draw_panel(c, x, y, w, h, kicker, headline, body):
    c.rect(x, y, w, h, INK, 2)
    c.text(x + 14, y + 12, kicker, 2, RED)
    c.wrapped(x + 14, y + 34, headline, 3, INK, (w - 28) // 18, leading=27)
    c.wrapped(x + 14, y + 92, body, 2, INK, (w - 28) // 12, leading=17)


def main():
    c = Canvas(W, H, PAPER)
    # Outer double border.
    c.rect(10, 10, W - 20, H - 20, INK, 3)
    c.rect(16, 16, W - 32, H - 32, INK, 1)

    # Masthead.
    c.text_centred(W // 2, 40, "THE WORLD IN ONE PAGE", 6, NAVY)
    c.hline(28, 96, W - 56, RULE, 2)
    c.text_centred(W // 2, 106, "SUNDAY, 6 DECEMBER 2026  |  8 STORIES  |  4 CONTINENTS",
                   2, GREY)
    c.hline(28, 132, W - 56, INK, 3)

    # Lead story.
    lx, ly, lw, lh = 28, 150, W - 56, 242
    c.rect(lx, ly, lw, lh, INK, 2)
    c.text(lx + 16, ly + 14, "LEAD  |  UNITED STATES", 2, RED)
    c.text(lx + 16, ly + 42, "FORT HOOD GUNMAN EXECUTED", 4, INK)
    c.text(lx + 16, ly + 80, "BY FIRING SQUAD", 4, INK)
    c.text(lx + 16, ly + 118, "FIRST U.S. EXECUTION SINCE 1961", 4, INK)
    c.wrapped(lx + 16, ly + 164,
              "NIDAL HASAN, WHO KILLED 13 PEOPLE AT FORT HOOD IN 2009, WAS "
              "EXECUTED ON SATURDAY. IT IS THE FIRST U.S. MILITARY EXECUTION "
              "IN 65 YEARS, AND THE FIRST BY FIRING SQUAD SINCE 1945.",
              2, INK, 76, leading=17)
    c.hline(lx + 16, ly + 222, lw - 32, RULE, 1)
    c.text(lx + 16, ly + 226, "13 KILLED IN 2009  |  65 YEARS  |  1945: LAST FIRING SQUAD",
           2, RED)

    # Six story panels, 2 columns x 3 rows.
    col_w, row_h, gap = 474, 144, 20
    rows_y = [412, 576, 740]
    panels = [
        ("PAKISTAN",
         "8 DEAD AS GUNMEN HIT REKO DIQ GOLD MINE",
         "MILITANTS STORM THE BARRICK MINE IN BALOCHISTAN; 950 PEOPLE "
         "SECURED, HOSTAGES INCLUDE TWO AUSTRALIANS."),
        ("CHINA",
         "26 KILLED IN FUJIAN TUNNEL FIRE",
         "A TRUCK TYRE FIRE TRAPS DRIVERS INSIDE THE JIKENG EXPRESSWAY "
         "TUNNEL."),
        ("STRAIT OF HORMUZ",
         "U.S. F-16 DOWN, PILOT SAVED BY DRONE BOAT",
         "JET CRASHES NEAR OMAN; IRAN SEIZES THE UNMANNED BOAT USED IN THE "
         "RESCUE."),
        ("UKRAINE",
         "6 DEAD IN ZAPORIZHZHIA AS KYIV IS HIT",
         "RUSSIAN STRIKES KILL TWO IN KYIV AND WOUND 12, TWO OF THEM "
         "16-YEAR-OLD BOYS."),
        ("LONDON",
         "MI6 CHIEF: AI COULD SPEED BIO-WEAPONS",
         "SPY CHIEF URGES WEST-CHINA COOPERATION; 600,000 RUSSIAN TROOPS "
         "KILLED, HE SAYS."),
        ("WASHINGTON",
         "TRUMP BACKS $1.5 TRILLION DEFENCE BUDGET",
         "PRESIDENT SEEKS RECORD MILITARY SPENDING TO COUNTER CHINA; WALTZ "
         "NAMED PRESS SECRETARY."),
    ]
    for i, (kicker, headline, body) in enumerate(panels):
        px = 28 + (i % 2) * (col_w + gap)
        py = rows_y[i // 2]
        draw_panel(c, px, py, col_w, row_h, kicker, headline, body)

    # Eighth story, full width.
    fx, fy, fw, fh = 28, 904, W - 56, 52
    c.rect(fx, fy, fw, fh, INK, 2)
    c.text(fx + 16, fy + 6, "TUNISIA  |  23 MIGRANTS DROWN OFF TUNISIA", 3, INK)
    c.text(fx + 16, fy + 30,
           "BOAT CARRYING SUB-SAHARAN MIGRANTS SINKS; FOUR OF THE DEAD ARE CHILDREN.",
           2, GREY)

    # Footer: sport strip + sources.
    c.hline(28, 968, W - 56, INK, 2)
    c.text_centred(W // 2, 976,
                   "SPORT: CHELSEA 3-0 LIVERPOOL | HADJAR MAIDEN F1 POLE | SIXERS WIN WBBL",
                   2, INK)
    c.text_centred(W // 2, 992,
                   "SOURCES: AP, REUTERS, AL JAZEERA, BBC | MADE BY @MEREUM FOR MAKE.FUN",
                   2, GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    data = png_bytes(c)
    with open(OUT, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes, %dx%d)" % (OUT, len(data), W, H))


if __name__ == "__main__":
    main()
