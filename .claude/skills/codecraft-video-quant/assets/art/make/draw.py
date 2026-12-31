"""Eight flat illustrations in the channel's theme, drawn with PIL only. Canvas is 400 x 400 units.

    python3 draw.py <folder for the PNGs>

A new picture: one more function here in the same colours and line weight, then copy its PNG into assets/art/ and name it in
references/visual-system.md. It also writes sheet.png, all of them side by side, to look at.
"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
OUT = sys.argv[1]
FD = str(Path(__file__).resolve().parents[2] / "fonts")
K, N = 8, 400
INK, WHITE, BLUE, SKY, PALE = "#0F172A", "#FFFFFF", "#0284C7", "#BAE0F5", "#E0F2FE"
NAVY, GREY, GOLD, SAND, RED, GREEN = "#1E293B", "#CBD5E1", "#F5B83D", "#F1DDB0", "#DC2626", "#16A34A"
W = 9

def ell(cx, cy, rx, ry=None, a0=0, a1=360):
    ry = ry or rx; n = 90
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def rr(x0, y0, x1, y1, r):
    return ell(x1 - r, y0 + r, r, r, -90, 0) + ell(x1 - r, y1 - r, r, r, 0, 90) + ell(x0 + r, y1 - r, r, r, 90, 180) + ell(x0 + r, y0 + r, r, r, 180, 270)
def bez(*p):
    a, b, c, d = p
    return [tuple((1 - t) ** 3 * a[k] + 3 * (1 - t) ** 2 * t * b[k] + 3 * (1 - t) * t * t * c[k] + t ** 3 * d[k] for k in (0, 1)) for t in [i / 40 for i in range(41)]]
def rot(pts, deg, cx=200, cy=200):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]

class Pic:
    def __init__(self): self.im = Image.new("RGBA", (N * K, N * K), (0, 0, 0, 0))
    def line(self, pts, col=INK, w=W, close=False):
        d = ImageDraw.Draw(self.im); q = [(x * K, y * K) for x, y in pts] + ([(pts[0][0] * K, pts[0][1] * K)] if close else [])
        d.line(q, fill=col, width=round(w * K), joint="curve"); r = w * K / 2
        for x, y in q: d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    def shape(self, pts, fill, shade=14, w=W, dark=.13):
        """Flat fill, one soft band of shade on the lower right, even dark outline."""
        m = Image.new("L", self.im.size, 0); ImageDraw.Draw(m).polygon([(x * K, y * K) for x, y in pts], fill=255)
        self.im.paste(Image.new("RGBA", self.im.size, fill), (0, 0), m)
        if shade:
            o = Image.new("L", m.size, 0); o.paste(m, (-shade * K, -shade * K))
            band = ImageChops.subtract(m, o).point(lambda v: int(v * dark))
            self.im.alpha_composite(Image.merge("RGBA", [Image.new("L", m.size, c) for c in (15, 23, 42)] + [band]))
        if w: self.line(pts, w=w, close=True)
    def text(self, s, x, y, size, col=INK, deg=0):
        t = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        ImageDraw.Draw(t).text((x * K, y * K), s, font=ImageFont.truetype(FD + "/Kanit-ExtraBold.ttf", size * K), fill=col, anchor="mm")
        self.im.alpha_composite(t.rotate(deg, center=(x * K, y * K), resample=Image.BICUBIC))
    def done(self): return self.im.resize((N * 2, N * 2), Image.LANCZOS)

def dice():
    p = Pic(); c, t, l, r, b = (200, 190), (200, 60), (75, 125), (325, 125), (200, 340)
    lb, rb = (75, 272), (325, 272)
    p.shape([t, r, c, l], WHITE, 0); p.shape([l, c, b, lb], PALE, 0); p.shape([c, r, rb, b], SKY, 0)
    def pips(o, u, v, uv, col=INK):
        for a, e in uv:
            q = [(o[0] + (a + .1 * math.cos(z)) * u[0] + (e + .1 * math.sin(z)) * v[0], o[1] + (a + .1 * math.cos(z)) * u[1] + (e + .1 * math.sin(z)) * v[1]) for z in [i * math.pi / 30 for i in range(60)]]
            p.shape(q, col, 0, w=0)
    sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
    pips(l, sub(t, l), sub(c, l), [(.5, .5)], RED)
    pips(l, sub(c, l), sub(lb, l), [(.27, .25), (.5, .5), (.73, .75)])
    pips(c, sub(r, c), sub(b, c), [(.27, .25), (.73, .25), (.27, .75), (.73, .75), (.5, .5)])
    return p.done()
def coin():
    p = Pic()
    for i in range(3):
        y = 318 - i * 40
        p.shape(ell(130, y, 82, 26, 0, 180) + ell(130, y - 32, 82, 26, 180, 360), GOLD, 0); p.shape(ell(130, y - 32, 82, 26), "#FAD27A", 0)
    p.shape(ell(248, 190, 112), GOLD, 16); p.line(ell(248, 190, 84), "#B7791F", 6); p.text("B", 248, 186, 104, "#7A4B0B"); p.line([(243, 126), (243, 254)], "#7A4B0B", 9)
    return p.done()
def magnifier():
    p = Pic(); g = rot(rr(182, 300, 218, 392, 16), -45, 200, 200)
    p.line([(262, 262), (292, 292)], INK, 34); p.shape(rot(rr(178, 318, 222, 415, 18), -45, 200, 200), NAVY, 10)
    p.shape(ell(168, 168, 116), WHITE, 0); p.shape(ell(168, 168, 94), PALE, 0, w=7)
    p.line([(104, 206), (138, 172), (164, 190), (222, 128)], BLUE, 12); p.line([(192, 126), (224, 126), (224, 158)], BLUE, 12)
    return p.done()
def box():
    p = Pic(); p.shape(rr(66, 158, 334, 342, 16), SKY, 16); p.shape(rr(46, 98, 354, 166, 16), BLUE, 12)
    p.line(ell(200, 218, 30, 34, 180, 360), INK, 24); p.line(ell(200, 218, 30, 34, 180, 360), GREY, 8)
    p.shape(rr(150, 220, 250, 304, 14), GOLD, 12); p.shape(ell(200, 254, 11), INK, 0, w=0); p.line([(200, 258), (200, 278)], INK, 9)
    return p.done()
def scales():
    p = Pic(); p.shape(rr(110, 326, 290, 356, 13), NAVY, 0); p.shape(rr(188, 92, 212, 330, 6), GREY, 6)
    a, b = (76, 142), (324, 98); p.line([a, b], INK, 24); p.line([a, b], BLUE, 8); p.shape(ell(200, 120, 20), GOLD, 5)
    for (x, y), fill in ((a, "#F8B4B4"), (b, "#A7E3BC")):
        p.line([(x, y), (x - 50, y + 104)], w=6); p.line([(x, y), (x + 50, y + 104)], w=6)
        p.shape(ell(x, y + 104, 62, 44, 0, 180), fill, 9)
    return p.done()
def hourglass():
    p = Pic()
    glass = [(112, 82)] + bez((112, 82), (112, 160), (184, 172), (186, 200)) + bez((186, 200), (184, 228), (112, 240), (112, 318)) + [(288, 318)] + bez((288, 318), (288, 240), (216, 228), (214, 200)) + bez((214, 200), (216, 172), (288, 160), (288, 82))
    p.shape(glass, PALE, 0)
    p.shape([(131, 136)] + bez((131, 136), (146, 165), (192, 175), (196, 198)) + bez((204, 198), (208, 175), (254, 165), (269, 136)), GOLD, 0, w=0)
    p.shape(bez((126, 312), (136, 280), (170, 258), (200, 254)) + bez((200, 254), (230, 258), (264, 280), (274, 312)), GOLD, 0, w=0)
    p.line([(200, 200), (200, 262)], GOLD, 7); p.line(glass, close=True)
    for y in (48, 318): p.shape(rr(84, y, 316, y + 36, 14), NAVY, 0)
    return p.done()
def shield():
    p = Pic()
    def s(k):
        q = bez((200, 46), (240, 78), (290, 88), (326, 88)) + bez((326, 88), (332, 220), (290, 310), (200, 358)) + bez((200, 358), (110, 310), (68, 220), (74, 88)) + bez((74, 88), (110, 88), (160, 78), (200, 46))
        return [(200 + (x - 200) * k, 200 + (y - 200) * k) for x, y in q]
    p.shape(s(1), BLUE, 0); p.shape(s(.78), PALE, 14, w=0); p.line([(142, 204), (184, 246), (262, 158)], INK, 36); p.line([(142, 204), (184, 246), (262, 158)], GREEN, 20)
    return p.done()
def warning():
    p = Pic(); v = [(200, 78), (332, 312), (68, 312)]; q = []
    p.line(v, INK, 62, True); p.line(v, GOLD, 44, True); p.shape(v, GOLD, 0, w=0)
    p.shape([(182, 146), (218, 146), (209, 236), (191, 236)], INK, 0, w=8); p.shape(ell(200, 280, 18), INK, 0, w=0)
    return p.done()

ITEMS = [("dice", dice, "ลูกเต๋า", "ความบังเอิญ โชคดี"), ("coin", coin, "เหรียญ", "กำไร fee เงินทุน"), ("magnifier", magnifier, "แว่นขยาย", "ตรวจสอบ backtest"), ("box", box, "กล่องล็อก", "กันข้อมูล out-of-sample"),
         ("scales", scales, "ตาชั่ง", "ได้กับเสีย เทียบสองทาง"), ("hourglass", hourglass, "นาฬิกาทราย", "ระยะเวลา รอผล"), ("shield", shield, "โล่", "คุมความเสี่ยง stop loss"), ("warning", warning, "ป้ายเตือน", "กับดัก ข้อควรระวัง")]
cw, ch, g = 480, 590, 36
sheet = Image.new("RGB", (cw * 4 + g * 5, ch * 2 + g * 3), "#E2E8F0"); d = ImageDraw.Draw(sheet)
for i, (n, fn, name, use) in enumerate(ITEMS):
    im = fn(); im.save(f"{OUT}/{n}.png"); x, y = g + i % 4 * (cw + g), g + i // 4 * (ch + g)
    d.rounded_rectangle((x, y, x + cw, y + ch), 28, fill="#F8FAFC")
    for a in range(x + 30, x + cw - 10, 40):
        for b in range(y + 30, y + ch - 10, 40): d.ellipse((a - 1.5, b - 1.5, a + 1.5, b + 1.5), fill="#D5DDE8")
    im = im.resize((400, 400), Image.LANCZOS); sheet.paste(im, (x + 40, y + 24), im)
    d.text((x + cw / 2, y + 470), name, font=ImageFont.truetype(FD + "/Kanit-Bold.ttf", 44), fill=INK, anchor="mm")
    d.text((x + cw / 2, y + 528), use, font=ImageFont.truetype(FD + "/Kanit-Regular.ttf", 30), fill="#475569", anchor="mm")
sheet.save(f"{OUT}/sheet.png")
