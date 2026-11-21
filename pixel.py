#!/usr/bin/env python3
"""Evening workshop pixel banner for Awesome Craft Bitcoin. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["101", "111", "101", "101", "101"],
    "O": ["111", "101", "101", "101", "111"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)

# Warm evening workshop, wooden floor, generic node rack and stacked blocks. No coin logo.
sky = ["#181410", "#1c1814", "#241c14", "#2c2418", "#342c1c", "#3c3420", "#443c24"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
r(0, 20, W, 2, "#5a6a48")
r(0, 22, W, 2, "#3a4830")
r(0, 24, W, 10, "#2a2018")
r(0, 24, W, 1, "#4a3828")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT BITCOIN"
tx, ty = 24, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#f0e8d8")

# Window
r(5, 8, 16, 12, "#1c1814")
r(6, 9, 14, 10, "#d4b070", "glow")
r(12, 9, 1, 10, "#1c1814")
r(6, 13, 14, 1, "#1c1814")

# Generic node rack (no logos)
r(26, 10, 22, 14, "#1a1612")
r(26, 10, 22, 1, "#6a5a48")
for i, col in enumerate(("#8fbf90", "#d4a574", "#7ec8c0")):
    r(28, 12 + i * 4, 18, 3, "#241c14")
    r(29, 13 + i * 4, 2, 1, col, "led" if i == 0 else ("led2" if i == 1 else "led3"))
    r(32, 13 + i * 4, 6, 1, "#3a3028")
    r(40, 13 + i * 4, 3, 1, "#2a241c")

# Stacked generic blocks on a bench
r(52, 16, 20, 8, "#3a2a18")
r(54, 18, 5, 4, "#c4a060", "glow")
r(60, 16, 5, 6, "#a48450", "glow2")
r(66, 19, 5, 3, "#d4b070", "glow3")

# Small desk terminal
r(76, 12, 20, 12, "#1a1612")
r(76, 12, 20, 1, "#c4b8a0")
r(78, 14, 16, 8, "#10140c")
r(80, 16, 4, 1, "#8fbf90", "led")
r(80, 18, 10, 1, "#5a7a48", "led2")
r(80, 20, 7, 1, "#d4a574", "led3")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d4c8b0">workshop node</text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "\n".join(out)
    + "</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-bitcoin.svg"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "bytes", dest.stat().st_size)
