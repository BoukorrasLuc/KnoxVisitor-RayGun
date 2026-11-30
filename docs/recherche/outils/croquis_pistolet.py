#!/usr/bin/env python3
"""Croquis : le pistolet actuel (A) et trois idées de « pistolet d'origine » (1, 2, 3).

Vue de côté, puis la même arme réduite à une icône 32 x 32 (contour sombre, bords nets,
comme les icônes du mod), agrandie 4 fois. Bibliothèque standard seulement.

    python3 -I -B croquis_pistolet.py <dossier de sortie>
"""
import math
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from croquis_epave import write_png, mix, vnoise, label, glow  # noqa: E402

# ------------------------------------------------------------ ombrages ----

def cyl(base, y0, y1, spec=0.30, dark=0.42):
    """Ombrage de cylindre couché : sombre en bas, reflet en haut."""
    def f(x, y):
        t = min(1.0, max(0.0, (y - y0) / (y1 - y0)))
        k = dark + (1.05 - dark) * math.sin(math.pi * (0.15 + 0.85 * t)) ** 0.8
        k *= 1.0 - 0.35 * t
        s = spec * math.exp(-((t - 0.26) / 0.09) ** 2)
        return (min(1, base[0] * k + s), min(1, base[1] * k + s), min(1, base[2] * k + s))
    return f


def ball(base, cx, cy, r, spec=0.45):
    def f(x, y):
        dx, dy = (x - cx) / r, (y - cy) / r
        d2 = min(1.0, dx * dx + dy * dy)
        nz = math.sqrt(1 - d2)
        k = 0.35 + 0.65 * max(0.0, (-0.45 * dx - 0.55 * dy + 0.7 * nz))
        s = spec * max(0.0, (-0.45 * dx - 0.55 * dy + 0.7 * nz)) ** 12
        return (min(1, base[0] * k + s), min(1, base[1] * k + s), min(1, base[2] * k + s))
    return f


def flat(c):
    return lambda x, y: c


def ellipse(cx, cy, rx, ry, n=40):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def ring(cx, cy, r_out, r_in, n=32):
    """Anneau : contour extérieur puis intérieur à l'envers (remplissage pair-impair)."""
    return [ellipse(cx, cy, r_out, r_out, n), ellipse(cx, cy, r_in, r_in, n)[::-1]]

# --------------------------------------------------------------- armes ----
RED = (0.72, 0.16, 0.13)
CHROME = (0.74, 0.75, 0.77)
DARK = (0.25, 0.26, 0.29)
GREENG = (0.50, 0.95, 0.42)


def gun_actuel():
    S = []
    S.append(([[(6, 4), (27, 13), (18, 15)]], flat(RED)))                        # aileron arrière
    S.append(([[(24, 30), (38, 30), (36, 62), (21, 64), (18, 60)]], cyl(RED, 30, 64, 0.1)))  # crosse
    for yy in (42, 48, 54):
        S.append(([[(20.5, yy), (36.5, yy - 1), (36.4, yy + 1.2), (20.3, yy + 2.2)]], flat((0.45, 0.10, 0.09))))
    S.append(([[(18, 60), (36.2, 59), (36, 67), (17, 68)]], cyl(CHROME, 59, 68)))  # talon
    S.append(([ellipse(22, 22, 14, 10)], cyl(CHROME, 12, 32)))                    # bulbe
    S.append(([ellipse(22, 22, 2.2, 2.2)], flat(GREENG)))
    S.append(([[(44, 29), (60, 29), (50, 41)]], flat(RED)))                        # aileron avant
    S.append(([[(40, 31), (43, 31), (41.5, 43), (39.5, 43)]], flat(DARK)))        # détente
    S.append(([rect(39, 15, 95, 29)], cyl(CHROME, 15, 29)))                        # canon
    for x0 in (50, 60):
        S.append(([rect(x0, 14.5, x0 + 2.2, 29.5)], cyl(DARK, 14.5, 29.5)))
    S.append(([rect(34, 10, 39.5, 34)], cyl(RED, 10, 34)))                         # collier
    for (x0, y0, y1) in ((82, 6, 38), (88, 9, 35), (93, 12, 32)):
        S.append(([rect(x0, y0, x0 + 2.6, y1)], cyl(RED, y0, y1, 0.15)))
    S.append(([[(95, 17), (104, 20), (104, 24), (95, 27)]], cyl(CHROME, 17, 27)))
    S.append(([ellipse(106, 22, 3.6, 3.6)], ball(GREENG, 106, 22, 3.6)))
    return S, [(106, 22, 1.0)]


PEARL = (0.86, 0.84, 0.78)
COPPER = (0.72, 0.47, 0.28)


def gun_nacre():
    """1 — Nacre et verre : une seule pièce lisse, fenêtre de verre, crosse fine trop longue, halo."""
    S = []
    # crosse fine et très inclinée vers l'arrière, trois encoches
    S.append(([[(24, 27), (33, 27), (21, 66), (13, 66)]], cyl(PEARL, 27, 66, 0.12, 0.55)))
    for k in range(3):
        y = 40 + 8 * k
        x = 30.2 - (y - 27) * 0.30
        S.append(([ellipse(x - 0.8, y, 1.6, 2.4, 16)], flat((0.55, 0.52, 0.47))))
    # corps en goutte
    top, bot = [], []
    for i in range(41):
        x = 8 + 86 * i / 40
        t = (x - 8) / 86
        hh = 12.5 * math.sin(math.pi * min(1, t / 0.78) ** 0.55) if t < 0.78 else 3.2 + 2.5 * (1 - (t - 0.78) / 0.22)
        top.append((x, 21 - hh))
        bot.append((x, 21 + hh * 0.92))
    body = top + bot[::-1]

    def nacre(x, y):
        c = cyl(PEARL, 8.5, 33.5, 0.28, 0.55)(x, y)
        tint = mix((0.95, 0.90, 0.96), (0.86, 0.96, 0.92), (x - 8) / 86)
        return (c[0] * tint[0], c[1] * tint[1], c[2] * tint[2])
    S.append(([body], nacre))
    # filet de cuivre
    S.append(([[(14, 27.5), (80, 24.4), (80, 25.2), (14, 28.6)]], flat(COPPER)))
    # fenêtre de verre et bobine qui luit
    S.append(([ellipse(43, 18.5, 12, 6.2)], cyl((0.16, 0.26, 0.23), 12.3, 24.7, 0.35)))
    for k in range(6):
        S.append(([ellipse(35 + 3.2 * k, 18.5, 0.9, 4.0, 12)], flat((0.55, 0.95, 0.50))))
    # détente en anneau
    S.append((ring(36, 35.5, 4.2, 2.6), flat(COPPER)))
    # halo émetteur + cristal
    S.append(([ellipse(97, 21, 2.6, 11.5)], cyl(COPPER, 9.5, 32.5, 0.25)))
    S.append(([ellipse(97, 21, 1.1, 8.5)], flat((0.30, 0.22, 0.15))))
    S.append(([[(99, 21), (103, 18.2), (109, 21), (103, 23.8)]], ball(GREENG, 103, 20, 5)))
    return S, [(104, 21, 1.0), (43, 18.5, 0.55)]


BRONZE = (0.50, 0.37, 0.22)
BAKELITE = (0.27, 0.18, 0.13)


def gun_bronze():
    """2 — Bronze et lampes : trois tubes de verre sur le dessus, pavillon en cloche."""
    S = []
    S.append(([[(22, 29), (36, 29), (33, 64), (19, 64)]], cyl(BAKELITE, 29, 64, 0.12)))
    for yy in range(36, 62, 4):
        S.append(([[(21, yy), (35, yy), (34.9, yy + 1), (20.9, yy + 1)]], flat((0.17, 0.11, 0.08))))
    S.append((ring(41, 36, 5.5, 3.6), flat(BRONZE)))   # pontet

    def patine(x, y):
        c = cyl(BRONZE, 13, 31, 0.22)(x, y)
        n = vnoise(x * 0.22, y * 0.22, 3)
        return mix(c, (0.33, 0.50, 0.42), max(0.0, n - 0.55) * 1.8)
    for k in range(3):   # lampes
        x0 = 30 + 11 * k
        S.append(([rect(x0, 4, x0 + 7, 14) + [], ], cyl((0.30, 0.38, 0.35), 4, 14, 0.4)))
        S.append(([ellipse(x0 + 3.5, 4.5, 3.5, 2.4)], ball((0.30, 0.38, 0.35), x0 + 3.5, 4.0, 3.6)))
        S.append(([rect(x0 + 2.6, 6, x0 + 4.4, 13)], flat((0.55, 0.95, 0.50))))
        S.append(([rect(x0 - 0.8, 12.5, x0 + 7.8, 15)], cyl(BRONZE, 12.5, 15)))
    S.append(([rect(12, 13, 80, 31)], patine))
    for x0 in (12, 15, 18):   # culasse à côtes
        S.append(([rect(x0, 11.5, x0 + 1.6, 32.5)], cyl(BRONZE, 11.5, 32.5, 0.3)))
    # pavillon
    bell = [(78, 16)] + [(78 + 22 * t, 22 - (6 + 10 * t ** 2.2)) for t in [i / 10 for i in range(1, 11)]] + \
           [(78 + 22 * t, 22 + (6 + 10 * t ** 2.2)) for t in [i / 10 for i in range(10, 0, -1)]] + [(78, 28)]
    S.append(([bell], lambda x, y: patine(x, 13 + (y - 6) * 18 / 32)))
    S.append(([ellipse(100, 22, 2.6, 15.5)], flat((0.20, 0.30, 0.22))))
    S.append(([ellipse(100.5, 22, 1.6, 10)], flat((0.55, 0.95, 0.50))))
    return S, [(101, 22, 1.0), (33.5, 9, 0.35), (44.5, 9, 0.35), (55.5, 9, 0.35)]


OD = (0.36, 0.38, 0.24)


def gun_armee():
    """3 — Le prototype de l'armée : carcasse de pistolet vert armée + émetteur d'origine sanglé."""
    S = []
    S.append(([[(14, 26), (34, 26), (34, 33), (30, 64), (14, 64), (17, 33)]], cyl(OD, 26, 64, 0.08)))
    for yy in (44, 47, 50):    # chatterton
        S.append(([[(15.5, yy), (31.8, yy), (31.5, yy + 2), (15.2, yy + 2)]], flat((0.10, 0.10, 0.10))))
    S.append(([rect(10, 15, 74, 26)], cyl(OD, 15, 26, 0.18)))   # glissière
    S.append(([rect(52, 18, 62, 21.5)], flat((0.85, 0.85, 0.80))))   # pochoir blanc
    for k in range(4):
        S.append(([rect(53 + 2.2 * k, 19, 54.2 + 2.2 * k, 20.5)], flat((0.30, 0.30, 0.25))))
    S.append((ring(40, 32, 5.5, 3.8), flat((0.22, 0.23, 0.18))))   # pontet
    # câble de la crosse à l'émetteur
    cable = []
    for i in range(21):
        t = i / 20
        cable.append((24 + 62 * t, 63 - 52 * t + 14 * math.sin(math.pi * t)))
    cable2 = [(x + 1.2, y + 0.8) for (x, y) in cable[::-1]]
    S.append(([cable + cable2], flat((0.12, 0.12, 0.12))))
    # émetteur d'origine : sphère de verre, colliers de serrage
    S.append(([ellipse(84, 20.5, 11, 11)], ball((0.30, 0.42, 0.36), 84, 20.5, 11, 0.6)))
    S.append(([ellipse(84, 20.5, 5, 5)], ball((0.55, 0.95, 0.50), 84, 20.5, 5, 0.2)))
    for x0 in (72, 77):
        S.append(([rect(x0, 13, x0 + 2.2, 28)], cyl((0.65, 0.66, 0.66), 13, 28, 0.35)))
    S.append(([[(95, 19), (103, 19.8), (103, 21.2), (95, 22)]], cyl((0.55, 0.56, 0.55), 19, 22)))
    return S, [(84, 20.5, 1.0)]

# ----------------------------------------------------------- dessin -------

def render(shapes, w, h, xf, ss=3):
    """xf(x, y) local -> pixel ; renvoie (rgb, alpha) en w x h, sur-échantillonné."""
    W, H = w * ss, h * ss
    col = [(0.0, 0.0, 0.0)] * (W * H)
    alp = [0.0] * (W * H)
    # inverse affine de xf
    ox, oy = xf(0, 0)
    ax, ay = xf(1, 0)
    bx, by = xf(0, 1)
    a, b, c, d = ax - ox, bx - ox, ay - oy, by - oy
    det = a * d - b * c
    ia, ib, ic, idd = d / det, -b / det, -c / det, a / det
    for polys, shade in shapes:
        pp = [[(xf(x, y)[0] * ss, xf(x, y)[1] * ss) for (x, y) in poly] for poly in polys]
        ys = [p[1] for poly in pp for p in poly]
        y0, y1 = max(0, int(min(ys))), min(H - 1, int(max(ys)) + 1)
        for yy in range(y0, y1 + 1):
            py = yy + 0.5
            xs = []
            for poly in pp:
                n = len(poly)
                for i in range(n):
                    (x0_, y0_), (x1_, y1_) = poly[i], poly[(i + 1) % n]
                    if (y0_ <= py < y1_) or (y1_ <= py < y0_):
                        xs.append(x0_ + (py - y0_) * (x1_ - x0_) / (y1_ - y0_))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for xx in range(max(0, int(math.ceil(xs[k] - 0.5))), min(W - 1, int(math.floor(xs[k + 1] - 0.5))) + 1):
                    px = xx + 0.5
                    lx = ia * (px / ss - ox) + ib * (py / ss - oy)
                    ly = ic * (px / ss - ox) + idd * (py / ss - oy)
                    col[yy * W + xx] = shade(lx, ly)
                    alp[yy * W + xx] = 1.0
    # réduction
    out_c, out_a = [], []
    inv = 1.0 / (ss * ss)
    for y in range(h):
        for x in range(w):
            r = g = b = a_ = 0.0
            for dy in range(ss):
                for dx in range(ss):
                    i = (y * ss + dy) * W + x * ss + dx
                    al = alp[i]
                    c_ = col[i]
                    r += c_[0] * al; g += c_[1] * al; b += c_[2] * al; a_ += al
            if a_ > 0:
                out_c.append((r / a_, g / a_, b / a_))
            else:
                out_c.append((0.0, 0.0, 0.0))
            out_a.append(a_ * inv)
    return out_c, out_a


def icon(shapes, size=32):
    """Icône : arme penchée à 35°, bords nets, contour sombre d'un pixel."""
    ang = math.radians(-35)
    ca, sa = math.cos(ang), math.sin(ang)
    k = 0.215

    def xf(x, y):
        x -= 57; y -= 35
        return (16 + k * (x * ca - y * sa), 16.5 + k * (x * sa + y * ca))
    c, a = render(shapes, size, size, xf, ss=4)
    out = []
    for i in range(size * size):
        out.append(c[i] if a[i] >= 0.5 else None)
    # contour
    res = list(out)
    for y in range(size):
        for x in range(size):
            if out[y * size + x] is None:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < size and 0 <= yy < size and out[yy * size + xx] is not None:
                        res[y * size + x] = (0.10, 0.09, 0.09)
                        break
    return res


def main(out_dir):
    guns = [gun_actuel(), gun_nacre(), gun_bronze(), gun_armee()]
    names = ["A", "1", "2", "3"]
    CW, CH = 330, 200       # vue de côté
    IS = 4                  # agrandissement de l'icône
    gap = 8
    TW = gap + 4 * (CW + gap)
    TH = gap + CH + gap + 32 * IS + gap
    bg = (0.16, 0.17, 0.19)
    canvas = [(0.13, 0.13, 0.14)] * (TW * TH)
    for n, (shapes, glows) in enumerate(guns):
        ox = gap + n * (CW + gap)
        sc = 2.6
        xf = lambda x, y: (12 + sc * x, 14 + sc * y)
        c, a = render(shapes, CW, CH, xf, ss=3)
        pix = [mix(bg, c[i], a[i]) for i in range(CW * CH)]
        for (gx, gy, k) in glows:
            px, py = xf(gx, gy)
            glow(pix, CW, CH, px, py, 26, (0.45, 1.0, 0.40), 0.32 * k)
        for y in range(CH):
            canvas[(gap + y) * TW + ox:(gap + y) * TW + ox + CW] = pix[y * CW:(y + 1) * CW]
        label(canvas, TW, TH, ox + 8, gap + 8, names[n], size=4)
        # icône sur fond d'inventaire
        ic = icon(shapes)
        iy0 = gap + CH + gap
        ix0 = ox + (CW - 32 * IS) // 2
        for y in range(32 * IS):
            for x in range(32 * IS):
                p = ic[(y // IS) * 32 + x // IS]
                canvas[(iy0 + y) * TW + ix0 + x] = p if p is not None else (0.22, 0.22, 0.23)
    write_png(out_dir + "/croquis_pistolet_origine.png", TW, TH, canvas)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
