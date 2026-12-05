# page.py — Saturday 5 December 2026 broadsheet.
# Giant date masthead, stat rail with story-number
# superscripts, one-line UTC timeline, 3 heroes + 12 pictured
# mediums (15 drawn), map with 15 pins, 18 numbered briefs,
# DATE CHECK strip and certainty legend.
import render as R
import scenes
import stories as S
from PIL import Image, ImageDraw

W = H = 1024
M = 14
CW = W - 2 * M


def card(d, box, fill=R.CARD, outline=R.LINE):
    d.rounded_rectangle(box, radius=6, fill=fill,
                        outline=outline, width=1)


def masthead(d):
    d.rectangle([0, 0, W, 98], fill=R.NAVY)
    R.text(d, (M + 2, 8), "THE WORLD IN ONE DAY", "sans", 13,
           fill=R.GOLD)
    R.text(d, (M, 24), "Saturday 5 December 2026", "serif", 47,
           fill=R.CREAM_TXT)
    R.text(d, (M + 2, 78), S.KICKER, "serif_it", 13,
           fill=(215, 222, 240))
    R.text(d, (W - M, 10), "33 STORIES", "sans", 16,
           fill=R.CREAM_TXT, anchor="ra")
    R.text(d, (W - M, 32), "6 CONTINENTS · TIMES UTC", "sans",
           11, fill=R.GOLD, anchor="ra")
    R.text(d, (W - M, 50), "15 drawn · 18 more inside", "sans",
           10, fill=(215, 222, 240), anchor="ra")
    R.text(d, (W - M, 78), "evening edition", "serif_it", 12,
           fill=(215, 222, 240), anchor="ra")
    return 98


def stat_rail(d, y):
    d.rectangle([0, y, W, y + 50], fill=(252, 249, 240))
    R.text(d, (M + 2, y + 6), "SATURDAY IN", "sans", 9.5,
           fill=R.RED_DK)
    R.text(d, (M + 2, y + 19), "NUMBERS", "sans", 9.5,
           fill=R.RED_DK)
    x = M + 62
    cell = (CW - 62) / len(S.STATS)
    for big, small, n in S.STATS:
        R.text(d, (x + 4, y + 4), big, "serif", 24, fill=R.INK)
        bw = d.textlength(big, font=R.font("serif", 24))
        R.text(d, (x + 6 + bw, y + 5), str(n), "sans", 10,
               fill=R.RED)
        ly = y + 32
        for ln in small.split("\n"):
            R.text(d, (x + 5, ly), ln, "sans", 7.5, fill=R.GREY)
            ly += 8.5
        x += cell
    y += 50
    d.line([0, y, W, y], fill=R.RED, width=2)
    return y


def timeline(d, y):
    d.rectangle([0, y, W, y + 24], fill=(16, 96, 92))
    R.text(d, (M + 2, y + 12), "TIMELINE UTC", "sans", 10,
           fill=(255, 220, 130), anchor="lm")
    R.text(d, (M + 108, y + 12), S.TIMELINE, "sans", 10.5,
           fill=(240, 248, 246), anchor="lm")
    return y + 24


def story_card(d, box, s, hero=False):
    card(d, box)
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    pad = 7 if hero else 6
    ix0, iy0, ix1 = x0 + pad, y0 + pad, x1 - pad
    art_h = 72 if hero else 32
    art = (ix0, iy0, ix1, iy0 + art_h)
    # render scene clipped to the art box so circles never spill
    aw, ah = int(ix1 - ix0), int(art_h)
    tmp = Image.new("RGB", (aw, ah), R.CARD)
    td = ImageDraw.Draw(tmp)
    scenes.SCENES[s["scene"]](td, (0, 0, aw, ah))
    d._image.paste(tmp, (int(ix0), int(iy0)))
    d.rectangle(art, outline=(0, 0, 0), width=1)
    R.num_badge(d, ix0 + 4, iy0 + 4, s["n"],
                r=11 if hero else 9)
    if s.get("banner"):
        bh = 15 if hero else 11
        d.rectangle([ix0, iy0 + art_h - bh, ix1, iy0 + art_h],
                    fill=R.NAVY)
        R.text(d, ((ix0 + ix1) / 2, iy0 + art_h - bh / 2),
               s["banner"], "sans", 9.5 if hero else 7.5,
               fill=R.CREAM_TXT, anchor="mm")
    y = iy0 + art_h + 4
    col = R.REGION_COLORS[s["region"]]
    R.text(d, (ix0, y), s["place"], "sans", 9 if hero else 8,
           fill=col)
    y += 13 if hero else 11
    hs = 19 if hero else 13.5
    lines = R.wrap(d, s["headline"], "serif", hs, ix1 - ix0)
    y = R.text_lines(d, ix0, y, lines, "serif", hs, fill=R.INK,
                     leading=hs + 2, max_lines=2)
    ds = 10 if hero else 8
    lines = R.wrap(d, s["dek"], "sans", ds, ix1 - ix0)
    y = R.text_lines(d, ix0, y + 1, lines, "sans", ds,
                     fill=R.GREY, leading=ds + 2.5,
                     max_lines=3 if hero else 2)
    if hero and s.get("why"):
        y += 3
        d.rectangle([ix0, y, ix0 + 3, y + 24], fill=R.RED)
        lines = R.wrap(d, s["why"], "sans", 9.5, ix1 - ix0 - 8)
        y = R.text_lines(d, ix0 + 7, y, lines, "sans", 9.5,
                         fill=R.INK, leading=12, max_lines=2)
    # footer: dating + source left, certainty chip right
    fy = y1 - (17 if hero else 15)
    if s.get("src"):
        R.text(d, (ix0, fy), s.get("when", "5 Dec") + " · " +
               s["src"], "sans", 7.5 if hero else 7,
               fill=R.GREY)
    if s.get("cert"):
        f = R.font("sans", 8 if hero else 7)
        tw = d.textlength(s["cert"], font=f) + 10
        R.chip(d, ix1 - tw, fy - 2, s["cert"],
               R.CERT_COLORS[s["cert"]], size=8 if hero else 7,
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
    w = (CW - 3 * gap) / 4
    rh = (h - 2 * gap) / 3
    for i, s in enumerate(S.MEDIUMS):
        r, c = divmod(i, 4)
        x = M + c * (w + gap)
        yy = y + r * (rh + gap)
        story_card(d, (x, yy, x + w, yy + rh), s, hero=False)
    return y + h + 7


CONTINENTS = [
    [(-168, 66), (-140, 70), (-110, 68), (-85, 69), (-75, 62),
     (-65, 50), (-70, 42), (-75, 35), (-80, 26), (-90, 20),
     (-105, 20), (-115, 30), (-125, 40), (-130, 55), (-155, 60)],
    [(-78, 8), (-70, 11), (-60, 8), (-50, 0), (-35, -8), (-40, -20),
     (-50, -30), (-58, -39), (-70, -52), (-74, -50), (-72, -38),
     (-70, -20), (-75, -10), (-80, 0)],
    [(-10, 36), (0, 46), (-5, 50), (5, 53), (10, 57), (18, 56),
     (24, 58), (30, 60), (28, 71), (45, 68), (60, 69), (80, 73),
     (110, 74), (140, 72), (170, 66), (178, 65), (160, 55),
     (142, 50), (135, 35), (122, 30), (110, 20), (100, 8),
     (97, 16), (88, 22), (80, 13), (72, 20), (61, 25), (50, 26),
     (44, 29), (36, 36), (28, 41), (15, 38), (0, 36)],
    [(-17, 15), (-10, 31), (10, 34), (32, 31), (43, 12), (51, 12),
     (40, -5), (40, -18), (32, -28), (18, -34), (12, -18), (9, -1),
     (-8, 4), (-13, 8)],
    [(113, -22), (114, -34), (124, -33), (137, -35), (147, -38),
     (150, -37), (153, -27), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17)],
]


def world_map(d, box):
    card(d, box)
    x0, y0, x1, y1 = box
    pad = 7
    R.text(d, (x0 + pad, y0 + 4), "WHERE IT HAPPENED", "sans",
           10, fill=R.RED_DK)
    R.text(d, (x1 - pad, y0 + 4), "pins 1-15", "sans", 8,
           fill=R.GREY, anchor="ra")
    mx0, my0, mx1, my1 = x0 + pad, y0 + 20, x1 - pad, y1 - 18
    d.rectangle([mx0, my0, mx1, my1], fill=(214, 226, 214))

    def px(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (80 - lat) / 140 * (my1 - my0))

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly],
                  fill=(150, 178, 140), outline=(110, 135, 100))
    for n, lon, lat in S.PINS:
        cx, cy = px(lon, lat)
        r = 7.5
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=R.RED,
                  outline=(255, 255, 255), width=1)
        R.text(d, (cx, cy), str(n), "sans", 8.5,
               fill=(255, 255, 255), anchor="mm")
    R.text(d, (x0 + pad, y1 - 14), "Pins match stories 1-15",
           "sans", 7, fill=R.GREY)


def briefs(d, box):
    card(d, box)
    x0, y0, x1, y1 = box
    pad = 8
    R.text(d, (x0 + pad, y0 + 4), "ALSO ON SATURDAY 5 DECEMBER",
           "sans", 10.5, fill=R.RED_DK)
    R.text(d, (x1 - pad, y0 + 4), "16-33", "sans", 9,
           fill=R.GREY, anchor="ra")
    colw = (x1 - x0 - 2 * pad - 10) / 2
    per = (len(S.BRIEFS) + 1) // 2
    for ci in range(2):
        x = x0 + pad + ci * (colw + 10)
        y = y0 + 20
        for n, place, txt, src in S.BRIEFS[ci * per:(ci + 1) * per]:
            R.text(d, (x, y), f"{n}", "sans", 8, fill=R.RED_DK)
            full = f"{place} {txt} - {src}"
            lines = R.wrap(d, full, "sans", 7.5, colw - 20)
            y = R.text_lines(d, x + 19, y, lines, "sans", 7.5,
                             fill=R.INK, leading=9.5,
                             max_lines=2)
            y += 1


def main():
    im = Image.new("RGB", (W, H), R.PAPER)
    d = ImageDraw.Draw(im)
    y = masthead(d)
    y = stat_rail(d, y)
    y = timeline(d, y)
    y += 7
    y = heroes(d, y, 214)
    y = mediums(d, y, 378)
    band_bottom = 955
    map_w = 318
    world_map(d, (M, y, M + map_w, band_bottom))
    briefs(d, (M + map_w + 7, y, W - M, band_bottom))
    # DATE CHECK + legend strip
    y = band_bottom + 5
    lines = R.wrap(d, S.DATE_CHECK, "sans", 8, CW - 330)
    R.text_lines(d, M, y, lines, "sans", 8, fill=R.INK,
                 leading=10, max_lines=3)
    lines = R.wrap(d, S.LEGEND, "sans", 7.5, 320)
    R.text_lines(d, W - M - 320, y, lines, "sans", 7.5,
                 fill=R.GREY, leading=9.5, max_lines=3)
    R.text(d, (M, 1008),
           "THE WORLD IN ONE DAY - Saturday 5 December 2026 - "
           "33 stories - sources as labelled", "sans", 8.5,
           fill=R.INK)
    R.text(d, (W - M, 1008), "Drawings are illustrations, not "
           "photos.", "sans", 8, fill=R.GREY, anchor="ra")
    R.save_png(im, "entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
