# scenes.py — flat editorial illustrations for the 15 drawn
# stories of Saturday 5 December 2026. Each scene draws into
# a box with fraction coordinates; skies are posterized into
# bands so the PNG stays compact.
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
        d.rectangle([self.x(fx0), self.y(fy0), self.x(fx1),
                     self.y(fy1)], fill=fill)

    def circ(self, d, fx, fy, fr, fill):
        cx, cy, r = self.x(fx), self.y(fy), fr * self.w
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)

    def poly(self, d, pts, fill):
        d.polygon([(self.x(fx), self.y(fy)) for fx, fy in pts],
                  fill=fill)

    def line(self, d, fx0, fy0, fx1, fy1, fill, width=2):
        d.line([self.x(fx0), self.y(fy0), self.x(fx1),
                self.y(fy1)], fill=fill, width=width)


def sky(d, box, top, bottom, steps=14):
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / max(steps - 1, 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t)
                    for c in range(3))
        d.rectangle([x0, y0 + (y1 - y0) * i / steps, x1,
                     y0 + (y1 - y0) * (i + 1) / steps + 1],
                    fill=col)


def s_ballot(d, box):
    b = Box(box)
    sky(d, box, (250, 225, 170), (252, 244, 214))
    b.rect(d, 0.34, 0.30, 0.66, 0.92, (120, 130, 140))
    b.rect(d, 0.34, 0.30, 0.66, 0.40, (90, 100, 110))
    b.rect(d, 0.46, 0.33, 0.54, 0.37, (25, 25, 30))
    b.circ(d, 0.50, 0.20, 0.055, (178, 34, 34))
    b.line(d, 0.50, 0.26, 0.50, 0.31, (178, 34, 34), width=3)
    for fx, col in ((0.16, (30, 60, 110)), (0.78, (150, 60, 40))):
        b.circ(d, fx, 0.42, 0.055, (60, 45, 35))
        b.rect(d, fx - 0.05, 0.48, fx + 0.05, 0.92, col)
    b.rect(d, 0.0, 0.92, 1.0, 1.0, (200, 180, 140))


def s_dam(d, box):
    b = Box(box)
    sky(d, box, (40, 55, 95), (120, 140, 175))
    b.poly(d, [(0.05, 0.45), (0.95, 0.45), (0.85, 0.78),
               (0.15, 0.78)], (105, 110, 120))
    b.rect(d, 0.0, 0.78, 1.0, 1.0, (70, 110, 150))
    for fx in (0.25, 0.45, 0.65):
        b.rect(d, fx, 0.52, fx + 0.08, 0.78, (140, 165, 190))
    for fx in (0.12, 0.86):
        b.line(d, fx, 0.78, fx, 0.18, (30, 32, 40), width=3)
        b.line(d, fx - 0.06, 0.26, fx + 0.06, 0.26,
               (30, 32, 40), width=2)
    b.line(d, 0.70, 0.05, 0.40, 0.42, (240, 200, 90), width=3)
    b.circ(d, 0.38, 0.44, 0.05, (240, 140, 60))


def s_mine(d, box):
    b = Box(box)
    sky(d, box, (240, 205, 150), (250, 235, 200))
    b.poly(d, [(0, 0.75), (0.25, 0.30), (0.45, 0.75)],
           (170, 130, 85))
    b.poly(d, [(0.35, 0.75), (0.65, 0.22), (0.95, 0.75)],
           (150, 110, 70))
    b.line(d, 0.44, 0.92, 0.52, 0.38, (60, 55, 50), width=4)
    b.line(d, 0.62, 0.92, 0.52, 0.38, (60, 55, 50), width=4)
    b.line(d, 0.44, 0.92, 0.62, 0.92, (60, 55, 50), width=4)
    b.circ(d, 0.52, 0.42, 0.045, (178, 34, 34))
    b.rect(d, 0.08, 0.80, 0.30, 0.92, (215, 200, 170))
    b.rect(d, 0.72, 0.80, 0.92, 0.92, (215, 200, 170))
    b.circ(d, 0.78, 0.55, 0.07, (120, 118, 115))
    b.circ(d, 0.84, 0.42, 0.09, (150, 148, 145))


def s_prison(d, box):
    b = Box(box)
    sky(d, box, (70, 84, 110), (150, 160, 175))
    b.rect(d, 0.08, 0.20, 0.92, 0.92, (105, 110, 120))
    b.rect(d, 0.08, 0.20, 0.92, 0.30, (80, 85, 95))
    for i in range(6):
        fx = 0.16 + i * 0.13
        b.rect(d, fx, 0.38, fx + 0.05, 0.84, (30, 32, 38))
    b.rect(d, 0.10, 0.56, 0.90, 0.62, (30, 32, 38))
    b.circ(d, 0.50, 0.47, 0.05, (40, 38, 40))


def s_missile(d, box):
    b = Box(box)
    sky(d, box, (30, 38, 70), (90, 105, 140))
    R.skyline(d, box, (25, 28, 45), seed=7, lit=(240, 210, 120))
    # missile arc and interception burst
    b.line(d, 0.08, 0.75, 0.55, 0.22, (240, 200, 90), width=3)
    b.circ(d, 0.58, 0.20, 0.06, (245, 160, 60))
    b.circ(d, 0.58, 0.20, 0.035, (250, 220, 140))
    b.line(d, 0.85, 0.80, 0.62, 0.26, (200, 220, 240), width=2)


def s_btc(d, box):
    b = Box(box)
    sky(d, box, (25, 28, 45), (55, 60, 85))
    pts = [(0.06, 0.22), (0.30, 0.30), (0.48, 0.48),
           (0.66, 0.55), (0.82, 0.78)]
    for i in range(len(pts) - 1):
        b.line(d, pts[i][0], pts[i][1], pts[i + 1][0],
               pts[i + 1][1], (240, 90, 70), width=4)
    b.poly(d, [(0.82, 0.78), (0.75, 0.70), (0.88, 0.68)],
           (240, 90, 70))
    b.circ(d, 0.24, 0.68, 0.14, (240, 190, 60))
    b.circ(d, 0.24, 0.68, 0.105, (215, 160, 40))
    b.rect(d, 0.0, 0.92, 1.0, 1.0, (35, 38, 55))


def s_ship(d, box):
    b = Box(box)
    sky(d, box, (250, 200, 150), (250, 230, 200))
    b.rect(d, 0.0, 0.62, 1.0, 1.0, (70, 115, 150))
    for fx in (0.08, 0.40, 0.72):
        b.line(d, fx, 0.80, fx + 0.18, 0.80, (180, 210, 230),
               width=2)
    # tanker hull and tanks
    b.poly(d, [(0.10, 0.62), (0.18, 0.52), (0.82, 0.52),
               (0.90, 0.62)], (60, 60, 70))
    for fx in (0.28, 0.44, 0.60):
        b.circ(d, fx, 0.50, 0.045, (200, 90, 50))
    b.rect(d, 0.76, 0.34, 0.86, 0.52, (235, 232, 222))
    # smoke from a hit
    b.circ(d, 0.44, 0.34, 0.06, (110, 108, 105))
    b.circ(d, 0.50, 0.24, 0.08, (140, 138, 135))


def s_plane(d, box):
    b = Box(box)
    sky(d, box, (150, 185, 220), (215, 232, 245))
    # jet silhouette
    b.poly(d, [(0.18, 0.55), (0.55, 0.42), (0.85, 0.50),
               (0.60, 0.58), (0.30, 0.62)], (70, 78, 90))
    b.poly(d, [(0.45, 0.48), (0.38, 0.68), (0.55, 0.60)],
           (55, 62, 75))
    b.poly(d, [(0.20, 0.53), (0.14, 0.40), (0.26, 0.50)],
           (55, 62, 75))
    # parachute
    b.poly(d, [(0.78, 0.18), (0.90, 0.18), (0.84, 0.26)],
           (240, 240, 235))
    b.line(d, 0.84, 0.26, 0.84, 0.34, (60, 60, 60), width=2)
    b.circ(d, 0.84, 0.37, 0.025, (60, 50, 40))
    b.rect(d, 0.0, 0.88, 1.0, 1.0, (90, 125, 155))


def s_tents(d, box):
    b = Box(box)
    sky(d, box, (110, 130, 150), (175, 190, 200))
    b.rect(d, 0.0, 0.68, 1.0, 1.0, (90, 130, 160))
    for fx in (0.05, 0.35, 0.65):
        b.line(d, fx, 0.80, fx + 0.22, 0.80, (180, 210, 230),
               width=2)
    for i, fx in enumerate((0.08, 0.30, 0.52, 0.74)):
        col = (235, 230, 215) if i % 2 == 0 else (200, 170, 130)
        b.poly(d, [(fx, 0.68), (fx + 0.10, 0.42),
                   (fx + 0.20, 0.68)], col)
    for fx in (0.15, 0.35, 0.55, 0.75, 0.90):
        b.line(d, fx, 0.08, fx - 0.03, 0.24, (210, 225, 240),
               width=2)


def s_tunnel(d, box):
    b = Box(box)
    sky(d, box, (70, 75, 85), (120, 125, 135))
    b.rect(d, 0.05, 0.15, 0.95, 0.95, (95, 98, 105))
    b.poly(d, [(0.25, 0.95), (0.25, 0.45), (0.50, 0.28),
               (0.75, 0.45), (0.75, 0.95)], (25, 25, 30))
    b.poly(d, [(0.38, 0.95), (0.46, 0.62), (0.54, 0.95)],
           (240, 120, 40))
    b.poly(d, [(0.50, 0.95), (0.58, 0.55), (0.66, 0.95)],
           (245, 180, 60))
    b.circ(d, 0.50, 0.40, 0.07, (150, 148, 145))
    b.circ(d, 0.58, 0.30, 0.09, (170, 168, 165))


def s_football(d, box):
    b = Box(box)
    sky(d, box, (60, 90, 60), (95, 140, 85))
    b.rect(d, 0.0, 0.55, 1.0, 1.0, (70, 130, 70))
    b.line(d, 0.0, 0.78, 1.0, 0.78, (245, 245, 240), width=3)
    for fx, col in ((0.30, (30, 70, 170)), (0.55, (200, 40, 40)),
                    (0.72, (30, 70, 170))):
        b.circ(d, fx, 0.60, 0.04, (60, 45, 35))
        b.rect(d, fx - 0.03, 0.65, fx + 0.03, 0.85, col)
    b.circ(d, 0.44, 0.88, 0.035, (250, 250, 250))


def s_doha(d, box):
    b = Box(box)
    sky(d, box, (240, 200, 150), (250, 230, 195))
    for fx, fh, col in ((0.10, 0.55, (150, 140, 130)),
                        (0.28, 0.30, (120, 125, 140)),
                        (0.48, 0.42, (165, 150, 130)),
                        (0.68, 0.25, (130, 120, 115)),
                        (0.85, 0.50, (150, 140, 130))):
        b.rect(d, fx, fh, fx + 0.10, 0.88, col)
    b.poly(d, [(0.42, 0.88), (0.50, 0.60), (0.58, 0.88)],
           (250, 248, 240))
    b.rect(d, 0.0, 0.88, 1.0, 1.0, (90, 130, 150))


def s_rally(d, box):
    b = Box(box)
    sky(d, box, (250, 225, 175), (252, 242, 210))
    b.rect(d, 0.38, 0.18, 0.62, 0.62, (235, 228, 210))
    b.poly(d, [(0.34, 0.18), (0.50, 0.06), (0.66, 0.18)],
           (160, 90, 60))
    b.poly(d, [(0.46, 0.62), (0.46, 0.38), (0.50, 0.32),
               (0.54, 0.38), (0.54, 0.62)], (90, 70, 55))
    for i, fx in enumerate((0.08, 0.20, 0.32, 0.62, 0.74, 0.86)):
        col = [(200, 60, 50), (40, 80, 160), (240, 200, 60)][i % 3]
        b.circ(d, fx, 0.74, 0.035, (60, 45, 35))
        b.rect(d, fx - 0.03, 0.78, fx + 0.03, 0.97, col)
    b.line(d, 0.80, 0.97, 0.80, 0.55, (60, 55, 50), width=3)
    b.rect(d, 0.80, 0.55, 0.94, 0.63, (240, 200, 60))


def s_village(d, box):
    b = Box(box)
    sky(d, box, (240, 205, 160), (250, 235, 205))
    b.poly(d, [(0, 0.80), (0.30, 0.35), (0.55, 0.80)],
           (120, 150, 95))
    b.poly(d, [(0.45, 0.80), (0.75, 0.40), (1.0, 0.80)],
           (100, 135, 85))
    for fx in (0.18, 0.38, 0.60, 0.78):
        b.rect(d, fx, 0.72, fx + 0.10, 0.88, (215, 195, 160))
        b.poly(d, [(fx - 0.02, 0.72), (fx + 0.05, 0.62),
                   (fx + 0.12, 0.72)], (150, 95, 60))
    b.circ(d, 0.68, 0.48, 0.06, (130, 128, 125))
    b.rect(d, 0.0, 0.88, 1.0, 1.0, (160, 140, 105))


SCENES = {
    "ballot": s_ballot,
    "dam": s_dam,
    "mine": s_mine,
    "prison": s_prison,
    "missile": s_missile,
    "btc": s_btc,
    "ship": s_ship,
    "plane": s_plane,
    "tents": s_tents,
    "tunnel": s_tunnel,
    "football": s_football,
    "doha": s_doha,
    "rally": s_rally,
    "village": s_village,
}
