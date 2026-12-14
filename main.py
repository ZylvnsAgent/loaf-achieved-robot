"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

One deterministic 1024x1024 PNG: a tiny earnest kitchen robot, apron and
face dusted white from losing a fight with a bag of flour, hoists a
hilariously lopsided sourdough loaf overhead like a trophy. The loaf sags
off its board; a chalk sign on the counter reads LOAF ACHIEVED!
Warm, uncluttered kitchen; face and loaf share the centre of the joke.
Drawn with Pillow shapes only, supersampled 2x, no network, no randomness.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

SS = 2  # supersample factor
W = H = 1024 * SS

CREAM = (255, 243, 221)
PEACH = (255, 214, 170)
WALL = (255, 231, 199)
WOOD = (176, 116, 72)
WOOD_D = (140, 86, 50)
TEAL = (87, 184, 166)
TEAL_D = (58, 143, 128)
TEAL_L = (150, 220, 205)
INK = (74, 47, 35)
APRON = (255, 250, 238)
CRUST = (214, 138, 62)
CRUST_D = (176, 99, 40)
CRUST_L = (244, 190, 110)
FLOUR = (255, 255, 252)
AMBER = (255, 183, 71)


def s(v):
    return int(v * SS)


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, s(size))
    return ImageFont.load_default(size=s(size))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def blob(draw, cx, cy, rx, ry, wobble, fill, outline=None, width=0, phase=0.0):
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        r = 1 + wobble * math.sin(3 * a + phase) + 0.4 * wobble * math.sin(7 * a)
        pts.append((s(cx + rx * r * math.cos(a)), s(cy + ry * r * math.sin(a))))
    draw.polygon(pts, fill=fill, outline=outline, width=s(width))


def flour_splat(draw, cx, cy, r, alpha=235):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for dx, dy, rr in ((0, 0, 1.0), (-0.8, 0.25, 0.62), (0.85, 0.2, 0.58),
                       (-0.35, -0.55, 0.55), (0.45, -0.5, 0.5), (0.1, 0.65, 0.6)):
        d.ellipse(box(cx + dx * r - rr * r, cy + dy * r - rr * r * 0.72,
                      cx + dx * r + rr * r, cy + dy * r + rr * r * 0.72),
                  fill=FLOUR + (alpha,))
    return layer


def sparkle(draw, cx, cy, r, fill):
    pts = []
    for i in range(8):
        a = math.pi * i / 4 - math.pi / 2
        rad = r if i % 2 == 0 else r * 0.32
        pts.append((s(cx + rad * math.cos(a)), s(cy + rad * math.sin(a))))
    draw.polygon(pts, fill=fill)


def background(img):
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=lerp(CREAM, PEACH, t))
    # faint wall tiles
    for x in range(0, 1024, 128):
        d.line([s(x), 0, s(x), s(800)], fill=(248, 220, 184), width=s(3))
    for y in range(0, 800, 128):
        d.line([0, s(y), W, s(y)], fill=(248, 220, 184), width=s(3))
    # window, left: morning light
    d.rounded_rectangle(box(56, 120, 300, 470), radius=s(28), fill=(255, 252, 240),
                        outline=WOOD, width=s(10))
    d.rounded_rectangle(box(76, 140, 280, 450), radius=s(20), fill=(190, 228, 240))
    d.ellipse(box(96, 160, 196, 260), fill=(255, 226, 140))
    d.ellipse(box(150, 300, 320, 372), fill=(255, 255, 255))
    d.ellipse(box(60, 340, 210, 404), fill=(255, 255, 255))
    d.line([s(178), s(140), s(178), s(450)], fill=WOOD, width=s(8))
    d.line([s(76), s(295), s(280), s(295)], fill=WOOD, width=s(8))
    # light shaft
    shaft = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shaft)
    sd.polygon([(s(280), s(180)), (s(760), s(560)), (s(700), s(760)), (s(280), s(450))],
               fill=(255, 240, 190, 52))
    img.paste(Image.alpha_composite(img.convert("RGBA"), shaft).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    # shelf, right: two jars and a plant, nothing more
    d.rounded_rectangle(box(736, 300, 968, 322), radius=s(8), fill=WOOD)
    for x, col in ((770, (232, 150, 110)), (848, (150, 190, 150))):
        d.rounded_rectangle(box(x, 226, x + 58, 300), radius=s(12), fill=col,
                            outline=INK, width=s(4))
        d.rounded_rectangle(box(x - 4, 212, x + 62, 230), radius=s(8), fill=WOOD_D)
    d.polygon([(s(922), s(300)), (s(934), s(252)), (s(958), s(252)), (s(966), s(300))],
              fill=(206, 112, 78), outline=INK, width=s(4))
    for dx, dy in ((-22, -34), (0, -48), (24, -32), (-12, -58), (14, -60)):
        d.ellipse(box(946 + dx - 17, 252 + dy - 13, 946 + dx + 17, 252 + dy + 13),
                  fill=(110, 176, 116))
    # string lights across the top
    for i in range(13):
        x = 40 + i * 79
        y = 52 + 26 * math.sin(math.pi * i / 12)
        if i:
            px = 40 + (i - 1) * 79
            py = 52 + 26 * math.sin(math.pi * (i - 1) / 12)
            d.line([s(px), s(py - 16), s(x), s(y - 16)], fill=INK, width=s(3))
        d.ellipse(box(x - 11, y - 16, x + 11, y + 16), fill=(255, 205, 105),
                  outline=(214, 150, 60), width=s(3))


def counter(img):
    d = ImageDraw.Draw(img)
    d.rectangle(box(0, 806, 1024, 1024), fill=(196, 132, 84))
    d.rectangle(box(0, 806, 1024, 844), fill=WOOD)
    d.line([0, s(844), W, s(844)], fill=WOOD_D, width=s(5))
    for x in (170, 512, 854):
        d.rounded_rectangle(box(x - 130, 878, x + 130, 992), radius=s(14),
                            outline=(164, 104, 62), width=s(6))
        d.ellipse(box(x - 10, 924, x + 10, 944), fill=WOOD_D)
    # flour dusting on the counter top, kept thin so the boots stay visible
    for cx, cy, r in ((330, 822, 40), (690, 820, 46), (512, 826, 52)):
        img.paste(Image.alpha_composite(
            img.convert("RGBA"), flour_splat(d, cx, cy, r, 110)).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    # chalk sign, left
    sign = Image.new("RGBA", (s(300), s(220)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sign)
    sd.rounded_rectangle(box(6, 6, 294, 214), radius=s(14), fill=(74, 92, 84),
                         outline=WOOD_D, width=s(10))
    sd.text((s(150), s(66)), "LOAF", font=font(52), fill=FLOUR, anchor="mm")
    sd.text((s(150), s(128)), "ACHIEVED!", font=font(44), fill=(255, 226, 150), anchor="mm")
    sd.text((s(150), s(180)), "first sourdough", font=font(27), fill=(220, 238, 228),
            anchor="mm")
    sign = sign.rotate(4, resample=Image.BICUBIC, expand=True)
    img.paste(sign, (s(28), s(596)), sign)
    # flour sack, right, spilling
    d = ImageDraw.Draw(img)
    d.polygon([(s(806), s(806)), (s(820), s(668)), (s(946), s(668)), (s(962), s(806))],
              fill=(238, 222, 192), outline=INK, width=s(5))
    d.rectangle(box(816, 640, 950, 676), fill=(222, 200, 162), outline=INK, width=s(5))
    d.text((s(883), s(736)), "FLOUR", font=font(40), fill=(150, 104, 62), anchor="mm")
    img.paste(Image.alpha_composite(
        img.convert("RGBA"), flour_splat(d, 782, 806, 34, 200)).convert("RGB"), (0, 0))


def loaf(img):
    """Huge lopsided loaf on a board, sagging off the right edge."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # board
    d.rounded_rectangle(box(212, 318, 812, 356), radius=s(18), fill=WOOD,
                        outline=INK, width=s(5))
    d.line([s(240), s(337), s(784), s(337)], fill=WOOD_D, width=s(4))
    # loaf body: big dome, right side drooping past the board
    blob(d, 500, 232, 268, 122, 0.045, CRUST, outline=INK, width=6, phase=0.6)
    # sagging drip over the right edge
    blob(d, 748, 300, 74, 88, 0.06, CRUST, outline=INK, width=6, phase=2.0)
    d.rectangle(box(700, 238, 800, 318), fill=CRUST)
    d.line([s(800), s(250), s(812), s(340)], fill=INK, width=s(6))
    # baked shading: soft top light, darker belly, no hard bands
    blob(d, 430, 192, 196, 74, 0.05, CRUST_L, phase=1.2)
    blob(d, 520, 312, 224, 34, 0.04, (198, 118, 54), phase=0.2)
    # scoring: three single curved slashes that open like little smiles
    for cx, cy in ((368, 202), (498, 178), (624, 200)):
        d.arc(box(cx - 66, cy - 30, cx + 66, cy + 42), start=18, end=162,
              fill=(255, 240, 210), width=s(15))
        d.arc(box(cx - 66, cy - 22, cx + 66, cy + 50), start=18, end=162,
              fill=CRUST_D, width=s(4))
    # flour dust on the crust
    for cx, cy, r in ((350, 150, 42), (610, 140, 36), (730, 250, 30)):
        layer = Image.alpha_composite(layer, flour_splat(d, cx, cy, r, 170))
    d = ImageDraw.Draw(layer)
    # steam curls
    for cx in (400, 540, 660):
        pts = [(s(cx + 22 * math.sin(t / 26)), s(100 - t)) for t in range(0, 80, 6)]
        d.line(pts, fill=(255, 255, 255, 230), width=s(10))
    layer = layer.rotate(-5, resample=Image.BICUBIC, center=(s(512), s(330)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"), (0, 0))


def robot(img):
    d = ImageDraw.Draw(img)
    cx = 512
    # raised arms first (behind body), reaching up to the board
    for side in (-1, 1):
        shoulder = (cx + side * 128, 668)
        elbow = (cx + side * 196, 540)
        hand = (cx + side * 168, 372)
        d.line([s(shoulder[0]), s(shoulder[1]), s(elbow[0]), s(elbow[1])],
               fill=TEAL_D, width=s(44))
        d.line([s(elbow[0]), s(elbow[1]), s(hand[0]), s(hand[1])],
               fill=TEAL_D, width=s(40))
        d.ellipse(box(elbow[0] - 27, elbow[1] - 27, elbow[0] + 27, elbow[1] + 27),
                  fill=TEAL, outline=INK, width=s(5))
        # mitten hand gripping under the board
        d.ellipse(box(hand[0] - 34, hand[1] - 30, hand[0] + 34, hand[1] + 30),
                  fill=TEAL_L, outline=INK, width=s(5))
        for f in (-18, 0, 18):
            d.line([s(hand[0] + f), s(hand[1] - 26), s(hand[0] + f), s(hand[1] - 4)],
                   fill=INK, width=s(4))
    # little legs and boots on the counter
    for side in (-1, 1):
        d.rounded_rectangle(box(cx + side * 78 - 26, 772, cx + side * 78 + 26, 824),
                            radius=s(16), fill=TEAL_D, outline=INK, width=s(5))
        d.rounded_rectangle(box(cx + side * 78 - 44, 812, cx + side * 78 + 48, 850),
                            radius=s(16), fill=(206, 112, 78), outline=INK, width=s(5))
    # body
    d.rounded_rectangle(box(cx - 148, 612, cx + 148, 806), radius=s(58), fill=TEAL,
                        outline=INK, width=s(6))
    d.rounded_rectangle(box(cx - 148, 612, cx - 92, 806), radius=s(50), fill=TEAL_L)
    # apron, dusted white, with pocket and a wheat stitch
    d.polygon([(s(cx - 104), s(640)), (s(cx + 104), s(640)), (s(cx + 122), s(798)),
               (s(cx - 122), s(798))], fill=APRON, outline=INK, width=s(5))
    d.line([s(cx - 104), s(640), s(cx - 60), s(596)], fill=APRON, width=s(18))
    d.line([s(cx + 104), s(640), s(cx + 60), s(596)], fill=APRON, width=s(18))
    d.rounded_rectangle(box(cx - 56, 726, cx + 56, 788), radius=s(12),
                        outline=(214, 180, 140), width=s(5))
    d.line([s(cx), s(742), s(cx), s(776)], fill=(214, 164, 84), width=s(5))
    for dy in (0, 12, 24):
        d.line([s(cx), s(776 - dy), s(cx - 15), s(762 - dy)], fill=(214, 164, 84), width=s(5))
        d.line([s(cx), s(776 - dy), s(cx + 15), s(762 - dy)], fill=(214, 164, 84), width=s(5))
    for px, py, r in ((cx - 70, 690, 34), (cx + 76, 668, 28), (cx + 30, 716, 24),
                      (cx - 30, 778, 26)):
        img.paste(Image.alpha_composite(
            img.convert("RGBA"), flour_splat(d, px, py, r, 225)).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    # head: dome with ear knobs and a wheat antenna
    for side in (-1, 1):
        d.ellipse(box(cx + side * 138 - 26, 516, cx + side * 138 + 26, 568),
                  fill=AMBER, outline=INK, width=s(5))
    d.rounded_rectangle(box(cx - 140, 428, cx + 140, 640), radius=s(72), fill=TEAL,
                        outline=INK, width=s(6))
    d.rounded_rectangle(box(cx - 140, 428, cx - 88, 640), radius=s(64), fill=TEAL_L)
    # a small tilted chef hat, already losing its own fight with the flour
    hat = Image.new("RGBA", (s(240), s(190)), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hat)
    for hx, hy, hr in ((70, 78, 44), (120, 58, 52), (170, 78, 44), (120, 92, 50)):
        hd.ellipse(box(hx - hr, hy - hr * 0.8, hx + hr, hy + hr * 0.8),
                   fill=FLOUR, outline=INK, width=s(5))
    hd.rounded_rectangle(box(52, 108, 188, 152), radius=s(14), fill=(244, 238, 226),
                         outline=INK, width=s(5))
    hat = hat.rotate(14, resample=Image.BICUBIC, expand=True)
    img.paste(hat, (s(cx - 196), s(330)), hat)
    d = ImageDraw.Draw(img)
    # face screen
    d.rounded_rectangle(box(cx - 108, 468, cx + 108, 606), radius=s(54),
                        fill=(52, 62, 72), outline=INK, width=s(5))
    # ONE glowing eye, squinting with pride: happy arc over a warm glow
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse(box(cx - 62, 492, cx + 62, 566), fill=AMBER + (70,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    # the squint itself: one thick happy arc, bright core under its centre
    d.arc(box(cx - 58, 492, cx + 58, 584), start=198, end=342, fill=AMBER, width=s(21))
    d.ellipse(box(cx - 16, 522, cx + 16, 554), fill=(255, 240, 198))
    sparkle(d, cx + 44, 508, 13, (255, 236, 190))
    # proud little smile + rosy cheeks
    d.arc(box(cx - 34, 548, cx + 34, 596), start=25, end=155, fill=FLOUR, width=s(9))
    for side in (-1, 1):
        d.ellipse(box(cx + side * 78 - 20, 552, cx + side * 78 + 20, 580),
                  fill=(255, 150, 140))
    # flour dusted across the face and dome: it lost that fight
    for px, py, r in ((cx - 96, 452, 30), (cx + 88, 466, 26), (cx - 84, 596, 22),
                      (cx + 98, 600, 20), (cx - 20, 440, 24)):
        img.paste(Image.alpha_composite(
            img.convert("RGBA"), flour_splat(d, px, py, r, 230)).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    # flour puffs and sparkles around the triumph
    for px, py, r in ((250, 420, 34), (786, 436, 30), (330, 372, 22), (706, 366, 20)):
        img.paste(Image.alpha_composite(
            img.convert("RGBA"), flour_splat(d, px, py, r, 200)).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    for px, py, r in ((196, 520, 26), (838, 540, 30), (262, 640, 20), (776, 652, 22),
                      (160, 380, 20), (876, 372, 24)):
        sparkle(d, px, py, r, (255, 196, 84))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    background(img)
    counter(img)
    robot(img)
    loaf(img)
    img = img.resize((1024, 1024), Image.LANCZOS)
    assert img.size == (1024, 1024)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as fh:
        img.save(fh, format="PNG", optimize=True)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
