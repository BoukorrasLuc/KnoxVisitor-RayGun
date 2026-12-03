"""Knox Retro Ray Gun 0.5.0 : icônes 32 x 32 du pistolet de 1954 et images du README, à partir des rendus de
pistolet1954.py (dev/blender/rendus/). Lancé dans Blender pour avoir numpy :

    blender -b --factory-startup -P dev/blender/pistolet1954_images.py

Écrit :
  mod/.../media/textures/Item_RRG_RayPistol1954Unfinished.png, Item_RRG_RayPistol1954.png   (icônes du jeu)
  docs/images/rendu_pistolet1954.png       les deux états debout 3/4, caméra du jeu (gros plans), fond transparent
  docs/images/pistolet1954_au_sol.png      les deux états posés au sol, côté droit en l'air, avec leur ombre
  dev/blender/rendus/*_icone_x8.png        icônes agrandies 8 fois (contrôle)
Les icônes agrandies du README (docs/images/icone_pistolet1954*.png) sont faites ensuite par png_tools.py du skill
pz-mod-docs (voir le README, « Pour développer »).

Icône (style-pz.md § 6) : rendu 512 px réduit par moyenne de surface, alpha tout ou rien, lissage qui garde les bords
(filtre bilatéral : les aplats des icônes du jeu au lieu du grain de la texture), 9 couleurs, contour sombre de 1 px,
lumière d'en haut à gauche. Retouche à la main, écrite ici pour être refaite à l'identique : les deux
supports d'amplis sont dessinés pixel par pixel à l'endroit du masque (inachevé : coupelle claire, creux sombre ;
terminé : ampli sombre au bord clair), sinon ils se perdent à 32 px.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "p1954"))
import pngio  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
MEDIA = os.path.join(ROOT, "mod", "Contents", "mods", "RetroRayGun", "42", "media")
REN = os.path.join(HERE, "rendus")
DOC = os.path.join(ROOT, "docs", "images")
ETATS = (("RayPistol1954Unfinished", False), ("RayPistol1954", True))


def load(p):
    return pngio.read(p).astype(np.float32)


def _wmat(n_in, n_out):
    W = np.zeros((n_out, n_in), np.float32)
    s = n_in / n_out
    for i in range(n_out):
        a, b = i * s, (i + 1) * s
        for j in range(int(np.floor(a)), min(n_in, int(np.ceil(b)))):
            W[i, j] = max(0.0, min(b, j + 1) - max(a, j))
        W[i] /= W[i].sum()
    return W


def resize(img, W, H):
    """Réduction par moyenne de surface (alpha prémultiplié)."""
    h, w = img.shape[:2]
    a = img[..., 3:4] / 255.0
    pre = np.concatenate([img[..., :3] * a, a * 255.0], 2)
    out = np.einsum("ij,jkc->ikc", _wmat(h, H), pre)
    out = np.einsum("lk,ikc->ilc", _wmat(w, W), out)
    al = out[..., 3:4] / 255.0
    return np.concatenate([out[..., :3] / np.maximum(al, 1e-5), out[..., 3:4]], 2)


def kmeans(X, k, it=12):
    lum = X @ np.array((0.2126, 0.7152, 0.0722), np.float32)
    C = X[np.argsort(lum)[np.linspace(0, len(X) - 1, k).astype(int)]].copy()
    for _ in range(it):
        lab = ((X[:, None] - C[None]) ** 2).sum(-1).argmin(1)
        for j in range(k):
            if (lab == j).any():
                C[j] = X[lab == j].mean(0)
    return C[lab]


def blobs(mask):
    """Composantes connexes (4-voisins) d'un masque 32 x 32 : liste de listes de (y, x)."""
    seen = np.zeros_like(mask, bool); out = []
    for y0, x0 in zip(*np.nonzero(mask)):
        if seen[y0, x0]:
            continue
        pile, comp = [(y0, x0)], []
        seen[y0, x0] = True
        while pile:
            y, x = pile.pop(); comp.append((y, x))
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < 32 and 0 <= xx < 32 and mask[yy, xx] and not seen[yy, xx]:
                    seen[yy, xx] = True; pile.append((yy, xx))
        out.append(comp)
    return out


def bilateral(rgb, op, sigma=30.0, it=2):
    """Moyenne des voisins 3 x 3 de couleur proche : efface le grain, garde les bords entre matières."""
    for _ in range(it):
        out = rgb.copy()
        for y in range(32):
            for x in range(32):
                if not op[y, x]:
                    continue
                acc = np.zeros(3); w = 0.0
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = y + dy, x + dx
                        if 0 <= yy < 32 and 0 <= xx < 32 and op[yy, xx]:
                            ww = np.exp(-((rgb[yy, xx] - rgb[y, x]) ** 2).sum() / (2 * sigma * sigma))
                            acc += ww * rgb[yy, xx]; w += ww
                out[y, x] = acc / w
        rgb = out
    return rgb


def icon32(src, mask, finished, colours=9):
    s = resize(src, 32, 32)
    op = s[..., 3] >= 0.42 * 255
    rgb = bilateral(s[..., :3] * 1.15, op)
    m = rgb[op].mean(0)
    rgb = (rgb - m) * 1.3 + m
    yy, xx = np.mgrid[0:32, 0:32]
    rgb += (7.0 - 14.0 * (xx + yy) / 62.0)[..., None]          # lumière d'en haut à gauche
    rgb = np.clip(rgb, 0, 255)
    pad3 = np.pad(rgb, ((1, 1), (1, 1), (0, 0)), mode="edge")
    blur = sum(pad3[dy:dy + 32, dx:dx + 32] for dy in range(3) for dx in range(3)) / 9.0
    rgb = np.clip(rgb + 0.2 * (rgb - blur), 0, 255)            # marches de tons nettes, comme les icônes du jeu
    rgb[op] = kmeans(rgb[op], min(colours, int(op.sum())))
    # retouche : les deux supports d'amplis, pixel par pixel, au centre de chaque tache du masque
    mk = (resize(mask, 32, 32)[..., 0] > 0.30 * 255) & op
    for comp in sorted(blobs(mk), key=len, reverse=True)[:2]:
        cy = int(round(sum(p[0] for p in comp) / len(comp)))
        cx = int(round(sum(p[1] for p in comp) / len(comp)))
        for (y, x) in comp:
            rgb[y, x] = (118, 116, 110) if not finished else (98, 96, 92)      # bord : tôle / saladier
        if finished:
            for dy, dx in ((0, 0), (0, -1), (-1, 0), (-1, -1)):              # cône sombre de l'ampli
                if mk[cy + dy, cx + dx]:
                    rgb[cy + dy, cx + dx] = (50, 50, 52)
            rgb[cy - 1, cx - 1] = (68, 68, 70)                               # cache-poussière
        else:
            rgb[cy, cx] = (54, 52, 50)                                       # creux vide de la coupelle
            if mk[cy - 1, cx]:
                rgb[cy - 1, cx] = (150, 148, 140)                            # bord éclairé
    pad = np.pad(op, 1)
    border = op & (~pad[:-2, 1:-1] | ~pad[2:, 1:-1] | ~pad[1:-1, :-2] | ~pad[1:-1, 2:])
    rgb[border] = np.maximum(rgb[border] * 0.30, 0) + np.array((12, 10, 8), np.float32)
    out = np.zeros((32, 32, 4), np.float32)
    out[..., :3] = np.round(rgb); out[..., 3] = op * 255.0
    out[~op, :3] = 0
    return out


def crop(img, margin=12, seuil=6):
    a = img[..., 3] > seuil
    ys, xs = np.nonzero(a)
    y0, y1 = max(0, ys.min() - margin), min(img.shape[0], ys.max() + margin + 1)
    x0, x1 = max(0, xs.min() - margin), min(img.shape[1], xs.max() + margin + 1)
    return img[y0:y1, x0:x1]


def side_by_side(paths, gap=40, seuil=6, largeur=None):
    imgs = [crop(load(p), seuil=seuil) for p in paths]
    if largeur:
        imgs = [resize(i, largeur, int(round(i.shape[0] * largeur / i.shape[1]))) for i in imgs]
    H = max(i.shape[0] for i in imgs)
    W = sum(i.shape[1] for i in imgs) + gap * (len(imgs) - 1)
    out = np.zeros((H, W, 4), np.float32)
    x = 0
    for i in imgs:
        y = (H - i.shape[0]) // 2
        out[y:y + i.shape[0], x:x + i.shape[1]] = i
        x += i.shape[1] + gap
    return out


if __name__ == "__main__":
    os.makedirs(DOC, exist_ok=True)
    for nom, fini in ETATS:
        src = load(os.path.join(REN, nom + "_icone_source.png"))
        msk = load(os.path.join(REN, nom + "_icone_masque.png"))
        ic = icon32(src, msk, fini)
        pngio.write(os.path.join(MEDIA, "textures", "Item_RRG_%s.png" % nom), ic)
        pngio.write(os.path.join(REN, nom + "_icone_x8.png"), pngio.up(ic, 8))
    pngio.write(os.path.join(DOC, "rendu_pistolet1954.png"),
                side_by_side([os.path.join(REN, n + "_gros_plan.png") for n, _ in ETATS], largeur=560))
    # l'ombre au sol s'étale : on coupe là où elle devient presque invisible
    pngio.write(os.path.join(DOC, "pistolet1954_au_sol.png"),
                side_by_side([os.path.join(REN, n + "_sol.png") for n, _ in ETATS], seuil=40))
    print("[pistolet1954_images] fini")
