# scenes.py - layered flat editorial illustrations for
# the 13 drawn stories of Saturday 5 December 2026.
# Each scene is drawn at 3x by page.py and downscaled,
# so fine lattice, window and figure detail stays
# crisp. Skies are posterized into bands to keep the
# PNG compact. All compositions are original.
import render as R


class Box:
    def __init__(self, box):
        self.x0, self.y0, self.x1, self.y1 = box
        self.w = self.x1 - self.x0
        self.h = self.y1 - self.y0

    def x(self, f):
        return self.x0 + f * self.w

    def y(self, f):
        return self.y0 + f * self.h

    def rect(self, d, fx0, fy0, fx1, fy1, fill):
        d.rectangle([self.x(fx0), self.y(fy0),
                     self.x(fx1), self.y(fy1)], fill=fill)

    def circ(self, d, fx, fy, fr, fill):
        cx, cy = self.x(fx), self.y(fy)
        r = fr * self.w
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  fill=fill)

    def poly(self, d, pts, fill):
        d.polygon([(self.x(fx), self.y(fy))
                   for fx, fy in pts], fill=fill)

    def line(self, d, fx0, fy0, fx1, fy1, fill, width=2):
        d.line([self.x(fx0), self.y(fy0), self.x(fx1),
                self.y(fy1)], fill=fill, width=width)


def sky(d, box, top, bottom, steps=10):
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / max(steps - 1, 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t)
                    for c in range(3))
        d.rectangle([x0, y0 + (y1 - y0) * i / steps, x1,
                     y0 + (y1 - y0) * (i + 1) / steps + 1],
                    fill=col)


def person(b, d, fx, fy, hgt, coat, skin=(96, 70, 52)):
    r = hgt * 0.16
    b.circ(d, fx, fy, r, skin)
    b.poly(d, [(fx - hgt * 0.20, fy + hgt),
               (fx - hgt * 0.13, fy + r),
               (fx + hgt * 0.13, fy + r),
               (fx + hgt * 0.20, fy + hgt)], coat)


def smoke(b, d, fx, fy, scale=1.0):
    for dx, dy, r, col in (
            (0.0, 0.0, 0.05, (105, 102, 100)),
            (0.04, -0.09, 0.07, (130, 128, 125)),
            (0.09, -0.20, 0.09, (155, 153, 150)),
            (0.15, -0.32, 0.11, (175, 173, 170))):
        b.circ(d, fx + dx * scale, fy + dy * scale,
               r * scale, col)


def lattice(b, d, fx, fy0, fy1, half, col, width=2):
    b.line(d, fx - half, fy1, fx, fy0, col, width=width)
    b.line(d, fx + half, fy1, fx, fy0, col, width=width)
    steps = 4
    for i in range(steps + 1):
        t = i / steps
        yy = fy0 + (fy1 - fy0) * t
        ww = half * t
        b.line(d, fx - ww, yy, fx + ww, yy, col,
               width=max(1, width - 1))
        if i < steps:
            t2 = (i + 1) / steps
            yy2 = fy0 + (fy1 - fy0) * t2
            ww2 = half * t2
            b.line(d, fx - ww, yy, fx + ww2, yy2, col,
                   width=max(1, width - 1))
            b.line(d, fx + ww, yy, fx - ww2, yy2, col,
                   width=max(1, width - 1))


def fence(b, d, fy0, fy1, col=(52, 54, 60)):
    x = 0.02
    while x < 0.99:
        b.line(d, x, fy0, x, fy1, col, width=2)
        x += 0.045
    b.line(d, 0.0, fy0 + (fy1 - fy0) * 0.3, 1.0,
           fy0 + (fy1 - fy0) * 0.3, col, width=2)
    b.line(d, 0.0, fy0 + (fy1 - fy0) * 0.7, 1.0,
           fy0 + (fy1 - fy0) * 0.7, col, width=2)


def flag(b, d, fx, fy, wdt, col, pole=(40, 40, 46)):
    b.line(d, fx, fy, fx, fy + 0.62, pole, width=3)
    b.poly(d, [(fx, fy), (fx + wdt, fy + 0.05),
               (fx + wdt * 0.92, fy + 0.13),
               (fx, fy + 0.17)], col)


def waves(b, d, fy, col=(190, 215, 232)):
    for fx in (0.05, 0.28, 0.52, 0.75):
        b.line(d, fx, fy, fx + 0.14, fy, col, width=2)
        b.line(d, fx + 0.06, fy + 0.09, fx + 0.19,
               fy + 0.09, col, width=2)


def s_ukraine(d, box):
    b = Box(box)
    sky(d, box, (24, 32, 64), (86, 104, 142))
    for fx, fy in ((0.12, 0.12), (0.38, 0.07),
                   (0.66, 0.14), (0.88, 0.08)):
        b.circ(d, fx, fy, 0.012, (235, 235, 225))
    R.skyline(d, (b.x(0), b.y(0.30), b.x(1), b.y(0.86)),
              (38, 44, 66), seed=11, lit=(240, 210, 120),
              base_frac=0.45)
    b.circ(d, 0.22, 0.38, 0.055, (245, 150, 60))
    b.circ(d, 0.22, 0.38, 0.032, (250, 205, 110))
    smoke(b, d, 0.23, 0.34, scale=0.38)
    for fx, fy in ((0.58, 0.16), (0.74, 0.10),
                   (0.86, 0.20)):
        b.poly(d, [(fx - 0.05, fy), (fx, fy - 0.03),
                   (fx + 0.05, fy), (fx, fy + 0.02)],
               (18, 20, 28))
    lattice(b, d, 0.90, 0.16, 0.98, 0.075,
            (16, 18, 26), width=3)
    b.line(d, 0.80, 0.30, 1.0, 0.30, (16, 18, 26),
           width=3)
    # Kaniv dam wall and Dnipro river, foreground
    b.poly(d, [(0.08, 0.86), (0.20, 0.66), (0.62, 0.66),
               (0.74, 0.86)], (96, 102, 112))
    for fx in (0.26, 0.38, 0.50):
        b.rect(d, fx, 0.70, fx + 0.07, 0.86, (150, 172, 196))
    b.line(d, 0.14, 0.665, 0.68, 0.665, (30, 32, 40), width=3)
    b.rect(d, 0.0, 0.86, 1.0, 1.0, (52, 88, 122))
    waves(b, d, 0.92, col=(170, 200, 224))
    for i in range(5):
        tt = i / 4
        b.circ(d, 0.78 - 0.30 * tt, 0.30 + 0.10 * tt, 0.008,
               (245, 205, 100))


def s_reko(d, box):
    b = Box(box)
    sky(d, box, (238, 198, 142), (250, 232, 196))
    b.poly(d, [(0, 0.72), (0.22, 0.30), (0.42, 0.72)],
           (188, 148, 98))
    b.poly(d, [(0.30, 0.72), (0.58, 0.18), (0.86, 0.72)],
           (166, 124, 78))
    b.poly(d, [(0.66, 0.72), (0.88, 0.38), (1.0, 0.72)],
           (145, 106, 66))
    b.rect(d, 0.0, 0.72, 1.0, 1.0, (214, 182, 132))
    for fx in (0.05, 0.16, 0.78, 0.88):
        b.poly(d, [(fx, 0.84), (fx + 0.04, 0.75),
                   (fx + 0.08, 0.84)], (232, 224, 200))
    b.rect(d, 0.28, 0.78, 0.40, 0.88, (220, 205, 175))
    lattice(b, d, 0.55, 0.30, 0.94, 0.09,
            (52, 48, 44), width=3)
    b.circ(d, 0.55, 0.33, 0.035, (178, 34, 34))
    b.circ(d, 0.55, 0.33, 0.018, (250, 240, 220))
    b.rect(d, 0.66, 0.80, 0.80, 0.89, (70, 66, 60))
    b.rect(d, 0.80, 0.83, 0.86, 0.89, (85, 80, 72))
    b.circ(d, 0.70, 0.905, 0.018, (30, 28, 26))
    b.circ(d, 0.82, 0.905, 0.018, (30, 28, 26))
    lattice(b, d, 0.36, 0.52, 0.92, 0.045, (70, 64, 58), width=2)
    for fx in (0.08, 0.20, 0.86):
        b.poly(d, [(fx, 0.94), (fx + 0.05, 0.86), (fx + 0.10, 0.94)],
               (120, 92, 58))
    b.poly(d, [(0.44, 1.0), (0.52, 0.90), (0.60, 0.90), (0.72, 1.0)],
           (196, 168, 124))
    smoke(b, d, 0.20, 0.62, scale=0.45)


def s_forthood(d, box):
    b = Box(box)
    sky(d, box, (64, 78, 110), (196, 150, 110))
    b.rect(d, 0.06, 0.42, 0.58, 0.86, (112, 108, 100))
    b.poly(d, [(0.04, 0.42), (0.32, 0.30), (0.60, 0.42)],
           (84, 80, 74))
    for fx in (0.13, 0.24, 0.35, 0.46):
        b.rect(d, fx, 0.52, fx + 0.06, 0.66,
               (52, 56, 66))
    b.rect(d, 0.27, 0.68, 0.37, 0.86, (52, 56, 66))
    flag(b, d, 0.68, 0.08, 0.17, (178, 34, 34))
    b.rect(d, 0.68, 0.08, 0.745, 0.135, (36, 52, 110))
    for fy in (0.115, 0.14, 0.165):
        b.line(d, 0.68, fy, 0.845, fy + 0.012, (245, 240, 230), width=2)
    fence(b, d, 0.62, 0.98)
    person(b, d, 0.30, 0.80, 0.17, (40, 44, 52))
    person(b, d, 0.38, 0.80, 0.17, (40, 44, 52))
    b.rect(d, 0.62, 0.84, 0.72, 0.98, (84, 80, 74))
    b.rect(d, 0.0, 0.98, 1.0, 1.0, (70, 66, 58))


def s_gambia(d, box):
    b = Box(box)
    sky(d, box, (248, 222, 168), (252, 242, 210))
    b.rect(d, 0.0, 0.80, 1.0, 1.0, (205, 182, 138))
    cols = [(198, 60, 50), (40, 80, 160), (240, 200, 60),
            (60, 140, 80), (150, 90, 160), (230, 130, 40),
            (90, 90, 90)]
    for i, col in enumerate(cols):
        fx = 0.06 + i * 0.125
        b.rect(d, fx, 0.44, fx + 0.10, 0.80,
               (150, 155, 162))
        b.rect(d, fx, 0.44, fx + 0.10, 0.53, col)
        b.rect(d, fx + 0.035, 0.46, fx + 0.065, 0.50,
               (25, 25, 30))
    b.circ(d, 0.50, 0.24, 0.022, (178, 34, 34))
    person(b, d, 0.50, 0.30, 0.34, (30, 60, 110))
    person(b, d, 0.13, 0.52, 0.30, (150, 60, 40))
    person(b, d, 0.88, 0.52, 0.30, (60, 120, 70))
    person(b, d, 0.24, 0.56, 0.26, (90, 60, 140))
    person(b, d, 0.76, 0.56, 0.26, (200, 120, 40))
    b.poly(d, [(0.30, 0.94), (0.70, 0.94), (0.64, 0.86),
               (0.36, 0.86)], (120, 110, 95))
    for fx in (0.40, 0.47, 0.54, 0.60):
        b.circ(d, fx, 0.885, 0.014, (178, 34, 34))


def s_gaza(d, box):
    b = Box(box)
    sky(d, box, (104, 124, 146), (176, 192, 204))
    for fx in (0.10, 0.28, 0.46, 0.64, 0.82, 0.94):
        b.line(d, fx, 0.05, fx - 0.03, 0.26,
               (215, 228, 242), width=2)
        b.line(d, fx + 0.04, 0.14, fx + 0.01, 0.32,
               (215, 228, 242), width=2)
    for row, (fy, th) in enumerate(((0.62, 0.30),
                                    (0.78, 0.24))):
        for i, fx in enumerate((0.04, 0.27, 0.50, 0.73)):
            col = (238, 232, 216) if (i + row) % 2 == 0 \
                else (206, 178, 136)
            b.poly(d, [(fx, fy), (fx + 0.10, fy - th),
                       (fx + 0.20, fy)], col)
            b.poly(d, [(fx + 0.085, fy),
                       (fx + 0.10, fy - th * 0.55),
                       (fx + 0.115, fy)], (90, 78, 60))
    b.rect(d, 0.0, 0.78, 1.0, 1.0, (84, 124, 156))
    waves(b, d, 0.84)
    waves(b, d, 0.93, col=(160, 190, 214))


def s_houthi(d, box):
    b = Box(box)
    sky(d, box, (26, 34, 66), (84, 100, 138))
    R.skyline(d, (b.x(0), b.y(0.38), b.x(1), b.y(0.92)),
              (24, 27, 44), seed=7, lit=(242, 212, 122),
              base_frac=0.5)
    for i in range(9):
        t = i / 8
        fx = 0.06 + 0.46 * t
        fy = 0.78 - 0.62 * t + 0.10 * t * t
        b.circ(d, fx, fy, 0.010, (245, 205, 100))
    b.circ(d, 0.56, 0.20, 0.055, (245, 160, 60))
    b.circ(d, 0.56, 0.20, 0.030, (252, 224, 150))
    for ang in ((0.48, 0.12), (0.64, 0.12), (0.47, 0.28),
                (0.65, 0.28)):
        b.line(d, 0.56, 0.20, ang[0], ang[1],
               (245, 180, 90), width=2)
    b.line(d, 0.88, 0.82, 0.60, 0.26, (205, 224, 244),
           width=3)
    b.rect(d, 0.0, 0.92, 1.0, 1.0, (18, 20, 34))


def s_tankers(d, box):
    b = Box(box)
    sky(d, box, (248, 198, 148), (250, 230, 198))
    b.rect(d, 0.0, 0.60, 1.0, 1.0, (66, 112, 148))
    waves(b, d, 0.78)
    waves(b, d, 0.90, col=(160, 195, 220))
    for fx0, fire in ((0.06, False), (0.52, True)):
        b.poly(d, [(fx0, 0.62), (fx0 + 0.05, 0.52),
                   (fx0 + 0.36, 0.52), (fx0 + 0.41, 0.62)],
               (56, 58, 68))
        for fx in (fx0 + 0.09, fx0 + 0.19, fx0 + 0.29):
            b.circ(d, fx, 0.505, 0.028, (196, 92, 52))
        b.rect(d, fx0 + 0.33, 0.38, fx0 + 0.39, 0.52,
               (236, 233, 224))
        if fire:
            b.poly(d, [(fx0 + 0.14, 0.50),
                       (fx0 + 0.19, 0.34),
                       (fx0 + 0.24, 0.50)],
                   (242, 122, 42))
            b.poly(d, [(fx0 + 0.17, 0.50),
                       (fx0 + 0.20, 0.40),
                       (fx0 + 0.23, 0.50)],
                   (248, 186, 64))
            smoke(b, d, fx0 + 0.20, 0.30, scale=0.7)


def s_doha(d, box):
    b = Box(box)
    sky(d, box, (242, 204, 152), (250, 232, 198))
    R.skyline(d, (b.x(0), b.y(0.22), b.x(1), b.y(0.88)),
              (118, 106, 90), seed=5, lit=(250, 238, 200),
              base_frac=0.55)
    b.rect(d, 0.30, 0.58, 0.70, 0.88, (236, 230, 214))
    b.poly(d, [(0.27, 0.58), (0.50, 0.44), (0.73, 0.58)],
           (120, 96, 70))
    b.rect(d, 0.36, 0.64, 0.64, 0.72, (178, 34, 34))
    for fx in (0.38, 0.47, 0.56):
        b.rect(d, fx, 0.76, fx + 0.05, 0.88,
               (90, 100, 116))
    for fx, col in ((0.16, (40, 50, 80)), (0.24, (120, 40, 50)),
                    (0.78, (40, 50, 80)), (0.86, (60, 90, 60))):
        person(b, d, fx, 0.74, 0.15, col)
    b.rect(d, 0.0, 0.88, 1.0, 1.0, (88, 128, 150))
    waves(b, d, 0.93, col=(190, 215, 232))


def s_convoy(d, box):
    b = Box(box)
    sky(d, box, (250, 226, 176), (252, 242, 210))
    b.rect(d, 0.40, 0.22, 0.60, 0.66, (236, 228, 210))
    b.poly(d, [(0.36, 0.22), (0.50, 0.08), (0.64, 0.22)],
           (160, 90, 60))
    b.poly(d, [(0.47, 0.66), (0.47, 0.40), (0.50, 0.34),
               (0.53, 0.40), (0.53, 0.66)], (90, 70, 55))
    b.line(d, 0.50, 0.02, 0.50, 0.09, (90, 70, 55), width=3)
    b.line(d, 0.475, 0.045, 0.525, 0.045, (90, 70, 55), width=3)
    b.rect(d, 0.0, 0.78, 1.0, 1.0, (196, 172, 128))
    for fx0 in (0.06, 0.30, 0.66):
        b.rect(d, fx0, 0.70, fx0 + 0.20, 0.80,
               (70, 74, 84))
        b.rect(d, fx0 + 0.04, 0.64, fx0 + 0.15, 0.70,
               (92, 98, 110))
        b.circ(d, fx0 + 0.05, 0.815, 0.018, (30, 28, 26))
        b.circ(d, fx0 + 0.15, 0.815, 0.018, (30, 28, 26))
    for fx, fy in ((0.24, 0.52), (0.30, 0.44),
                   (0.60, 0.50)):
        b.circ(d, fx, fy, 0.014, (80, 72, 64))
    for i, fx in enumerate((0.08, 0.18, 0.84, 0.92)):
        col = [(200, 60, 50), (240, 240, 235),
               (240, 240, 235), (200, 60, 50)][i]
        person(b, d, fx, 0.80, 0.17, col)


def s_village(d, box):
    b = Box(box)
    sky(d, box, (240, 204, 158), (250, 234, 204))
    b.poly(d, [(0, 0.78), (0.28, 0.38), (0.52, 0.78)],
           (126, 152, 98))
    b.poly(d, [(0.46, 0.78), (0.74, 0.42), (1.0, 0.78)],
           (104, 136, 86))
    b.rect(d, 0.0, 0.78, 1.0, 1.0, (172, 148, 108))
    for i, fx in enumerate((0.10, 0.32, 0.54, 0.74)):
        b.rect(d, fx, 0.70, fx + 0.13, 0.86,
               (218, 198, 162))
        b.poly(d, [(fx - 0.02, 0.70), (fx + 0.065, 0.58),
                   (fx + 0.15, 0.70)], (150, 95, 60))
        if i in (1, 3):
            b.poly(d, [(fx + 0.03, 0.70),
                       (fx + 0.065, 0.52),
                       (fx + 0.10, 0.70)], (242, 122, 42))
            smoke(b, d, fx + 0.07, 0.48, scale=0.6)


def s_f1(d, box):
    b = Box(box)
    sky(d, box, (52, 62, 110), (220, 160, 110))
    b.circ(d, 0.14, 0.24, 0.05, (248, 210, 140))
    for fx in (0.30, 0.62, 0.90):
        b.line(d, fx, 0.62, fx, 0.20, (30, 32, 40),
               width=3)
        b.circ(d, fx, 0.18, 0.02, (252, 244, 200))
    b.rect(d, 0.0, 0.62, 1.0, 0.74, (96, 100, 112))
    for fx in (0.08, 0.22, 0.40, 0.56, 0.72, 0.86):
        b.circ(d, fx, 0.67, 0.012, (230, 220, 200))
    b.rect(d, 0.0, 0.74, 1.0, 1.0, (58, 58, 64))
    b.line(d, 0.0, 0.86, 1.0, 0.86, (245, 245, 240),
           width=3)
    b.poly(d, [(0.18, 0.84), (0.30, 0.78), (0.52, 0.76),
               (0.72, 0.78), (0.84, 0.84)], (30, 60, 140))
    b.poly(d, [(0.44, 0.76), (0.50, 0.70), (0.58, 0.76)],
           (22, 44, 104))
    b.rect(d, 0.80, 0.70, 0.84, 0.80, (22, 44, 104))
    b.rect(d, 0.76, 0.69, 0.87, 0.72, (22, 44, 104))
    b.circ(d, 0.28, 0.86, 0.038, (20, 20, 24))
    b.circ(d, 0.28, 0.86, 0.018, (120, 124, 132))
    b.circ(d, 0.74, 0.86, 0.042, (20, 20, 24))
    b.circ(d, 0.74, 0.86, 0.020, (120, 124, 132))
    b.circ(d, 0.51, 0.735, 0.016, (240, 200, 60))


def s_football(d, box):
    b = Box(box)
    sky(d, box, (46, 70, 52), (92, 138, 84))
    b.rect(d, 0.0, 0.10, 1.0, 0.42, (64, 70, 84))
    nxt = R.rng(9)
    for _ in range(90):
        fx = 0.02 + nxt() * 0.96
        fy = 0.13 + nxt() * 0.26
        col = [(240, 240, 235), (200, 60, 50),
               (60, 90, 180), (240, 200, 90)][
                   int(nxt() * 4) % 4]
        b.circ(d, fx, fy, 0.008, col)
    b.rect(d, 0.0, 0.42, 1.0, 1.0, (66, 128, 66))
    b.line(d, 0.0, 0.70, 1.0, 0.70, (245, 245, 240),
           width=3)
    d.ellipse([b.x(0.43), b.y(0.60), b.x(0.57),
               b.y(0.80)], outline=(245, 245, 240), width=2)
    for fx, col in ((0.26, (30, 70, 170)),
                    (0.44, (200, 40, 40)),
                    (0.62, (30, 70, 170)),
                    (0.78, (200, 40, 40))):
        person(b, d, fx, 0.62, 0.26, col)
    b.circ(d, 0.36, 0.88, 0.028, (250, 250, 250))
    b.circ(d, 0.36, 0.88, 0.012, (40, 40, 44))


def s_cricket(d, box):
    b = Box(box)
    sky(d, box, (40, 54, 96), (140, 160, 190))
    for fx in (0.12, 0.88):
        b.line(d, fx, 0.60, fx, 0.14, (30, 32, 40),
               width=3)
        b.circ(d, fx, 0.12, 0.022, (252, 244, 200))
    b.rect(d, 0.0, 0.60, 1.0, 1.0, (70, 132, 72))
    b.poly(d, [(0.42, 1.0), (0.47, 0.62), (0.53, 0.62),
               (0.58, 1.0)], (222, 204, 160))
    for fx in (0.485, 0.50, 0.515):
        b.line(d, fx, 0.70, fx, 0.80, (240, 220, 150),
               width=3)
    person(b, d, 0.40, 0.66, 0.30, (240, 120, 170))
    b.line(d, 0.42, 0.72, 0.50, 0.58, (150, 110, 70),
           width=4)
    b.circ(d, 0.60, 0.64, 0.016, (250, 250, 250))
    person(b, d, 0.68, 0.66, 0.28, (70, 70, 80))


SCENES = {
    "ukraine": s_ukraine,
    "reko": s_reko,
    "forthood": s_forthood,
    "gambia": s_gambia,
    "gaza": s_gaza,
    "houthi": s_houthi,
    "tankers": s_tankers,
    "doha": s_doha,
    "convoy": s_convoy,
    "village": s_village,
    "f1": s_f1,
    "football": s_football,
    "cricket": s_cricket,
}
