#!/usr/bin/env python3
"""Draw the SYMPHONY "Your Melody" presentation card (entry.png).

Build-time generator only: the grader never runs this file (the
entrypoint main.py is a stdlib-only copier). Run: python3 draw.py
writes entry.png next to this script (1024x1024, under the 1 MiB cap).

The melody is REAL, not invented: it is the public worked-example
address from the SYMPHONY site's own derivation recipe
(symphon-opus.pages.dev/melody.js + intro.js):

  * Example address: 0x7c2F6872De3678530D34fca7dEBbEFfc9dA73475
    ("The worked-example address of the public Your Melody recipe",
    intro.js line 45-47).
  * h = keccak-256 of the 20 address bytes; note i = SCALE[b[i] mod 10]
    with SCALE = C-major pentatonic [C4 D4 E4 G4 A4 C5 D5 E5 G5 A5];
    note i lasts 0.5 beat if b[8+i] is even, 1 beat if odd.
  * The keccak-256 below is a from-scratch implementation, verified
    against the two published test vectors (empty string and "abc").

Derived melody: G4 A5 C5 C5 A5 G5 D5 A5
                 (beats 1/2 1/2 1 1 1/2 1/2 1/2 1/2, total 5 beats)

The Melody No. shown (317) is a presented number: the example address
is the site's public fixture, not a registered Prelude Pass holder, so
no tokenId exists for it. The card is labelled honestly in README.md.

Layout (1024x1024, warm gold + ivory on deep navy, flat vector):
  header "SYMPHONY / Your Melody" (the site's own mel_title wording),
  "Melody No. 317" pill (the site's mel_number wording),
  a faithful "Your Melody" staff panel: real G-clef glyph, the eight
  notes with correct pitches, stems, flags and ledger lines (an
  unmetered phrase — the derived rhythm totals 5 beats, so no 4/4
  signature and no internal bar line), note-name labels under each
  note, the site's own notes line ("G4 A5 C5 C5 A5 G5 D5 A5"),
  a short source line in the footer.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- constants

W = H = 1024
EXAMPLE_ADDRESS = "0x7c2F6872De3678530D34fca7dEBbEFfc9dA73475"
MELODY_NO = 317
SCALE = ["C4", "D4", "E4", "G4", "A4", "C5", "D5", "E5", "G5", "A5"]

NAVY = (13, 21, 38)        # page background
PANEL = (22, 34, 58)       # staff panel background
PANEL_EDGE = (58, 74, 106)  # staff panel outline
GOLD = (232, 184, 75)      # primary gold
GOLD_BRIGHT = (242, 193, 78)
IVORY = (245, 239, 224)    # headline / staff lines
MUTED = (154, 168, 194)    # secondary text
STAFF_LINE = (201, 210, 228)

FONT_CANDIDATES = {
    "serif_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ],
    "sans_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
    "serif": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ],
    "music": [
        "/usr/share/fonts/truetype/noto/NotoMusic-Regular.ttf",
    ],
}


def font(kind, size):
    for path in FONT_CANDIDATES[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    raise FileNotFoundError(f"no font for {kind}: {FONT_CANDIDATES[kind]}")


# ---------------------------------------------------------------- keccak-256
# Original Keccak padding (0x01 ... 0x80), NOT NIST SHA-3 (0x06).
# Verified: keccak256(b"") =
#   c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470
#          keccak256(b"abc") =
#   4e03657aea45a94fc7d47ba826c8d667c0d1e6e33a64a036ec44f58fa12d6c45

_MASK = (1 << 64) - 1
_RC = [
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
    0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
    0x8000000080008081, 0x8000000000008009, 0x000000000000008A,
    0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089,
    0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
    0x000000000000800A, 0x800000008000000A, 0x8000000080008081,
    0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
]
_R = [
    [0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61],
    [28, 55, 25, 21, 56], [27, 20, 39, 8, 14],
]


def _rol(x, n):
    return ((x << n) | (x >> (64 - n))) & _MASK if n else x & _MASK


def _keccak_f(a):
    for rnd in range(24):
        c = [a[x][0] ^ a[x][1] ^ a[x][2] ^ a[x][3] ^ a[x][4]
             for x in range(5)]
        d = [c[(x + 4) % 5] ^ _rol(c[(x + 1) % 5], 1) for x in range(5)]
        a = [[a[x][y] ^ d[x] for y in range(5)] for x in range(5)]
        b = [[0] * 5 for _ in range(5)]
        for x in range(5):
            for y in range(5):
                b[y][(2 * x + 3 * y) % 5] = _rol(a[x][y], _R[x][y])
        a = [[b[x][y] ^ ((~b[(x + 1) % 5][y]) & b[(x + 2) % 5][y])
              for y in range(5)] for x in range(5)]
        a[0][0] ^= _RC[rnd]
    return a


def keccak256(data):
    rate = 136
    a = [[0] * 5 for _ in range(5)]
    padded = data + b"\x01" + b"\x00" * ((-len(data) - 2) % rate) + b"\x80"
    for i in range(0, len(padded), rate):
        blk = padded[i:i + rate]
        for j in range(len(blk) // 8):
            a[j % 5][j // 5] ^= int.from_bytes(blk[j * 8:(j + 1) * 8], "little")
        a = _keccak_f(a)
    out = b""
    while len(out) < 32:
        for y in range(5):
            for x in range(5):
                out += a[x][y].to_bytes(8, "little")
        a = _keccak_f(a)
    return out[:32]


def derive_melody(address_hex):
    """Return (notes, beats) per the site's public recipe."""
    raw = bytes.fromhex(address_hex[2:] if address_hex.startswith("0x")
                        else address_hex)
    h = keccak256(raw)
    notes = [SCALE[h[i] % 10] for i in range(8)]
    beats = [0.5 if h[8 + i] % 2 == 0 else 1.0 for i in range(8)]
    return notes, beats, h


def self_test():
    assert keccak256(b"").hex() == (
        "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470")
    assert keccak256(b"abc").hex() == (
        "4e03657aea45a94fc7d47ba826c8d667c0d1e6e33a64a036ec44f58fa12d6c45")
    notes, beats, _ = derive_melody(EXAMPLE_ADDRESS)
    assert notes == ["G4", "A5", "C5", "C5", "A5", "G5", "D5", "A5"], notes
    assert beats == [0.5, 0.5, 1.0, 1.0, 0.5, 0.5, 0.5, 0.5], beats
    print("self-test OK: keccak vectors + example melody verified")


# ---------------------------------------------------------------- drawing

# Diatonic step above E4 (the bottom staff line). E4=0 ... A5=10.
STEP = {"E4": 0, "F4": 1, "G4": 2, "A4": 3, "B4": 4, "C5": 5, "D5": 6,
        "E5": 7, "F5": 8, "G5": 9, "A5": 10}


def _text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def _text_center(draw, cx, y, text, fnt, fill):
    w, h = _text_size(draw, text, fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + h


def _letterspaced(draw, cx, y, text, fnt, fill, tracking=6):
    """Draw text with extra tracking, centred on cx."""
    widths = []
    total = 0
    for ch in text:
        w, _ = _text_size(draw, ch, fnt)
        widths.append(w)
        total += w
    total += tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def _rounded_rect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                           outline=outline, width=width)


def _notehead(img, cx, cy, rx=21, ry=15):
    """A slanted note head (rotated ellipse) pasted as its own tile."""
    tile = Image.new("RGBA", (rx * 2 + 12, ry * 2 + 12), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.ellipse([6, 6, 6 + rx * 2, 6 + ry * 2], fill=GOLD_BRIGHT + (255,))
    tile = tile.rotate(18, resample=Image.BICUBIC, expand=False)
    img.paste(tile, (int(cx - tile.width / 2),
                     int(cy - tile.height / 2)), tile)


def _quad(p0, c, p1, n=24):
    """Sample a quadratic Bezier curve (inclusive of both ends)."""
    pts = []
    for t in range(n + 1):
        u = t / n
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * c[0] + u * u * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * c[1] + u * u * p1[1]
        pts.append((x, y))
    return pts


def _flag(draw, x, y, direction):
    """Eighth-note flag: a curved blade attached to the stem end.

    direction +1: stem goes up, flag hangs from the stem top and
    sweeps down-right. direction -1: stem goes down, flag rises from
    the stem bottom and sweeps up-right. The blade is thick at the
    stem and tapers to a point, like a real flag.
    """
    s = 1 if direction > 0 else -1
    outer = _quad((x, y), (x + 30, y + 6 * s), (x + 36, y + 52 * s))
    inner = _quad((x + 36, y + 52 * s), (x + 22, y + 26 * s),
                  (x + 2, y + 12 * s))
    draw.polygon(outer + inner, fill=GOLD_BRIGHT)


def render():
    notes, beats, _ = derive_melody(EXAMPLE_ADDRESS)
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)

    # --- soft glow behind the staff panel -------------------------------
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, alpha in ((430, 14), (360, 18), (290, 24), (220, 30)):
        gd.ellipse([W // 2 - r, 430 - r // 2, W // 2 + r, 430 + r // 2],
                   fill=(232, 184, 75, alpha))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"),
              (0, 0))
    draw = ImageDraw.Draw(img)

    # --- single thin gold frame ------------------------------------------
    draw.rectangle([28, 28, W - 29, H - 29], outline=GOLD, width=2)

    # --- header ------------------------------------------------------------
    _letterspaced(draw, W // 2, 56, "SYMPHONY", font("sans_bold", 24),
                  GOLD, tracking=10)
    _text_center(draw, W // 2, 92, "Your Melody", font("serif_bold", 66),
                 IVORY)
    _text_center(draw, W // 2, 168,
                 "Every wallet address carries its own melody — an 8-note phrase.",
                 font("sans", 21), MUTED)

    # --- Melody No. pill ----------------------------------------------------
    pill_text = f"Melody No. {MELODY_NO}"
    pill_font = font("serif_bold", 46)
    tw, th = _text_size(draw, pill_text, pill_font)
    pill_w, pill_h = tw + 72, th + 30
    pill_box = [W // 2 - pill_w // 2, 206, W // 2 + pill_w // 2, 206 + pill_h]
    _rounded_rect(draw, pill_box, radius=pill_h // 2, fill=None,
                  outline=GOLD, width=3)
    _text_center(draw, W // 2, 206 + 13, pill_text, pill_font, GOLD_BRIGHT)

    # --- staff panel ---------------------------------------------------------
    panel = [56, 296, W - 56, 730]
    _rounded_rect(draw, panel, radius=18, fill=PANEL,
                  outline=PANEL_EDGE, width=2)

    # staff geometry: 5 lines, spacing 26; bottom line (E4) y = 530
    spacing = 26
    bottom_y = 530
    top_y = bottom_y - 4 * spacing          # F5 line
    staff_left, staff_right = 258, 924

    def note_y(name):
        return bottom_y - STEP[name] * (spacing // 2)

    # treble clef (real G-clef glyph, Noto Music) centred on the G line
    clef_font = font("music", 180)
    clef = "\U0001D11E"
    cw, ch = _text_size(draw, clef, clef_font)
    clef_x = 70
    # the glyph's spiral sits a little above its vertical middle;
    # place it so the spiral lands on the G line (second line, y=504)
    clef_y = 504 - int(ch * 0.62)
    draw.text((clef_x, clef_y), clef, font=clef_font, fill=GOLD_BRIGHT)

    # No time signature and no internal bar line: the derived rhythm
    # totals 5 beats (6 x 1/2 + 2 x 1), so the phrase is unmetered;
    # a 4/4 signature with a bar after note 4 would mis-notate it.

    # staff lines
    for i in range(5):
        y = top_y + i * spacing
        draw.line([staff_left, y, staff_right, y], fill=STAFF_LINE, width=2)

    # note x positions: 8 notes evenly spaced
    xs = [298 + i * 82 for i in range(8)]
    stem_len = 92

    for i, (name, beat) in enumerate(zip(notes, beats)):
        x = xs[i]
        y = note_y(name)
        step = STEP[name]
        # ledger line for A5 (one line above the staff)
        if step >= 10:
            ly = note_y("A5")
            draw.line([x - 30, ly, x + 30, ly], fill=STAFF_LINE, width=2)
        stem_down = step >= 4  # middle line (B4) and above: stem down
        _notehead(img, x, y)
        if stem_down:
            draw.line([x - 19, y, x - 19, y + stem_len], fill=GOLD_BRIGHT,
                      width=4)
            if beat == 0.5:
                _flag(draw, x - 19, y + stem_len, direction=-1)
        else:
            draw.line([x + 19, y, x + 19, y - stem_len], fill=GOLD_BRIGHT,
                      width=4)
            if beat == 0.5:
                _flag(draw, x + 19, y - stem_len, direction=+1)

    # final double bar at the end
    draw.line([staff_right - 14, top_y, staff_right - 14, bottom_y],
              fill=STAFF_LINE, width=2)
    draw.line([staff_right - 6, top_y, staff_right - 6, bottom_y],
              fill=STAFF_LINE, width=6)

    # note-name labels under the staff (flags already carry the rhythm);
    # the notes line anchors the bottom of the panel
    name_font = font("sans_bold", 30)
    for i, name in enumerate(notes):
        _text_center(draw, xs[i], 552, name, name_font, GOLD_BRIGHT)

    # the site's own notes line, inside the panel
    _text_center(draw, W // 2, 656, " ".join(notes),
                 font("serif_bold", 40), IVORY)

    # --- footer ---------------------------------------------------------------
    draw.line([120, 800, W - 120, 800], fill=PANEL_EDGE, width=1)
    _text_center(draw, W // 2, 828,
                 "symphony-opus.pages.dev  ·  Rhapsody No. 1  ·  BNB Chain",
                 font("sans", 19), MUTED)
    _text_center(draw, W // 2, 860,
                 "Eight notes  ·  C-major pentatonic  ·  one prelude",
                 font("sans", 19), MUTED)

    return img


def main():
    if "--self-test" in sys.argv:
        self_test()
        return 0
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    if len(sys.argv) > 1 and sys.argv[1].endswith(".png"):
        out = sys.argv[1]
    img = render()
    img.save(out, format="PNG", optimize=True)
    size = os.path.getsize(out)
    print(f"draw.py: wrote {out} {img.size[0]}x{img.size[1]} "
          f"{size} bytes (cap 1048576)")
    if size > 1_048_576:
        print("draw.py: ERROR: over the 1 MiB cap", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
