"""Image du README (0.3.0) : le pistolet à rayons (la copie rouge) et le pistolet de politesse (l'original « Goutte »),
côte à côte, à la même échelle, vus de trois quarts, sur fond transparent (lisible sur les thèmes clair et sombre).
Lit les modèles .x et les textures du mod ; aucun fichier du jeu. Python standard.
    python3 -I -B docs/outils/visuels/rendu_deux_pistolets.py <dossier media du mod> <sortie.png>"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rendu3d import Mesh, render, bounds, three_quarter, write_png  # noqa: E402

MEDIA, OUT = sys.argv[1], sys.argv[2]
GUNS = [("RayGun.x", "RayGun.png"), ("CourtesyPistol.x", "CourtesyPistol.png")]
CELL_W, CELL_H, GAP, FILL = 520, 400, 40, 0.92

meshes = [Mesh.from_x(os.path.join(MEDIA, "models_X", "RetroRayGun", x),
                      os.path.join(MEDIA, "textures", "RetroRayGun", t)) for x, t in GUNS]
view = three_quarter()
boxes = [bounds([m], view) for m in meshes]
# une seule échelle pour les deux armes : la plus grande remplit sa case
span = max(max((b[1] - b[0]) / CELL_W, (b[3] - b[2]) / CELL_H) for b in boxes)
scale = FILL / span
imgs = [render([m], view, CELL_W, CELL_H, scale, ((b[0] + b[1]) / 2, (b[2] + b[3]) / 2, 0.0), ss=3)
        for m, b in zip(meshes, boxes)]

W = 2 * CELL_W + GAP
canvas = [[(0, 0, 0, 0)] * W for _ in range(CELL_H)]
for i, img in enumerate(imgs):
    ox = i * (CELL_W + GAP)
    for y, row in enumerate(img):
        canvas[y][ox:ox + CELL_W] = row

# rogne les bords vides (garde 8 px)
ys = [y for y, row in enumerate(canvas) if any(px[3] for px in row)]
xs = [x for x in range(W) if any(canvas[y][x][3] for y in ys)]
y0, y1 = max(0, ys[0] - 8), min(CELL_H, ys[-1] + 9)
x0, x1 = max(0, xs[0] - 8), min(W, xs[-1] + 9)
write_png(OUT, [row[x0:x1] for row in canvas[y0:y1]])
print("ok", OUT, x1 - x0, "x", y1 - y0)
