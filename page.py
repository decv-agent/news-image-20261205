# page.py - Saturday 5 December 2026 broadsheet,
# final edition. Giant date masthead, 7-stat rail with
# story-number superscripts, dotted UTC outcome
# timeline, 3 heroes + 10 pictured mediums (13 drawn,
# scenes supersampled 3x), map with 13 pins, 20
# numbered briefs with a source column, DATE CHECK
# strip and certainty legend.
import render as R
import scenes
import stories as S
from PIL import Image, ImageDraw

W = H = 1024
M = 14
CW = W - 2 * M
SS = 3


def card(d, box, fill=R.CARD, outline=R.LINE):
    d.rounded_rectangle(box, radius=6, fill=fill,
                        outline=outline, width=1)


def masthead(d):
    d.rectangle([0, 0, W, 104], fill=R.NAVY)
    R.text(d, (M + 2, 7), "THE WORLD IN ONE DAY - "
           "EVERY STORY HAPPENED OR WAS FIRST REPORTED "
           "ON SAT 5 DEC 2026 - TIMES UTC", "sans", 10.5,
           fill=R.GOLD)
    R.text(d, (M, 22), "Saturday 5 December 2026",
           "serif", 56, fill=R.CREAM_TXT)
    R.text(d, (M + 2, 84), S.KICKER, "serif_it", 13.5,
           fill=(215, 222, 240))
    bx0 = W - M - 162
    d.rounded_rectangle([bx0, 24, W - M, 78], radius=6,
                        outline=R.GOLD, width=2)
    R.text(d, ((bx0 + W - M) / 2, 27), "33", "serif", 24,
           fill=R.CREAM_TXT, anchor="ma")
    R.text(d, ((bx0 + W - M) / 2, 58),
           "STORIES - 6 CONTINENTS", "sans", 8.5,
           fill=R.GOLD, anchor="ma")
    R.text(d, ((bx0 + W - M) / 2, 68),
           "13 DRAWN - ALL SOURCED", "sans", 8.5,
           fill=R.GOLD, anchor="ma")
    return 104


def stat_rail(d, y):
    d.rectangle([0, y, W, y + 54], fill=(252, 249, 240))
    R.text(d, (M + 2, y + 7), "SATURDAY IN", "sans", 10,
           fill=R.RED_DK)
    R.text(d, (M + 2, y + 21), "NUMBERS", "sans", 10,
           fill=R.RED_DK)
    x = M + 66
    cell = (CW - 66) / len(S.STATS)
    for big, small, n in S.STATS:
        R.text(d, (x + 4, y + 3), big, "serif", 27,
               fill=R.INK)
        bw = d.textlength(big, font=R.font("serif", 27))
        R.text(d, (x + 6 + bw, y + 4), str(n), "sans", 10,
               fill=R.RED)
        ly = y + 34
        for ln in small.split("\n"):
            R.text(d, (x + 5, ly), ln, "sans", 8,
                   fill=R.GREY)
            ly += 9.5
        x += cell
    y += 54
    d.line([0, y, W, y], fill=R.RED, width=2)
    return y


def timeline(d, y):
    d.rectangle([0, y, W, y + 40], fill=(16, 26, 52))
    R.text(d, (M + 2, y + 5), "THE DAY", "sans", 9,
           fill=(255, 220, 130))
    R.text(d, (M + 2, y + 16), "IN UTC", "sans", 9,
           fill=(255, 220, 130))
    ax0, ax1 = M + 62, W - M - 6
    ay = y + 20
    n = len(S.TIMELINE)
    for i, (tm, label) in enumerate(S.TIMELINE):
        cx = ax0 + (ax1 - ax0) * (i + 0.5) / n
        if i:
            px = ax0 + (ax1 - ax0) * (i - 0.5) / n
            for k in range(1, 6):
                dx = px + (cx - px) * k / 6
                d.ellipse([dx - 1.5, ay - 1.5, dx + 1.5,
                           ay + 1.5], fill=(120, 130, 160))
        col = R.RED if i % 2 == 0 else R.GOLD
        d.ellipse([cx - 4, ay - 4, cx + 4, ay + 4],
                  fill=col, outline=(255, 255, 255), width=1)
        R.text(d, (cx, y + 3), tm, "sans", 9,
               fill=(255, 220, 130), anchor="ma")
        lines = label.split("\n")
        for j, ln in enumerate(lines):
            R.text(d, (cx, y + 25 + j * 8), ln, "sans",
                   7.5, fill=(232, 238, 248), anchor="ma")
    return y + 40


def scene_image(scene_name, aw, ah):
    tmp = Image.new("RGB", (aw * SS, ah * SS), R.CARD)
    td = ImageDraw.Draw(tmp)
    scenes.SCENES[scene_name](td, (0, 0, aw * SS, ah * SS))
    return tmp.resize((aw, ah), Image.LANCZOS)


def story_card(d, box, s, hero=False):
    card(d, box)
    x0, y0, x1, y1 = box
    pad = 7 if hero else 6
    ix0, iy0, ix1 = x0 + pad, y0 + pad, x1 - pad
    art_h = 106 if hero else 54
    aw, ah = int(ix1 - ix0), int(art_h)
    d._image.paste(scene_image(s["scene"], aw, ah),
                   (int(ix0), int(iy0)))
    d.rectangle([ix0, iy0, ix1, iy0 + art_h],
                outline=(30, 30, 34), width=1)
    R.num_badge(d, ix0 + 4, iy0 + 4, s["n"],
                r=11 if hero else 9)
    if s.get("tag"):
        f = R.font("sans", 9.5 if hero else 8)
        tw = d.textlength(s["tag"], font=f) + 12
        th = 16 if hero else 14
        tx1 = ix1 - 4
        d.rounded_rectangle([tx1 - tw, iy0 + 4, tx1,
                             iy0 + 4 + th], radius=3,
                            fill=R.RED)
        R.text(d, (tx1 - tw / 2, iy0 + 4 + th / 2),
               s["tag"], "sans", 9.5 if hero else 8,
               fill=(255, 255, 255), anchor="mm")
    y = iy0 + art_h + 4
    col = R.REGION_COLORS[s["region"]]
    R.text(d, (ix0, y), s["place"], "sans",
           9.5 if hero else 8.5, fill=col)
    y += 13 if hero else 11
    hs = 21 if hero else 14.5
    lines = R.wrap(d, s["headline"], "serif", hs, ix1 - ix0)
    y = R.text_lines(d, ix0, y, lines, "serif", hs,
                     fill=R.INK, leading=hs + 2, max_lines=3)
    ds = 10.5 if hero else 8.8
    lines = R.wrap(d, s["dek"], "sans", ds, ix1 - ix0)
    y = R.text_lines(d, ix0, y + 1, lines, "sans", ds,
                     fill=R.GREY, leading=ds + 2.5,
                     max_lines=3)
    if hero and s.get("why"):
        y += 3
        d.rectangle([ix0, y, ix0 + 3, y + 25], fill=R.RED)
        lines = R.wrap(d, s["why"], "sans", 9.5,
                       ix1 - ix0 - 8)
        y = R.text_lines(d, ix0 + 7, y, lines, "sans", 9.5,
                         fill=R.INK, leading=12,
                         max_lines=2)
    fy = y1 - (17 if hero else 15)
    if s.get("src"):
        R.text(d, (ix0, fy), s.get("when", "5 Dec") +
               " - " + s["src"], "sans",
               8 if hero else 7.5, fill=R.GREY)
    if s.get("cert"):
        f = R.font("sans", 8 if hero else 7)
        tw = d.textlength(s["cert"], font=f) + 10
        R.chip(d, ix1 - tw, fy - 2, s["cert"],
               R.CERT_COLORS[s["cert"]],
               size=8 if hero else 7,
               h=14 if hero else 12)


def heroes(d, y, h):
    gap = 7
    w = (CW - 2 * gap) / 3
    for i, s in enumerate(S.HEROES):
        x = M + i * (w + gap)
        story_card(d, (x, y, x + w, y + h), s, hero=True)
    return y + h + 7


def mediums(d, y, h):
    gap = 6
    w = (CW - 4 * gap) / 5
    rh = (h - gap) / 2
    for i, s in enumerate(S.MEDIUMS):
        r, c = divmod(i, 5)
        x = M + c * (w + gap)
        yy = y + r * (rh + gap)
        story_card(d, (x, yy, x + w, yy + rh), s,
                   hero=False)
    return y + h + 7


CONTINENTS = [
    [(-168, 66), (-140, 70), (-110, 68), (-85, 69),
     (-75, 62), (-65, 50), (-70, 42), (-75, 35),
     (-80, 26), (-90, 20), (-105, 20), (-115, 30),
     (-125, 40), (-130, 55), (-155, 60)],
    [(-78, 8), (-70, 11), (-60, 8), (-50, 0), (-35, -8),
     (-40, -20), (-50, -30), (-58, -39), (-70, -52),
     (-74, -50), (-72, -38), (-70, -20), (-75, -10),
     (-80, 0)],
    [(-10, 36), (0, 46), (-5, 50), (5, 53), (10, 57),
     (18, 56), (24, 58), (30, 60), (28, 71), (45, 68),
     (60, 69), (80, 73), (110, 74), (140, 72),
     (170, 66), (178, 65), (160, 55), (142, 50),
     (135, 35), (122, 30), (110, 20), (100, 8),
     (97, 16), (88, 22), (80, 13), (72, 20), (61, 25),
     (50, 26), (44, 29), (36, 36), (28, 41), (15, 38),
     (0, 36)],
    [(-17, 15), (-10, 31), (10, 34), (32, 31), (43, 12),
     (51, 12), (40, -5), (40, -18), (32, -28),
     (18, -34), (12, -18), (9, -1), (-8, 4), (-13, 8)],
    [(113, -22), (114, -34), (124, -33), (137, -35),
     (147, -38), (150, -37), (153, -27), (146, -19),
     (142, -11), (136, -12), (132, -11), (126, -14),
     (122, -17)],
]

PIN_OFFSETS = {5: (-7, -4), 6: (-6, 5), 7: (8, -5),
               8: (3, 8), 11: (9, 6), 1: (6, -3),
               12: (-7, -5), 2: (5, 4)}


def world_map(d, box):
    card(d, box)
    x0, y0, x1, y1 = box
    pad = 7
    R.text(d, (x0 + pad, y0 + 4), "WHERE IT HAPPENED",
           "sans", 10, fill=R.RED_DK)
    R.text(d, (x1 - pad, y0 + 4), "pins 1-13", "sans", 8,
           fill=R.GREY, anchor="ra")
    mx0, my0, mx1, my1 = x0 + pad, y0 + 20, x1 - pad, y1 - 18
    d.rectangle([mx0, my0, mx1, my1], fill=(216, 228, 232))

    def px(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (80 - lat) / 140 * (my1 - my0))

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly],
                  fill=(188, 204, 160),
                  outline=(140, 158, 118))
    for n, lon, lat in S.PINS:
        cx, cy = px(lon, lat)
        dx, dy = PIN_OFFSETS.get(n, (0, 0))
        cx, cy = cx + dx, cy + dy
        r = 8
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  fill=R.RED, outline=(255, 255, 255),
                  width=1)
        R.text(d, (cx, cy), str(n), "sans", 8.5,
               fill=(255, 255, 255), anchor="mm")
    R.text(d, (x0 + pad, y1 - 14),
           "Pins match stories 1-13 - 6 continents",
           "sans", 7.5, fill=R.GREY)


def briefs(d, box):
    card(d, box, fill=(20, 34, 68), outline=(20, 34, 68))
    x0, y0, x1, y1 = box
    pad = 8
    R.text(d, (x0 + pad, y0 + 4),
           "ALSO ON SATURDAY 5 DECEMBER", "sans", 10.5,
           fill=(255, 220, 130))
    R.text(d, (x1 - pad, y0 + 4), "20 MORE - ALL SOURCED",
           "sans", 8.5, fill=(180, 196, 228), anchor="ra")
    colw = (x1 - x0 - 2 * pad - 12) / 2
    per = (len(S.BRIEFS) + 1) // 2
    for ci in range(2):
        x = x0 + pad + ci * (colw + 12)
        y = y0 + 21
        for n, place, txt, src in S.BRIEFS[
                ci * per:(ci + 1) * per]:
            R.text(d, (x, y), f"{n}", "sans", 8.5,
                   fill=(255, 160, 120))
            sw = d.textlength(src, font=R.font("sans", 7.5))
            R.text(d, (x + colw, y + 1), src, "sans", 7.5,
                   fill=(150, 170, 210), anchor="ra")
            full = f"{place} {txt}"
            lines = R.wrap(d, full, "sans", 8.3,
                           colw - 20 - sw - 4)
            y = R.text_lines(d, x + 20, y, lines, "sans",
                             8.3, fill=(238, 242, 250),
                             leading=10, max_lines=2)
            y += 2.2


def main():
    im = Image.new("RGB", (W, H), R.PAPER)
    d = ImageDraw.Draw(im)
    y = masthead(d)
    y = stat_rail(d, y)
    y = timeline(d, y)
    y += 7
    y = heroes(d, y, 250)
    y = mediums(d, y, 322)
    band_bottom = 950
    map_w = 330
    world_map(d, (M, y, M + map_w, band_bottom))
    briefs(d, (M + map_w + 7, y, W - M, band_bottom))
    y = band_bottom + 5
    d.rectangle([M, y, W - M, y + 36],
                fill=(252, 238, 230), outline=R.RED,
                width=1)
    lines = R.wrap(d, S.DATE_CHECK, "sans", 8.2, CW - 14)
    R.text_lines(d, M + 7, y + 4, lines, "sans", 8.2,
                 fill=R.INK, leading=10.5, max_lines=3)
    y += 40
    lines = R.wrap(d, S.LEGEND, "sans", 8, CW)
    R.text_lines(d, M, y, lines, "sans", 8, fill=R.GREY,
                 leading=10, max_lines=2)
    R.text(d, (M, 1008),
           "THE WORLD IN ONE DAY - Saturday 5 December "
           "2026 - 33 stories - final edition",
           "sans", 8.5, fill=R.INK)
    R.text(d, (W - M, 1008),
           "Drawings are illustrations, not photos",
           "sans", 8.5, fill=R.GREY, anchor="ra")
    R.save_png(im, "entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
