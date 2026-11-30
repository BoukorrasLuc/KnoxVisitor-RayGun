"""Plan du site du crash pour le README (0.3.0), étape 2 : dessine, vu de dessus, ce que plan_site.lua a relevé en
faisant tourner la construction du mod (1 carré = 1 case du jeu, nord en haut). Python standard, aucune image du jeu.
    lua docs/outils/visuels/plan_site.lua <dossier media du mod> > site.txt
    python3 -I -B docs/outils/visuels/plan_site.py site.txt <sortie.png>"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toile import Toile  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
R = 14                    # le site occupe -14..14 autour du centre (Site.R du mod)
K = 22                    # pixels par case
M = 28                    # marge
GRID = (2 * R + 1) * K
LEG_W = 330
W, H = M + GRID + M + LEG_W, M + 30 + GRID + M + 10

BG = (238, 234, 222)
GRASS, GRASS2 = (150, 168, 112), (143, 161, 106)
ASH, SCORCH = (58, 56, 54), (104, 88, 70)
TARP, TARP_D = (128, 122, 78), (88, 84, 52)
TENT, TENT_D = (78, 104, 60), (52, 72, 40)
CRATE, CRATE_D = (112, 110, 64), (70, 68, 38)
K7 = (60, 200, 90)
WIRE = (40, 40, 44)
SAND = (200, 178, 122)
BARREL = (54, 84, 48)
LIGHT = (236, 214, 90)
BED, SHEET = (196, 196, 200), (250, 250, 250)
CONE, BLOCK = (232, 120, 40), (240, 240, 240)
LOG = (120, 82, 46)
METAL = (196, 204, 212)
TXT, DIM = (30, 30, 30), (90, 90, 90)

tiles, items, zombies, k7 = defaultdict(list), defaultdict(list), [], None
for line in open(SRC, encoding="utf-8"):
    p = line.split()
    if not p:
        continue
    if p[0] == "T":
        tiles[(int(p[1]), int(p[2]))].append(p[3])
    elif p[0] in ("I", "S"):
        items[(int(p[1]), int(p[2]))].append(p[3])
    elif p[0] == "Z":
        zombies.append((int(p[1]), int(p[2]), p[3]))
    elif p[0] == "K":
        k7 = (int(p[1]), int(p[2]))

cv = Toile(W, H, BG)
gx, gy = M, M + 30


def cell(dx, dy):
    return gx + (dx + R) * K, gy + (dy + R) * K


cv.text("SITE DU CRASH - VU DE DESSUS - NORD EN HAUT - 1 CARRE = 1 CASE", M, M - 6, TXT, 2)
for dy in range(-R, R + 1):
    for dx in range(-R, R + 1):
        x, y = cell(dx, dy)
        cv.rect(x, y, K, K, GRASS if (dx + dy) % 2 else GRASS2)

for (dx, dy), names in tiles.items():
    x, y = cell(dx, dy)
    for n in names:
        if n == "floors_burnt_01_1":
            cv.rect(x, y, K, K, ASH)
        elif n.startswith("floors_burnt_01_"):
            cv.rect(x, y, K, K, SCORCH)
for (dx, dy), names in tiles.items():
    x, y = cell(dx, dy)
    for n in names:
        if n.startswith("camping_03_"):                       # abris en bâche : l'épave
            cv.rect(x, y, K, K, TARP); cv.border(x, y, K, K, TARP_D)
        elif n.startswith("camping_04_"):                     # tentes vertes
            cv.rect(x, y, K, K, TENT); cv.border(x, y, K, K, TENT_D)
        elif n in ("location_military_generic_01_0", "location_military_generic_01_1"):
            cv.rect(x + 2, y + 2, K - 4, K - 4, CRATE); cv.border(x + 2, y + 2, K - 4, K - 4, CRATE_D)
        elif n.startswith("location_military_generic_01_"):   # fûts
            cv.rect(x + 6, y + 6, K - 12, K - 12, BARREL)
        elif n == "fencing_01_21":                            # barbelés, bord nord de la case
            cv.rect(x, y, K, 3, WIRE)
        elif n == "fencing_01_20":                            # barbelés, bord ouest de la case
            cv.rect(x, y, 3, K, WIRE)
        elif n == "carpentry_02_15":                          # sacs de sable, côté sud
            cv.rect(x, y + K - 8, K, 8, SAND)
        elif n == "carpentry_02_13":                          # côté nord
            cv.rect(x, y, K, 8, SAND)
        elif n == "carpentry_02_12":                          # côté ouest
            cv.rect(x, y, 8, K, SAND)
        elif n == "carpentry_02_14":                          # côté est
            cv.rect(x + K - 8, y, 8, K, SAND)
        elif n.startswith("lighting_outdoor_01_"):            # projecteurs éteints
            cv.rect(x + 5, y + 5, K - 10, K - 10, LIGHT); cv.border(x + 5, y + 5, K - 10, K - 10, TXT)
        elif n.startswith("location_community_medical_01_"):  # brancard
            cv.rect(x + 3, y + 1, K - 6, K - 2, BED)
        elif n.startswith("construction_01_"):                # barrage routier
            cv.rect(x, y + 7, K, 8, BLOCK)
            for i in range(0, K, 6):
                cv.rect(x + i, y + 7, 3, 8, CONE)
        elif n.startswith("street_decoration_01_"):           # cônes
            cv.rect(x + 8, y + 6, 6, 12, CONE)

for (dx, dy), names in items.items():
    x, y = cell(dx, dy)
    for i, n in enumerate(names):
        if n == "Base.Log":
            cv.rect(x + 2, y + 9, K - 4, 5, LOG)
        elif n == "Base.Sheet":
            cv.rect(x + 4, y + 3, K - 8, K - 6, SHEET)
        else:                                                 # débris de métal, fil, bâche roulée
            cv.rect(x + 7 + 3 * i, y + 7, 7, 7, METAL); cv.border(x + 7 + 3 * i, y + 7, 7, 7, DIM)

if k7:
    x, y = cell(*k7)
    for t in range(3):
        cv.border(x - 1 - t, y - 1 - t, K + 2 + 2 * t, K + 2 + 2 * t, K7)
    lx0 = x + 2 * K + 4                                     # à droite de la 2e caisse
    cv.rect(lx0 - 3, y + 2, 44, 18, BG); cv.border(lx0 - 3, y + 2, 44, 18, K7)
    cv.text("K-7", lx0, y + 5, (20, 90, 40), 2)

cv.border(gx - 1, gy - 1, GRID + 2, GRID + 2, DIM)

# légende
lx, ly = gx + GRID + M, gy
rows = [
    ((58, 56, 54), "CRATERE (CENDRES)"), (SCORCH, "SOL BRULE, SILLON VENU DU NORD-OUEST"),
    (TARP, "EPAVE SOUS LES BACHES"), (METAL, "DEBRIS DE METAL, FIL"), (LOG, "ARBRES COUCHES (BUCHES)"),
    (WIRE, "BARBELES DU CORDON (TROUS)"), (SAND, "SACS DE SABLE"), (TENT, "3 TENTES DE L'ARMEE"),
    (CRATE, "3 CAISSES DE L'ARMEE"), (K7, "CAISSE PIECE A CONVICTION K-7"), (BARREL, "FUTS"),
    (LIGHT, "PROJECTEURS ETEINTS"), (BED, "BRANCARD SOUS UN DRAP"), (CONE, "BARRAGE ET CONES (ENTREE SUD)"),
]
for c, label in rows:
    cv.rect(lx, ly, 16, 16, c); cv.border(lx, ly, 16, 16, DIM)
    cv.text(label, lx + 24, ly + 4, TXT, 1)
    ly += 26
ly += 10
for line in ("K-7 : CELLULES, CARNET DE BORD, BADGE ; LE PISTOLET", "DE POLITESSE ARRIVE QUAND ON EST A 3 CASES",
             "", "+ %d ZOMBIES EN TENUE, PLACES AU HASARD" % len(zombies), "  AUTOUR DU CENTRE (OPTION)", "",
             "ENTREE : AU SUD, ENTRE LES SACS DE SABLE", "", "DESSINE PAR PLAN_SITE.PY A PARTIR DU",
             "CODE DU MOD (RRG_SITESERVER.LUA)"):
    cv.text(line, lx, ly, DIM if line.startswith(("DESSINE", "CODE")) else TXT, 1)
    ly += 14

cv.save(OUT)
print("ok", OUT, W, "x", H)
