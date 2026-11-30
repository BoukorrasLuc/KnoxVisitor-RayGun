"""Planche de comparaison des pistolets en 3D : A (pistolet actuel) et les versions V1, V2, V3 du pistolet d'origine.
Rangées : de côté, trois-quarts, en main (main de mannequin à la place de la prise du M9), caméra du jeu à la taille
d'un zoom proche + agrandissement x3 de l'arme. Rendus maison, aucune image du jeu.
    python3 -I -B planche_pistolets.py <dossier rrg_visuels>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rendu3d import Mesh, render, fit, bounds, SIDE, three_quarter, iso_view, mul, rot, apply, read_png
from mannequin import hand_meshes, figure_meshes, gun_to_world
from toile import Toile, crop

R = sys.argv[1]
GUNS = [
    ("A - ACTUEL (LA COPIE ROUGE)", R + "/actuel/media/models_X/RetroRayGun/RayGun.x", R + "/actuel/media/textures/RetroRayGun/RayGun.png"),
    ("V1 - GOUTTE", R + "/pistolet/V1/42/media/models_X/RetroRayGun/CourtesyPistol.x", R + "/pistolet/V1/42/media/textures/RetroRayGun/CourtesyPistol.png"),
    ("V2 - COMETE", R + "/pistolet/V2/42/media/models_X/RetroRayGun/CourtesyPistol.x", R + "/pistolet/V2/42/media/textures/RetroRayGun/CourtesyPistol.png"),
    ("V3 - FUSEAU", R + "/pistolet/V3/42/media/models_X/RetroRayGun/CourtesyPistol.x", R + "/pistolet/V3/42/media/textures/RetroRayGun/CourtesyPistol.png"),
]
SUB = [
    "ROUGE ET CHROME, AILERONS, DISQUES",
    "GROS ARRIERE ROND, FENETRE SUR LE COTE",
    "BOULE DEVANT, BULLE DE VERRE DESSUS",
    "POINTU AUX DEUX BOUTS, CEINTURE DE VERRE",
]
BG = (40, 42, 50)
TILE = (50, 53, 62)
TXT = (232, 232, 232)
DIM = (160, 164, 172)
GROUND = (146, 146, 132)
CW, GAP, M = 380, 12, 24
W = M * 2 + 4 * CW + 3 * GAP

meshes = [Mesh.from_x(x, p) for _, x, p in GUNS]
hand = hand_meshes()
V34 = mul(mul(rot("x", 18), rot("y", -38)), SIDE)

rows = [("DE COTE (MEME ECHELLE)", 200), ("TROIS-QUARTS (MEME ECHELLE)", 250),
        ("EN MAIN : MAIN DE MANNEQUIN A LA PLACE DE LA PRISE DU M9 (MEME ATTACHE QUE LE PISTOLET ACTUEL)", 290),
        ("CAMERA DU JEU (30 DEGRES), DE JOUR, TAILLE D'UN ZOOM PROCHE (PERSONNAGE 200 PX) ; A DROITE : L'ARME X4", 300)]
H = 150 + sum(h + 40 for _, h in rows) + 210
cv = Toile(W, H, BG)
cv.text("PISTOLET D'ORIGINE - NACRE ET VERRE : TROIS VERSIONS, A COTE DU PISTOLET ACTUEL", M, 20, TXT, 3)
cv.text("RENDUS MAISON EN PYTHON (PAS DES CAPTURES DU JEU) : LUMIERE DE JOUR SANS REFLET, MANNEQUIN MAISON. LES TEXTURES SONT CELLES QUI IRAIENT DANS LE MOD.", M, 52, DIM, 1)
y = 84
for i, (name, _, _) in enumerate(GUNS):
    x = M + i * (CW + GAP)
    cv.text(name, x, y, TXT if i else (230, 150, 140), 2)
    cv.text(SUB[i], x, y + 22, DIM)
y += 50


def common_scale(view, w, h, fill, extra=None):
    s = []
    for m in meshes:
        ms = [m] + (extra or [])
        sc, _ = fit(ms, view, w, h, fill)
        s.append(sc)
    return min(s)


# rangée 1 et 2 : vues de studio
for (label, th), view in zip(rows[:2], (SIDE, three_quarter())):
    cv.text(label, M, y, DIM, 2); y += 24
    sc = common_scale(view, CW, th, 0.92)
    for i, m in enumerate(meshes):
        x = M + i * (CW + GAP)
        cv.rect(x, y, CW, th, TILE)
        x0, x1, y0, y1, _, _ = bounds([m], view)
        img = render([m], view, CW, th, sc, ((x0 + x1) / 2, (y0 + y1) / 2, 0), ss=3)
        cv.paste(img, x, y)
    y += th + 16

# rangée 3 : en main
label, th = rows[2]
cv.text(label, M, y, DIM, 2); y += 24
sc = 1350
ctr = apply(V34, (0.0, 0.052, 0.022))
for i, m in enumerate(meshes):
    x = M + i * (CW + GAP)
    cv.rect(x, y, CW, th, TILE)
    img = render([m] + hand, V34, CW, th, sc, (ctr[0] - 0.012, ctr[1] + 0.004, 0), ss=3)
    cv.paste(img, x, y)
y += th + 16

# rangée 4 : caméra du jeu
label, th = rows[3]
cv.text(label, M, y, DIM, 2); y += 24
view = iso_view(25, 30)
sc = 200 / 0.98
fig, hr = figure_meshes()
M_, tr = gun_to_world(hr)
fb = bounds(fig, view)
for i, m in enumerate(meshes):
    x = M + i * (CW + GAP)
    cv.rect(x, y, CW, th, GROUND)
    gw = m.transformed(M_, tr)
    fw = 186
    center = ((fb[0] + fb[1]) / 2 + 0.07, (fb[2] + fb[3]) / 2 + 0.03, 0)
    # ombre douce au sol
    import math
    for yy in range(th):
        for xx in range(fw):
            dx, dy = (xx - fw * 0.42) / 46, (yy - th * 0.90) / 11
            d = dx * dx + dy * dy
            if d < 1:
                cv.rect(x + xx, y + yy, 1, 1, (70, 70, 64), 0.30 * (1 - d))
    img = render(fig + [gw], view, fw, th, sc, center, ss=3)
    cv.paste(img, x, y)
    # agrandissement x3 autour de l'arme
    gb = bounds([gw], view)
    gx = int((((gb[0] + gb[1]) / 2) - center[0]) * sc + fw / 2)
    gy = int((((gb[2] + gb[3]) / 2) - center[1]) * sc + th / 2)
    cw_, ch_ = 46, 40
    full = [[(146, 146, 132, 255)] * fw for _ in range(th)]
    for yy in range(th):
        for xx in range(fw):
            c = img[yy][xx]
            if c[3]:
                a = c[3] / 255
                full[yy][xx] = tuple(int(146 * (1 - a) + c[q] * a) if q == 0 else int((146 if q == 1 else 132) * (1 - a) + c[q] * a) for q in range(3)) + (255,)
    sub = crop(full, max(0, min(fw - cw_, gx - cw_ // 2)), max(0, gy - ch_ // 2), cw_, ch_)
    bx, by = x + fw + 2, y + 50
    cv.rect(bx - 2, by - 2, cw_ * 4 + 4, ch_ * 4 + 4, (90, 90, 84))
    cv.paste(sub, bx, by, 4)
    cv.text("L'ARME X4 (PIXELS DE L'IMAGE)", bx, by + ch_ * 4 + 8, (40, 40, 36))
y += th + 16

# chiffres
cv.text("CHIFFRES DES FICHIERS (MEMES CONTRAINTES QUE LE PISTOLET ACTUEL : REPERE DU M9, ATTACHES BIP01-PROP2 ET WORLD IDENTIQUES)", M, y, DIM, 2)
y += 26
for i, (name, xp, tp) in enumerate(GUNS):
    x = M + i * (CW + GAP)
    m = meshes[i]
    ys = [p[1] for p in m.P]; zs = [p[2] for p in m.P]; xs = [p[0] for p in m.P]
    n_t = len(m.T)
    tex = read_png(tp)
    cv.text("%d TRIANGLES ; TEXTURE %dX%d" % (n_t, len(tex[0]), len(tex)), x, y, TXT)
    cv.text("LONGUEUR %.3f ; HAUTEUR %.3f ; LARGEUR %.3f" % (max(ys) - min(ys), max(zs) - min(zs), max(xs) - min(xs)), x, y + 14, DIM)
    # la texture elle-même, petite
    cv.paste(tex, x, y + 32, 1)
    cv.text("TEXTURE (8 MATIERES)", x + 136, y + 32, DIM)
out = R + "/planches/P1_pistolets_3d.png"
cv.save(out)
print(out, W, H)
