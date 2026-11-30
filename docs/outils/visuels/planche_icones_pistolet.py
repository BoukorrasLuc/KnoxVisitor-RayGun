"""Planche des icônes du pistolet d'origine : une par version (V1, V2, V3) et deux traitements (méthode actuelle du mod ;
retouchée en aplats), à côté de l'icône actuelle (A). Grand (x8), taille réelle 32 px, 16 px (liste d'inventaire par
défaut) et 16 px agrandi x4, puis deux inventaires imités. Seulement des icônes du mod, aucune image du jeu.
    python3 -I -B planche_icones_pistolet.py <dossier rrg_visuels>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rendu3d import read_png
from toile import Toile

R = sys.argv[1]
MOD = os.path.expanduser("~/Documents/Dev/Repo/Projet/KnoxVisitor-RayGun/mod/Contents/mods/RetroRayGun/42/media/textures")
A = read_png(MOD + "/Item_RRG_RayGun.png")
CELL = read_png(MOD + "/Item_RRG_EnergyCell.png")
MAG = read_png(MOD + "/Item_RRG_RayGunMagazine.png")
modm = [read_png(R + f"/pistolet/V{v}/42/media/textures/Item_RRG_CourtesyPistol.png") for v in "123"]
ret = [read_png(R + f"/icones_pistolet/retouchee/Item_RRG_CourtesyPistol_V{v}.png") for v in "123"]
BG = (40, 42, 50); TILE = (48, 50, 58); TXT = (232, 232, 232); DIM = (160, 164, 172)
W, H = 1600, 1150
cv = Toile(W, H, BG)
cv.text("ICONE DU PISTOLET D'ORIGINE : UNE PAR VERSION, DEUX FACONS DE LA DESSINER", 24, 20, TXT, 3)
cv.text("TAILLE MESUREE : 32 X 32 PX, TRANSPARENCE FRANCHE (ICONES DU MOD ET PISTOLETS DU JEU : 32 X 32, DESSIN 19 A 27 PX DE LARGE SUR 30 A 32 DE HAUT).", 24, 52, DIM)
cv.text("DANS LA LISTE D'INVENTAIRE PAR DEFAUT, LE JEU LA DESSINE EN 16 X 16 (LIGNE DE 18 PX ; ISINVENTORYPANE : MIN(LIGNE - 2, 32)) ; 32 X 32 AVEC LE ZOOM.", 24, 66, DIM)
cols = ["A - ACTUEL", "V1 - GOUTTE", "V2 - COMETE", "V3 - FUSEAU"]
CW = 380


def block(y, title, sub, icons):
    cv.text(title, 24, y, TXT, 2)
    cv.text(sub, 24, y + 22, DIM)
    y += 40
    for i, ic in enumerate(icons):
        x = 24 + i * (CW + 12)
        cv.rect(x, y, CW, 300, TILE)
        cv.text(cols[i], x + 8, y + 8, TXT if i else (230, 150, 140), 2)
        if ic is None:
            cv.text("(INCHANGEE)", x + 120, y + 150, DIM, 2)
            continue
        cv.rect(x + 8, y + 32, 256, 256, (58, 60, 68))
        cv.paste(ic, x + 8, y + 32, 8)
        bx = x + 280
        cv.text("32 PX", bx, y + 40, DIM)
        cv.paste(ic, bx, y + 52, 1)
        cv.text("16 PX", bx, y + 100, DIM)
        cv.rect(bx - 2, y + 110, 20, 20, (30, 30, 30))
        cv.paste_scaled(ic, bx, y + 112, 16)
        cv.text("16 PX X4", bx, y + 150, DIM)
        small = Toile(16, 16, (30, 30, 30)); small.paste_scaled(ic, 0, 0, 16)
        cv.paste([[c + (255,) for c in row] for row in small.p], bx, y + 162, 4)
        n = len(set(c for row in ic for c in row if c[3]))
        cv.text("%d COULEURS" % n, bx, y + 236, DIM)
    return y + 300 + 24


y = 96
y = block(y, "1. METHODE ACTUELLE DU MOD", "LE MODELE 3D DU JEU RENDU EN 128 PX, REDUIT A 32, CONTOUR GRIS-BLEU (40,44,58) : EXACTEMENT MAKE_ASSETS.PY (L'ICONE A EST REFAITE A L'IDENTIQUE, 0 PIXEL DIFFERENT).",
          [A] + modm)
y = block(y, "2. RETOUCHEE (APLATS)", "MEME VUE ET MEME CONTOUR, MAIS CHAQUE PIXEL PREND LE TON DE SA MATIERE (4 NACRES, 3 CUIVRES, VITRE A SPIRES, CRISTAL) ; PIECES FINES GROSSIES POUR L'ICONE SEULEMENT.",
          [None] + ret)


def inventory(x, y, rows, row_h, width, title):
    tex = min(row_h - 2, 32)
    head = 22
    Hh = 20 + head + len(rows) * row_h + 6
    cv.rect(x - 10, y - 10, width + 20, Hh + 20, (64, 74, 52))
    cv.rect(x, y, width, Hh, (0, 0, 0), 0.5)
    cv.rect(x, y, width, 20, (28, 28, 28), 0.9)
    cv.text(title, x + 6, y + 6, (220, 220, 220))
    hy = y + 20
    cv.rect(x, hy, width, head, (40, 40, 40), 0.9)
    cv.text("TYPE", x + 46, hy + 8, (200, 200, 200))
    cv.text("CATEGORIE", x + width - 150, hy + 8, (200, 200, 200))
    col2 = x + 40
    for i, (ic, name, cat) in enumerate(rows):
        ry = hy + head + i * row_h
        if i % 2: cv.rect(col2, ry, width - 40, row_h, (255, 255, 255), 0.02)
        else: cv.rect(col2, ry, width - 40, row_h, (0, 0, 0), 0.2)
        ix = col2 - tex - (row_h - tex) // 2; iy = ry + (row_h - tex) // 2
        if tex == 32: cv.paste(ic, ix, iy, 1)
        else: cv.paste_scaled(ic, ix, iy, tex)
        cv.text(name, col2 + 8, ry + (row_h - 7) // 2, (215, 215, 215))
        cv.text(cat, x + width - 150, ry + (row_h - 7) // 2, (153, 153, 204))
    cv.border(x, y, width, Hh, (90, 90, 90))


cv.text("3. DANS UN INVENTAIRE IMITE (FOND NOIR A 50 % SUR DE L'HERBE ; AUTRES OBJETS : ICONES DU MOD)", 24, y, TXT, 2)
y += 34
for k, (lab, ics) in enumerate((("METHODE DU MOD", modm), ("RETOUCHEE", ret))):
    rows = [(A, "PISTOLET A RAYONS RETRO", "ARME")] + [(ic, "PISTOLET DE POLITESSE V%d" % (i + 1), "ARME") for i, ic in enumerate(ics)] + [(CELL, "CELLULE D'ENERGIE", "MUNITIONS"), (MAG, "RECITS PALPITANTS VOL. 1", "LITTERATURE")]
    x = 34 + k * 790
    inventory(x, y, rows, 34, 360, lab + " - ZOOM (32 PX)")
    inventory(x + 380, y, rows, 18, 360, lab + " - DEFAUT (16 PX)")
out = R + "/planches/P2_pistolet_icones.png"
cv.save(out); print(out)
