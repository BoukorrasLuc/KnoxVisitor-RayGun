"""Icône 32 x 32 d'un pistolet rendu depuis son modèle 3D : exactement la méthode de make_assets.py du mod
(gun_view, rendu 4x avec preview_model.render, réduction pondérée par l'opacité, seuil d'alpha 110, contour 1 px
gris-bleu (40, 44, 58)). preview_model.py est importé (lecture seule) depuis le dossier du mod.
    python3 -I -B icone_pistolet.py <modele.x> <texture.png> <sortie.png> [dossier du dépôt KnoxVisitor-RayGun]"""
import os, sys, struct, zlib
x, tex, out = sys.argv[1:4]
repo = sys.argv[4] if len(sys.argv) > 4 else os.path.expanduser("~/Documents/Dev/Repo/Projet/KnoxVisitor-RayGun")
sys.path.insert(0, repo)
from preview_model import parse_x, read_png, render, rot, mul, apply  # noqa: E402

OUT = (40, 44, 58, 255)
SENTINEL = (255, 0, 254)


def gun_view(angle=-32.0, pitch=18.0, yaw=-14.0):
    side = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
    v = mul(side, mul(rot("y", pitch), rot("z", yaw)))
    return mul(rot("z", angle), v)


def render_gun(size, view, fill=0.92):
    mesh = parse_x(x)
    t = read_png(tex)
    pts = [apply(view, p) for p in mesh[0]]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    ext = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, size * fill / span)
    img = render(mesh, t, view, size, ext, bg=SENTINEL)
    return [[(0, 0, 0, 0) if c == SENTINEL else c + (255,) for c in row] for row in img]


def downscale(img, k):
    n = len(img) // k
    out = []
    for y in range(n):
        row = []
        for x_ in range(n):
            acc = [0, 0, 0]; a = 0
            for j in range(k):
                for i in range(k):
                    p = img[y * k + j][x_ * k + i]
                    if p[3]:
                        a += p[3]
                        for c in range(3):
                            acc[c] += p[c] * p[3]
            if a == 0:
                row.append((0, 0, 0, 0))
            else:
                alpha = a // (k * k)
                row.append(tuple(acc[c] // a for c in range(3)) + ((255 if alpha > 110 else 0),))
        out.append(row)
    return out


def rgba_outline(img, color=OUT):
    h, w = len(img), len(img[0])
    o = [row[:] for row in img]
    for y in range(h):
        for x_ in range(w):
            if img[y][x_][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x_ + dx, y + dy
                    if 0 <= xx < w and 0 <= yy < h and img[yy][xx][3]:
                        o[y][x_] = color
                        break
    return o


def write_png(path, img):
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


size, k = 32, 4
pitch = float(sys.argv[5]) if len(sys.argv) > 5 else 18.0
write_png(out, rgba_outline(downscale(render_gun(size * k, gun_view(pitch=pitch), fill=0.88), k)))
print("ok", out)
