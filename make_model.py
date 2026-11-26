"""Génère le modèle 3D du pistolet à rayons : un fichier DirectX .x et sa texture (Python standard).
Usage : python3 -I make_model.py <dossier .../Contents/mods/RetroRayGun/42>

Repère = celui du pistolet M9 du jeu (models_X/weapons/firearm/M9_Pistol.x), pour pouvoir reprendre
ses points d'attache (main, sol, bouche du canon) sans les régler à la main :
  +Y = vers l'avant (canon), +Z = vers le BAS (crosse), X = sur les côtés. Unités : mètres.
  La crosse est au même endroit que celle du M9 ; l'axe du canon est à z = AXIS_Z.

La texture est une palette : 8 colonnes de 16 px, une par matière. Chaque colonne est un dégradé
vertical, et chaque sommet prend la ligne qui correspond à l'orientation de sa face (vers le haut =
haut de la colonne). Ça imite un reflet chromé sans dessiner de texture. Le jeu lit v = 0 en haut
de l'image (vérifié en rendant le M9 avec preview_model.py)."""
import math, os, struct, sys, zlib

AXIS_Z = -0.026   # hauteur de l'axe du canon (M9 : -0.028)
SEG = 16          # nombre de côtés des pièces rondes
MUZZLE_Y = 0.147  # bout du canon (point d'attache « muzzle »)

# ---------------------------------------------------------------- palette
MATERIALS = {
    "chrome":   [(0, (250, 252, 255)), (0.35, (206, 213, 226)), (0.5, (118, 126, 144)), (0.56, (168, 160, 150)), (1, (92, 90, 96))],
    "gunmetal": [(0, (150, 156, 172)), (0.5, (78, 84, 100)), (1, (42, 45, 56))],
    "red":      [(0, (255, 120, 100)), (0.4, (214, 52, 44)), (1, (116, 22, 20))],
    "darkred":  [(0, (176, 52, 46)), (1, (78, 16, 16))],
    "glow":     [(0, (226, 255, 206)), (0.5, (140, 255, 110)), (1, (60, 205, 80))],
    "core":     [(0, (246, 255, 232)), (1, (210, 255, 190))],
    "black":    [(0, (84, 84, 96)), (1, (22, 22, 28))],
    "brass":    [(0, (255, 236, 160)), (0.5, (205, 160, 70)), (1, (110, 80, 30))],
}
COLUMN = {name: i for i, name in enumerate(MATERIALS)}
TEX = 128
COLW = TEX // len(MATERIALS)


def gradient(stops, t):
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0) if t1 > t0 else 0
            return tuple(round(c0[i] + (c1[i] - c0[i]) * k) for i in range(3))
    return stops[-1][1]


def texture():
    img = [[None] * TEX for _ in range(TEX)]
    for name, stops in MATERIALS.items():
        x0 = COLUMN[name] * COLW
        for y in range(TEX):
            c = gradient(stops, y / (TEX - 1)) + (255,)
            for x in range(x0, x0 + COLW):
                img[y][x] = c
    return img


# ---------------------------------------------------------------- géométrie
V, MAT, F = [], [], []  # sommets, matière de chaque sommet, triangles


def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def centroid(pts): return tuple(sum(p[i] for p in pts) / len(pts) for i in range(3))
def same(ring): return max(math.dist(p, ring[0]) for p in ring) < 1e-9


def add(verts, tris, mat):
    """Ajoute une pièce fermée. Les faces sont retournées si besoin pour pointer vers l'extérieur
    (volume signé positif, comme le M9)."""
    tris = [t for t in tris if math.dist((0, 0, 0), cross(sub(verts[t[1]], verts[t[0]]), sub(verts[t[2]], verts[t[0]]))) > 1e-12]
    vol = sum(dot(verts[a], cross(verts[b], verts[c])) for a, b, c in tris)
    if vol < 0:
        tris = [(a, c, b) for a, b, c in tris]
    base = len(V)
    V.extend(verts)
    MAT.extend([mat] * len(verts))
    F.extend((a + base, b + base, c + base) for a, b, c in tris)


def loft(rings, mat, smooth=True, caps=(True, True)):
    """Relie des anneaux de points (même nombre de points chacun). smooth : arêtes adoucies entre
    anneaux ; sinon chaque tranche a ses propres sommets (arêtes vives). Un anneau réduit à un point
    devient un pôle. Les extrémités sont fermées par des disques plats."""
    verts, tris = [], []
    n = len(rings[0])

    def ids(ring):
        if same(ring):
            verts.append(ring[0])
            return [len(verts) - 1] * n
        verts.extend(ring)
        return list(range(len(verts) - n, len(verts)))

    if smooth:
        idx = [ids(r) for r in rings]
        bands = list(zip(idx, idx[1:]))
    else:
        bands = [(ids(rings[i]), ids(rings[i + 1])) for i in range(len(rings) - 1)]
    for A, B in bands:
        for k in range(n):
            a0, a1, b0, b1 = A[k], A[(k + 1) % n], B[k], B[(k + 1) % n]
            tris += [(a0, a1, b1), (a0, b1, b0)]
    for end, ring in ((0, rings[0]), (1, rings[-1])):
        if caps[end] and not same(ring):
            c = len(verts)
            verts.append(centroid(ring))
            verts.extend(ring)
            for k in range(n):
                p, q = c + 1 + k, c + 1 + (k + 1) % n
                tris.append((c, q, p) if end == 0 else (c, p, q))
    add(verts, tris, mat)


def ring_y(y, r, rx=1.0, cx=0.0, cz=AXIS_Z, n=SEG):
    """Anneau perpendiculaire à l'axe du canon (axe Y)."""
    return [(cx + r * rx * math.cos(2 * math.pi * k / n), y, cz + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def revolve(profile, mat, smooth=False, rx=1.0):
    """Pièce ronde autour de l'axe du canon ; profile = [(y, rayon), ...] de l'arrière vers l'avant."""
    loft([ring_y(y, r, rx) for y, r in profile], mat, smooth)


def ellipsoid(center, ry, r, mat, rx=1.0, rings=12):
    cx, cy, cz = center
    prof = []
    for i in range(rings + 1):
        a = math.pi * i / rings
        prof.append((cy - ry * math.cos(a), r * math.sin(a)))
    loft([ring_y(y, rr, rx, cx, cz) for y, rr in prof], mat, smooth=True)


def slab(poly, half, mat, x=0.0):
    """Plaque plate (aileron, détente) : polygone dans le plan (y, z), épaisseur 2*half selon X."""
    n = len(poly)
    front = [(x + half, y, z) for y, z in poly]
    back = [(x - half, y, z) for y, z in poly]
    verts, tris = [], []
    for pts, rev in ((front, False), (back, True)):
        c = len(verts)
        verts.append(centroid(pts))
        verts.extend(pts)
        for k in range(n):
            p, q = c + 1 + k, c + 1 + (k + 1) % n
            tris.append((c, q, p) if rev else (c, p, q))
    for k in range(n):  # tranche : 4 sommets par côté pour garder l'arête vive
        f0, f1, b0, b1 = front[k], front[(k + 1) % n], back[k], back[(k + 1) % n]
        s = len(verts)
        verts += [f0, f1, b0, b1]
        tris += [(s + 1, s, s + 2), (s + 1, s + 2, s + 3)]
    add(verts, tris, mat)


def grip_ring(z, yc, hy, hx, n=SEG, p=3.0):
    """Section horizontale de la crosse : rectangle aux coins arrondis (superellipse)."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * (k + 0.5) / n
        c, s = math.cos(a), math.sin(a)
        pts.append((hx * math.copysign(abs(c) ** (2 / p), c), yc + hy * math.copysign(abs(s) ** (2 / p), s), z))
    return pts


def build():
    # crosse rouge, inclinée vers l'arrière comme celle du M9 ; le haut est caché dans le corps
    def grip_at(z, grow=0.0):
        t = (z + 0.020) / 0.076
        return grip_ring(z, 0.027 + (0.0145 - 0.027) * t, 0.0165 + 0.001 * t + grow, 0.0080 + 0.0012 * t + grow)
    loft([grip_at(z) for z in (-0.020, 0.010, 0.050)], "red", smooth=True)
    for z in (0.014, 0.027, 0.040):  # trois bagues de prise en main
        loft([grip_at(z - 0.0022, 0.0004), grip_at(z - 0.0016, 0.0009), grip_at(z + 0.0016, 0.0009), grip_at(z + 0.0022, 0.0004)], "darkred", smooth=False)
    loft([grip_at(0.048, 0.0006), grip_at(0.050, 0.0012), grip_at(0.058, 0.0012), grip_at(0.060, 0.0)], "chrome", smooth=False)  # talon

    # dôme arrière chromé + deux voyants verts
    ellipsoid((0.0, 0.010, AXIS_Z), 0.024, 0.019, "chrome", rx=0.78)
    for side in (-1, 1):
        ellipsoid((side * 0.0136, 0.010, AXIS_Z), 0.0042, 0.0042, "glow", rings=8)

    # aileron supérieur, incliné vers l'arrière
    slab([(-0.004, -0.036), (0.026, -0.036), (0.005, -0.056), (-0.013, -0.061)], 0.0016, "red")

    # collier rouge, canon chromé, bagues sombres
    revolve([(0.029, 0.0125), (0.031, 0.0180), (0.039, 0.0180), (0.041, 0.0125)], "red")
    revolve([(0.040, 0.0095), (0.100, 0.0095), (0.106, 0.0070)], "chrome")
    for y in (0.058, 0.078):
        revolve([(y - 0.0022, 0.0098), (y - 0.0016, 0.0113), (y + 0.0016, 0.0113), (y + 0.0022, 0.0098)], "gunmetal")

    # aileron inférieur et détente
    slab([(0.064, -0.019), (0.098, -0.019), (0.087, -0.008), (0.068, -0.001)], 0.0015, "red")
    slab([(0.049, -0.016), (0.0555, -0.016), (0.0525, 0.002), (0.047, 0.003)], 0.0022, "gunmetal")

    # émetteur : trois disques rouges de plus en plus petits sur une tige chromée
    revolve([(0.104, 0.0064), (0.133, 0.0064)], "chrome")
    for y0, y1, r in ((0.106, 0.1125, 0.021), (0.1160, 0.1215, 0.0158), (0.1250, 0.1300, 0.0110)):
        revolve([(y0, 0.006), (y0 + 0.0008, r), (y1 - 0.0008, r), (y1, 0.006)], "red")
    revolve([(0.132, 0.0066), (0.139, 0.0042)], "chrome")
    ellipsoid((0.0, MUZZLE_Y - 0.0054, AXIS_Z), 0.0054, 0.0054, "glow", rings=8)


def normals():
    acc = [[0.0, 0.0, 0.0] for _ in V]
    for a, b, c in F:
        n = cross(sub(V[b], V[a]), sub(V[c], V[a]))  # longueur = 2 x aire : pondération par l'aire
        for i in (a, b, c):
            for k in range(3):
                acc[i][k] += n[k]
    out = []
    for n in acc:
        l = math.sqrt(dot(n, n))
        out.append(tuple(c / l for c in n) if l > 0 else (0.0, 0.0, -1.0))
    return out


def write_x(path, N, UV, name="RayGun"):
    L = ["xof 0303txt 0032"]
    L += TEMPLATES.strip("\n").split("\n")
    L += ["", f"Material {name}_Material {{", " 1.000000;1.000000;1.000000;1.000000;;", " 9.999999;",
          " 0.000000;0.000000;0.000000;;", " 0.000000;0.000000;0.000000;;", "", " TextureFilename {",
          f'  "{name}.png";', " }", "}", "", f"Frame {name} {{", " ", "", " FrameTransformMatrix {",
          "  1.000000,0.000000,0.000000,0.000000,0.000000,1.000000,0.000000,0.000000,0.000000,0.000000,1.000000,0.000000,0.000000,0.000000,0.000000,1.000000;;",
          " }", "", f" Mesh {name} {{", f"  {len(V)};"]
    def rows(items, fmt, indent):
        return [indent + fmt(it) + (";;" if i == len(items) - 1 else ";,") for i, it in enumerate(items)]
    f6 = lambda t: ";".join(f"{c:.6f}" for c in t)
    tri = lambda t: "3;" + ",".join(str(i) for i in t)
    L += rows(V, f6, "  ")
    L += [f"  {len(F)};"] + rows(F, tri, "  ")
    L += ["", "  MeshNormals {", f"   {len(N)};"] + rows(N, f6, "   ")
    L += [f"   {len(F)};"] + rows(F, tri, "   ") + ["  }"]
    L += ["", "  MeshMaterialList {", "   1;", f"   {len(F)};"]
    L += ["   0" + (";" if i == len(F) - 1 else ",") for i in range(len(F))]
    L += [f"   {{ {name}_Material }}", "  }"]
    L += ["", "  MeshTextureCoords c1 {", f"   {len(UV)};"] + rows(UV, f6, "   ") + ["  }", " }", "}", ""]
    with open(path, "w", newline="\n") as f:
        f.write("\n".join(L))


def write_png(path, img):
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


# Définitions standard du format DirectX .x (identiques à celles des modèles du jeu).
TEMPLATES = """
template ColorRGBA {
 <35ff44e0-6c7c-11cf-8f52-0040333594a3>
 FLOAT red;
 FLOAT green;
 FLOAT blue;
 FLOAT alpha;
}

template ColorRGB {
 <d3e16e81-7835-11cf-8f52-0040333594a3>
 FLOAT red;
 FLOAT green;
 FLOAT blue;
}

template Material {
 <3d82ab4d-62da-11cf-ab39-0020af71e433>
 ColorRGBA faceColor;
 FLOAT power;
 ColorRGB specularColor;
 ColorRGB emissiveColor;
 [...]
}

template TextureFilename {
 <a42790e1-7810-11cf-8f52-0040333594a3>
 STRING filename;
}

template Frame {
 <3d82ab46-62da-11cf-ab39-0020af71e433>
 [...]
}

template Matrix4x4 {
 <f6f23f45-7686-11cf-8f52-0040333594a3>
 array FLOAT matrix[16];
}

template FrameTransformMatrix {
 <f6f23f41-7686-11cf-8f52-0040333594a3>
 Matrix4x4 frameMatrix;
}

template Vector {
 <3d82ab5e-62da-11cf-ab39-0020af71e433>
 FLOAT x;
 FLOAT y;
 FLOAT z;
}

template MeshFace {
 <3d82ab5f-62da-11cf-ab39-0020af71e433>
 DWORD nFaceVertexIndices;
 array DWORD faceVertexIndices[nFaceVertexIndices];
}

template Mesh {
 <3d82ab44-62da-11cf-ab39-0020af71e433>
 DWORD nVertices;
 array Vector vertices[nVertices];
 DWORD nFaces;
 array MeshFace faces[nFaces];
 [...]
}

template MeshNormals {
 <f6f23f43-7686-11cf-8f52-0040333594a3>
 DWORD nNormals;
 array Vector normals[nNormals];
 DWORD nFaceNormals;
 array MeshFace faceNormals[nFaceNormals];
}

template MeshMaterialList {
 <f6f23f42-7686-11cf-8f52-0040333594a3>
 DWORD nMaterials;
 DWORD nFaceIndexes;
 array DWORD faceIndexes[nFaceIndexes];
 [Material <3d82ab4d-62da-11cf-ab39-0020af71e433>]
}

template Coords2d {
 <f6f23f44-7686-11cf-8f52-0040333594a3>
 FLOAT u;
 FLOAT v;
}

template MeshTextureCoords {
 <f6f23f40-7686-11cf-8f52-0040333594a3>
 DWORD nTextureCoords;
 array Coords2d textureCoords[nTextureCoords];
}
"""


def main():
    v42 = sys.argv[1]
    build()
    N = normals()
    # u = centre de la colonne de la matière ; v = orientation (normale vers le haut, z < 0, = haut)
    UV = [((COLUMN[m] + 0.5) / len(MATERIALS), 0.03 + 0.94 * (n[2] + 1) / 2) for m, n in zip(MAT, N)]
    mdir = os.path.join(v42, "media", "models_X", "RetroRayGun")
    tdir = os.path.join(v42, "media", "textures", "RetroRayGun")
    os.makedirs(mdir, exist_ok=True)
    os.makedirs(tdir, exist_ok=True)
    write_x(os.path.join(mdir, "RayGun.x"), N, UV)
    write_png(os.path.join(tdir, "RayGun.png"), texture())
    ys = [p[1] for p in V]; zs = [p[2] for p in V]; xs = [p[0] for p in V]
    print(f"ok : {len(V)} sommets, {len(F)} triangles ; x {min(xs):+.4f}..{max(xs):+.4f}  y {min(ys):+.4f}..{max(ys):+.4f}  z {min(zs):+.4f}..{max(zs):+.4f}")


if __name__ == "__main__":
    main()
