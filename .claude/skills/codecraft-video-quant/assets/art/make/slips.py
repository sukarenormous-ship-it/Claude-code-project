"""Draws slips.png: an open box of paper slips, some up and some down. Drawn 4x and shrunk, in the style of the other pictures.

    python3 slips.py <folder for the PNG>
"""
import sys

from PIL import Image, ImageDraw
Z = 4; W, H = 460, 440
INK, BLUE, SKY, SHADE, PAPER, UP, DOWN = (15, 23, 42), (2, 132, 199), (186, 224, 245), (155, 198, 224), (255, 255, 255), (22, 163, 74), (220, 38, 38)
im = Image.new("RGBA", (W * Z, H * Z), (0, 0, 0, 0))
def slip(cx, cy, deg, up):
    p = Image.new("RGBA", (150 * Z, 190 * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((8 * Z, 8 * Z, 142 * Z, 182 * Z), 14 * Z, fill=PAPER, outline=INK, width=11 * Z)
    a = [(75, 34), (108, 74), (86, 74), (86, 112), (64, 112), (64, 74), (42, 74)]
    if not up: a = [(x, 146 - y) for x, y in a]
    d.polygon([(x * Z, y * Z) for x, y in a], fill=UP if up else DOWN)
    p = p.rotate(deg, expand=True, resample=Image.BICUBIC); im.alpha_composite(p, (round(cx * Z - p.width / 2), round(cy * Z - p.height / 2)))
for s in ((118, 120, 16, True), (346, 122, -17, False), (232, 104, -2, True), (176, 160, 7, False), (292, 164, -8, True)): slip(*s)
d = ImageDraw.Draw(im); q = lambda *b: tuple(v * Z for v in b)
d.rounded_rectangle(q(52, 236, 408, 428), 22 * Z, fill=SKY, outline=INK, width=13 * Z)
d.rectangle(q(372, 262, 395, 414), fill=SHADE)
d.rounded_rectangle(q(22, 206, 438, 268), 20 * Z, fill=BLUE, outline=INK, width=13 * Z)
im.resize((W, H), Image.LANCZOS).save(f"{sys.argv[1]}/slips.png")
