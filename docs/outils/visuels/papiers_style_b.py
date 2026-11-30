"""Papiers de l'histoire - style B, imprimés d'époque : objets vus de face, gros motifs lisibles, impression en deux
couleurs (rouge et bleu marine sur crème, comme la revue « Récits palpitants » du mod), contour bleu-noir #1f1d2a,
ombre intérieure à droite et en bas. Chaque objet a un signe que l'on reconnaît : le téléviseur et la chaîne 9, le mot
HELLO, la tarte des visiteurs, le gros 7 du secteur, la bande rouge en travers, le numéro 4471 du talon.
    python3 -I -B papiers_style_b.py <dossier_sortie>"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixlib import Img, C, mix, hsh
from papiers_commun import OBJETS, draw_small

OUT = C('#1f1d2a')
CREAM, CREAM2 = C('#efe6cc'), C('#cdbf98')
NEWS, NEWS2 = C('#e2dcc6'), C('#bdb497')
RED, RED2 = C('#c4302b'), C('#8e221f')
NAVY, NAVY2 = C('#263064'), C('#45518f')
INK = C('#33333d')
WHITE, WHITE2 = C('#f2f0ea'), C('#c9c6bc')
MINT, MINT2, MINT3 = C('#8cc4a8'), C('#5f9a80'), C('#b4dcc6')
PIE, PIE2, PIE3 = C('#d39a48'), C('#8a5a24'), C('#f0cc84')
MANILA, MANILA2 = C('#e2c98a'), C('#b89c5c')
OLIVE, OLIVE_L = C('#66703e'), C('#d6d8be')
CANARY, CANARY2 = C('#efe08e'), C('#c8b660')
CLIP, CLIPD = C('#c4c8cc'), C('#6d7378')


def rect(im, x0, y0, x1, y1, c, where=None):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if where is None or where(x, y, im.get(x, y)):
                im.set(x, y, c)


def shade_br(im, base, dark):
    """ombre intérieure : pixels de base au bord droit ou bas."""
    im.rim(dark, [(1, 0), (0, 1)], lambda x, y, q: q == base, outside=lambda x, y, q: q is None)


def lines(im, x0, x1, ys, seed, c, base, wmin=2, wmax=5):
    for k, y in enumerate(ys):
        x = x0 + int(hsh(seed, k) * 2)
        j = 0
        while x < x1:
            L = wmin + int((wmax - wmin + 1) * hsh(seed, k, j))
            for i in range(min(L, x1 - x)):
                if im.get(x + i, y) == base:
                    im.set(x + i, y, c)
            x += L + 1 + (1 if hsh(seed, k, j, 3) < 0.4 else 0); j += 1


# ------------------------------------------------------------------ 1. programme télé : bandeau rouge, TV, chaîne 9
def programme():
    im = Img(32, 32)
    rect(im, 5, 3, 26, 29, NEWS)
    for y in range(3, 30):                      # bord droit découpé aux ciseaux
        if hsh(y, 4) < 0.3: im.set(26, y, None)
    rect(im, 5, 3, 26, 9, RED)
    draw_small(im, "TV", 7, 4, CREAM)
    im.ellipse(21.5, 6.5, 3.6, 3.4, NAVY)
    draw_small(im, "9", 20, 4, CREAM)
    # téléviseur : caisse bleu marine, écran crème, antennes
    im.stamp(["a...a....",
              ".a.a.....",
              "tttttttt.",
              "tsssssttt",
              "tsssssttk",
              "tsssssttt",
              "tttttttt.",
              ".k....k.."], 7, 11, {'a': INK, 't': NAVY, 's': CREAM, 'k': INK})
    # à côté de la TV : « 9:30 » en rouge puis deux lignes
    rect(im, 17, 13, 24, 14, RED)
    lines(im, 17, 25, [16, 18], 3, NAVY, NEWS)
    # colonnes de programmes : heure rouge + lignes
    for k, y in enumerate((21, 23, 25, 27)):
        rect(im, 7, y, 9, y, RED)
        lines(im, 11, 25, [y], 10 + k, INK, NEWS)
    shade_br(im, NEWS, NEWS2)
    im.outline(OUT)
    return im


# ------------------------------------------------------------------ 2. badge : HELLO sur bande rouge, nom à la main
def badge():
    im = Img(32, 32)
    x0, y0, x1, y1 = 3, 7, 28, 25
    rect(im, x0, y0, x1, y1, WHITE)
    for (cx, cy) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        im.set(cx, cy, None)
    rect(im, x0, y0, x1, y0 + 6, RED, where=lambda x, y, q: q is not None)
    draw_small(im, "HELLO", 6, y0 + 1, CREAM)
    rect(im, x0, y1 - 2, x1, y1, RED, where=lambda x, y, q: q is not None)
    # « Junior » écrit avec soin : une boucle haute, puis des vagues
    pts = [(7, 18), (8, 15), (9, 18), (9, 20), (8, 21), (10, 17), (11, 19), (12, 17), (13, 19), (14, 17), (15, 19),
           (16, 17), (17, 19), (18, 17), (19, 18), (20, 17), (21, 19), (22, 17), (23, 18), (24, 17)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        im.line(a, b, c, d, NAVY)
    im.set(8, 14, NAVY)
    shade_br(im, WHITE, WHITE2)
    im.rim(RED2, [(0, 1)], lambda x, y, q: q == RED and y < 15, outside=lambda x, y, q: q == WHITE)
    im.outline(OUT)
    return im


# ------------------------------------------------------------------ 3. journal : carnet menthe, la tarte sur l'étiquette
def journal():
    im = Img(32, 32)
    rect(im, 7, 3, 25, 29, MINT)
    rect(im, 7, 3, 9, 29, MINT2)
    for y in range(5, 28, 3): im.set(8, y, MINT3)                    # coutures du dos
    rect(im, 24, 4, 25, 29, CREAM, where=lambda x, y, q: True)       # tranche des pages
    for y in range(5, 29, 2): im.set(25, y, CREAM2)
    # étiquette crème
    rect(im, 11, 8, 22, 20, CREAM)
    for (cx, cy) in ((11, 8), (22, 8), (11, 20), (22, 20)): im.set(cx, cy, MINT)
    # la tarte, dans son moule
    im.ellipse(16.5, 16.2, 4.6, 3.2, PIE, where=lambda x, y, q: q == CREAM and y <= 16)
    rect(im, 12, 16, 21, 17, PIE2, where=lambda x, y, q: q == CREAM or q == PIE)
    for x in (14, 17, 19):
        im.set(x, 14, PIE3); im.set(x - 1, 15, PIE3)
    im.set(15, 12, PIE3); im.set(18, 12, PIE3)
    rect(im, 13, 18, 20, 18, NAVY)                                    # ligne écrite sous la tarte
    rect(im, 12, 23, 20, 23, NAVY2)                                   # titre sous l'étiquette
    rect(im, 12, 25, 17, 25, NAVY2)
    shade_br(im, MINT, MINT2)
    im.outline(OUT)
    return im


# ------------------------------------------------------------------ 4. rapport : en-tête kaki, gros tampon « 7 »
def rapport():
    im = Img(32, 32)
    rect(im, 5, 3, 26, 29, WHITE)
    rect(im, 5, 3, 26, 8, OLIVE)
    rect(im, 8, 5, 18, 5, OLIVE_L); rect(im, 8, 7, 14, 7, OLIVE_L)
    lines(im, 7, 25, [10, 12, 14, 16], 21, INK, WHITE)
    lines(im, 7, 13, [18, 20, 22, 24, 26], 22, INK, WHITE, wmin=2, wmax=4)
    # tampon : cadre rouge et gros 7
    rect(im, 14, 17, 25, 28, RED)
    rect(im, 15, 18, 24, 27, WHITE)
    for j, row in enumerate(["111", "001", "010", "010", "010"]):
        for i, b in enumerate(row):
            if b == "1":
                rect(im, 17 + i * 2, 19 + j * 2 - (1 if j else 0), 18 + i * 2, 20 + j * 2 - (1 if j else 0), RED)
    # trombone
    for y in range(1, 9): im.set(8, y, CLIP)
    for y in range(1, 7): im.set(11, y, CLIP)
    im.set(9, 1, CLIP); im.set(10, 1, CLIP)
    for y in range(3, 8): im.set(10, y, CLIPD)
    shade_br(im, WHITE, WHITE2)
    im.outline(OUT)
    return im


# ------------------------------------------------------------------ 5. note : papier canari, bande rouge en travers
def note():
    im = Img(32, 32)
    rect(im, 6, 4, 25, 28, CANARY)
    for i in range(4):                                                 # coin corné
        for j in range(4 - i): im.set(25 - i, 4 + j, None)
    im.stamp(["CCCo", ".CCo", "..Co", "...o"], 22, 4, {'C': CANARY2, 'o': OUT})
    rect(im, 8, 6, 16, 6, INK); rect(im, 8, 8, 13, 8, INK)
    lines(im, 8, 24, [11, 13, 15, 17, 19, 21, 23, 25], 33, INK, CANARY)
    # bande rouge en travers (45 degrés) avec des lettres claires
    for y in range(4, 29):
        for x in range(6, 26):
            d = (x - 6) + (y - 4) - 22
            if -2 <= d <= 2 and im.get(x, y) is not None:
                im.set(x, y, CANARY if d == 0 and (x % 3) else RED)
    shade_br(im, CANARY, CANARY2)
    im.outline(OUT)
    return im


# ------------------------------------------------------------------ 6. reçu du prêteur : étiquette à ficelle, n° 4471
def recu():
    im = Img(32, 32)
    x0, y0, x1, y1 = 4, 9, 28, 23
    rect(im, x0, y0, x1, y1, MANILA)
    for j in range(3):                                                 # bout gauche biseauté
        for i in range(3 - j):
            im.set(x0 + i, y0 + j, None); im.set(x0 + i, y1 - j, None)
    im.ellipse(7.5, 16.5, 1.6, 1.6, CREAM)
    im.set(7, 16, None); im.set(8, 16, None); im.set(7, 17, None); im.set(8, 17, None)
    draw_small(im, "4471", 10, 11, NAVY)
    rect(im, 10, 18, 20, 18, INK); rect(im, 10, 20, 17, 20, INK)
    for y in range(y0, y1 + 1, 2): im.set(26, y, MANILA2)             # pointillés du talon
    rect(im, 27, 13, 27, 19, RED)
    shade_br(im, MANILA, MANILA2)
    im.outline(OUT)
    # ficelle : du trou vers le haut à gauche
    for (a, b), (c, d) in zip([(7, 16), (5, 12), (3, 7), (5, 3), (9, 2)], [(5, 12), (3, 7), (5, 3), (9, 2), (12, 4)]):
        im.line(a, b, c, d, C('#8c7c5c'), where=lambda x, y, q: q is None or q == OUT or q == CREAM)
    return im


FUNCS = [programme, badge, journal, rapport, note, recu]


def main(out):
    os.makedirs(out, exist_ok=True)
    for (fname, _, _), fn in zip(OBJETS, FUNCS):
        im = fn()
        im.save(os.path.join(out, fname + '.png'))
        print(fname, im.w, 'x', im.h, len(im.colors()), 'couleurs')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
