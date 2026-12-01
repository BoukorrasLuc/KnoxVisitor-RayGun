"""Retro Ray Gun : modèle 3D du pistolet à rayons, version « esprit du jeu » (2026-12-01). Python standard.

    python3 -I -B make_model.py <dossier .../Contents/mods/RetroRayGun/42> [--style=A|B|C] [--sans-icones]
        écrit media/models_X/RetroRayGun/RayGun.x et media/textures/RetroRayGun/RayGun.png (mêmes noms qu'avant),
        et les icônes media/textures/Item_RRG_RayGun.png et Item_RRG_EnergyCell.png (sauf avec --sans-icones)
    python3 -I -B make_model.py --sortie=<dossier> [--style=A|B|C]
        écrit RayGun.x et RayGun.png à plat dans <dossier> (essais)

Style A par défaut : c'est celui du mod depuis la 0.4.1 (choix du joueur du 01/12/2026).

Styles : A « émail passé » (émail rouge 1950 #8a2a22 terni, chromes ternis), B « tôle écaillée » (peinture rouge
qui part en plaques, rouille), C « bakélite » (bakélite brun-rouge marbrée, aluminium brossé).

Même repère et mêmes pièces que l'ancien make_model.py (celui du pistolet 9 mm du jeu, M9_Pistol.x) : +Y avant,
+Z bas, X côtés, mètres ; crosse au même endroit, axe du canon à z = AXIS_Z, bout du canon à y = MUZZLE_Y. Les
points d'attache de RRG_Models.txt (Bip01_Prop2, world, muzzle) restent donc valables tels quels.
Changements : (1) la texture n'est plus une palette de dégradés par normale : chaque pièce a sa carte d'uv à
l'échelle (texkit.py) et la texture est peinte (couleur, usure des arêtes, éclats, crasse dans les creux par
occlusion ambiante, grain) ; (2) maillage allégé : 12 côtés au lieu de 16, bouchons cachés retirés, et les bagues de
la crosse et du canon (moins de 1 mm de relief, invisibles à l'écran) sont peintes au lieu d'être modelées.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import texkit as K  # noqa: E402
from texkit import mix, scale, smoothstep, fbm3, vnoise3, hsh, lum, hexc  # noqa: E402

AXIS_Z = -0.026   # hauteur de l'axe du canon (M9 : -0.028)
MUZZLE_Y = 0.147  # bout du canon (point d'attache « muzzle »)
N = 12            # côtés des pièces rondes (16 avant)
TEX = 128
GRIP_BANDS = (0.014, 0.027, 0.040)   # bagues de prise en main (peintes)
BARREL_BANDS = (0.058, 0.078)        # bagues sombres du canon (peintes)


def grip_ring(z, yc, hy, hx, n=12, p=3.0):
    pts = []
    for k in range(n):
        a = 2 * math.pi * (k + 0.5) / n
        c, s = math.cos(a), math.sin(a)
        pts.append((hx * math.copysign(abs(c) ** (2 / p), c), yc + hy * math.copysign(abs(s) ** (2 / p), s), z))
    return pts


def grip_at(z, grow=0.0):
    t = (z + 0.020) / 0.076
    return grip_ring(z, 0.027 + (0.0145 - 0.027) * t, 0.0165 + 0.001 * t + grow, 0.0080 + 0.0012 * t + grow)


def geometry():
    m = K.Model()
    ax = (0.0, AXIS_Z)
    # crosse (le haut est caché dans le corps, le bas dans le talon)
    m.loft([grip_at(z) for z in (-0.020, 0.010, 0.050)], "peint", "crosse", smooth=True, keep_caps=(True, False))
    m.charts[-1].dens = 1.0
    m.loft([grip_at(0.048, 0.0006), grip_at(0.050, 0.0012), grip_at(0.058, 0.0012), grip_at(0.060, 0.0)], "metal", "talon",
           smooth=False, keep_caps=(False, True))
    # dôme arrière et deux voyants
    m.ellipsoid((0.0, 0.010, AXIS_Z), 0.024, 0.019, "metal", "dome", rings=8, n=N, rx=0.78)
    for side in (-1, 1):
        m.ellipsoid((side * 0.0136, 0.010, AXIS_Z), 0.0042, 0.0042, "verre", "voyant", rings=4, n=8)
    # aileron supérieur
    m.slab([(-0.004, -0.036), (0.026, -0.036), (0.005, -0.056), (-0.013, -0.061)], 0.0016, "peint", "aileron")
    # collier, canon
    m.revolve([(0.029, 0.0125), (0.031, 0.0180), (0.039, 0.0180), (0.041, 0.0125)], "peint", "collier", axis=ax, n=N,
              cap_dens=0.6)
    m.revolve([(0.040, 0.0095), (0.100, 0.0095), (0.106, 0.0070)], "metal", "canon", axis=ax, n=N, keep_caps=(False, False))
    # aileron inférieur et détente
    m.slab([(0.064, -0.019), (0.098, -0.019), (0.087, -0.008), (0.068, -0.001)], 0.0015, "peint", "aileron_bas")
    m.slab([(0.049, -0.016), (0.0555, -0.016), (0.0525, 0.002), (0.047, 0.003)], 0.0022, "sombre", "detente")
    # émetteur : tige, trois disques, pointe, boule
    m.revolve([(0.104, 0.0064), (0.133, 0.0064)], "metal", "tige", axis=ax, n=10, keep_caps=(False, False), dens=0.8)
    for i, (y0, y1, r) in enumerate(((0.106, 0.1125, 0.021), (0.1160, 0.1215, 0.0158), (0.1250, 0.1300, 0.0110))):
        m.revolve([(y0, 0.006), (y0 + 0.0008, r), (y1 - 0.0008, r), (y1, 0.006)], "peint", "disque", axis=ax, n=N,
                  keep_caps=(False, False))
    m.revolve([(0.132, 0.0066), (0.139, 0.0042)], "metal", "pointe", axis=ax, n=10, keep_caps=(False, False), dens=0.8)
    m.ellipsoid((0.0, MUZZLE_Y - 0.0054, AXIS_Z), 0.0054, 0.0054, "verre", "boule", rings=5, n=8)
    return m


# ---------------------------------------------------------------- peinture
STYLES = {
    "A": dict(nom="email passe",
              peint=hexc("8a2a22"), peint_passe=(134, 68, 58), bague=(84, 32, 28), sous=(74, 72, 68), rouille=(96, 62, 44),
              metal=(104, 104, 100), terni=(84, 80, 74), arete=(150, 149, 144), sombre=(56, 57, 59),
              verre=(64, 84, 74), verre_hi=(108, 124, 114), crasse=(46, 39, 33), eclats=0.10, plaques=260),
    "B": dict(nom="tole ecaillee",
              peint=(124, 52, 36), peint_passe=(136, 74, 54), bague=(90, 42, 34), sous=(86, 82, 76), rouille=(102, 62, 38),
              metal=(106, 104, 98), terni=(86, 78, 67), arete=(136, 132, 124), sombre=(64, 56, 50),
              verre=(92, 94, 72), verre_hi=(126, 126, 104), crasse=(50, 40, 31), eclats=0.62, plaques=150),
    "C": dict(nom="bakelite",
              peint=(50, 23, 22), peint_passe=(98, 52, 42), bague=(40, 36, 34), sous=(40, 36, 34), rouille=(88, 64, 48),
              metal=(128, 129, 124), terni=(110, 111, 106), arete=(156, 156, 151), sombre=(44, 40, 37),
              verre=(100, 82, 58), verre_hi=(138, 122, 96), crasse=(48, 41, 36), eclats=0.0, plaques=260),
}


def material_of(T, st):
    """Matière d'un texel : celle de la pièce, sauf les bagues peintes de la crosse et du canon."""
    mat = T.mat
    if T.part == "crosse" and any(abs(T.p[2] - z) < 0.0022 for z in GRIP_BANDS):
        return "bague"
    if T.part == "canon" and any(abs(T.p[1] - y) < 0.0022 for y in BARREL_BANDS):
        return "sombre"
    if st == "C" and T.part == "disque":
        return "metal"
    return mat


def band_edge(T):
    """Distance au bord d'une bague peinte (pour l'ombre du relief disparu)."""
    if T.part == "crosse":
        return min(abs(abs(T.p[2] - z) - 0.0022) for z in GRIP_BANDS)
    if T.part == "canon":
        return min(abs(abs(T.p[1] - y) - 0.0022) for y in BARREL_BANDS)
    return 1.0


def scratch(T, seed, count=5, length=0.006):
    """Rayures fines : quelques segments au hasard dans la carte (coordonnées locales s, t)."""
    best = 1.0
    for i in range(count):
        s0 = hsh(T.chart, i, seed, 1) * 0.06; t0 = hsh(T.chart, i, seed, 2) * 0.06
        a = hsh(T.chart, i, seed, 3) * math.pi
        L = length * (0.4 + hsh(T.chart, i, seed, 4))
        ds, dt = math.cos(a) * L, math.sin(a) * L
        s, t = T.s % 0.06, T.t % 0.06
        u = max(0.0, min(1.0, ((s - s0) * ds + (t - t0) * dt) / (L * L)))
        best = min(best, math.hypot(s - s0 - u * ds, t - t0 - u * dt))
    return best


def sheen(n, k):
    """Reflet peint d'un métal : bande claire à 45° entre le dessus et chaque flanc, bande sombre en dessous ; donne
    les traînées d'un cylindre de métal, que l'arme soit tenue ou couchée sur un flanc."""
    hi = max(smoothstep(0.80, 0.97, (abs(n[0]) - n[2]) * 0.7071), smoothstep(0.85, 0.98, -n[2]) * 0.6)
    lo = smoothstep(0.75, 0.95, (abs(n[0]) + n[2]) * 0.7071)
    return 1.0 + k * hi - 0.7 * k * lo


def paint_texel(T, st):
    S = STYLES[st]
    p, n = T.p, T.n
    mat = material_of(T, st)
    tx = T.texm                                     # taille d'un texel (m)
    up = -n[2]                                      # dessus quand l'arme est tenue
    expo = (1 - T.ao) * (0.55 + 0.45 * max(0.0, up))
    big = fbm3(p[0] * 110, p[1] * 110, p[2] * 110, 11)       # taches de 1 cm
    mid = fbm3(p[0] * 330, p[1] * 330, p[2] * 330, 23)       # taches de 3 mm
    edge = smoothstep(1.1 * tx, 0.15 * tx, T.edge)           # 1 sur l'arête vive (un texel)
    g = (T.rnd - 0.5) * 9                                    # grain ±4,5
    if mat == "peint":
        if st == "C":                               # bakélite marbrée, satinée, arêtes polies par la main
            w = fbm3(p[0] * 80 + 4 * big, p[1] * 80 + 4 * mid, p[2] * 80, 5)
            c = mix(S["peint"], (80, 37, 32), smoothstep(0.36, 0.58, w))
            c = mix(c, S["peint_passe"], 0.6 * smoothstep(0.62, 0.78, w))
            c = scale(c, 0.94 + 0.12 * mid)
            c = mix(c, (112, 74, 58), 0.40 * edge * (0.5 + mid))
            c = scale(c, sheen(n, 0.28))                             # reflet satiné peint (bakélite polie)
            if scratch(T, 3, 4) < 0.45 * tx:
                c = mix(c, (110, 76, 60), 0.45)
        else:
            c = mix(S["peint"], S["peint_passe"], smoothstep(0.15, 0.85, expo) * (0.7 + 0.45 * big))
            c = scale(c, 0.93 + 0.14 * mid)
            # éclats : la peinture part sur les arêtes et, pour la tôle, par plaques
            thr = 1.0 - S["eclats"] - 0.30 * edge - (0.08 * max(0.0, n[2]) if st == "B" else 0.0)
            f = S["plaques"]
            v = fbm3(p[0] * f, p[1] * f, p[2] * f, 41) * 0.8 + 0.2 * T.rnd
            if v > thr:
                if st == "B":
                    r = fbm3(p[0] * 520, p[1] * 520, p[2] * 520, 7)
                    c = mix(S["rouille"], (70, 46, 33), smoothstep(0.35, 0.7, r))
                    if r > 0.72:
                        c = mix(c, S["sous"], 0.5)            # tôle nue
                    c = scale(c, 0.92 + 0.16 * mid)
                else:
                    c = mix(S["sous"], S["rouille"], smoothstep(0.55, 0.8, mid))
            elif v > thr - 0.045:
                c = scale(c, 0.80)                  # bord sombre de l'éclat
            if st == "B":                           # coulures de rouille vers le bas
                streak = fbm3(p[0] * 420, p[1] * 420, p[2] * 55, 77)
                c = mix(c, (100, 64, 42), 0.30 * smoothstep(0.58, 0.74, streak))
            if scratch(T, 5, 5) < 0.4 * tx:
                c = mix(c, S["sous"], 0.40)
    elif mat == "bague":
        c = scale(S["bague"], 0.9 + 0.2 * mid)
        c = mix(c, scale(S["bague"], 1.30), 0.35 * expo)
    elif mat == "metal":
        if st == "C":                               # aluminium brossé (stries de tour, le long du profil)
            line = hsh(int(T.t / (0.8 * tx)), T.chart, 9) - 0.5
            c = scale(S["metal"], 1 + 0.08 * line)
            c = mix(c, S["terni"], 0.6 * smoothstep(0.45, 0.75, big))
            c = mix(c, (158, 158, 152), 0.45 * smoothstep(0.72, 0.86, mid))   # oxydation farineuse
        else:
            c = mix(S["metal"], S["terni"], smoothstep(0.35, 0.75, big) * 0.6)
            c = scale(c, 0.95 + 0.10 * mid)
            if T.rnd < 0.025:
                c = scale(c, 0.80)                   # piqûres
            if st == "B":
                r = fbm3(p[0] * 300, p[1] * 300, p[2] * 300, 13) + 0.22 * edge + 0.12 * max(0.0, n[2])
                if r > 0.58:
                    c = mix(c, mix(S["rouille"], (72, 48, 34), mid), smoothstep(0.58, 0.76, r))
        c = scale(c, sheen(n, {"A": 0.34, "B": 0.22, "C": 0.20}[st]))      # reflets peints en bandes (métal)
        c = mix(c, S["arete"], 0.55 * edge)          # arête frottée
        if scratch(T, 8, 6) < 0.4 * tx:
            c = mix(c, S["arete"], 0.45)
    elif mat == "sombre":
        c = scale(S["sombre"], 0.9 + 0.2 * mid)
        c = mix(c, (104, 102, 98) if st != "B" else (100, 68, 46), 0.55 * edge)
        if st == "B" and big > 0.6:
            c = mix(c, S["rouille"], 0.45)
    else:                                            # verre terne (aucune lueur : rien n'est allumé)
        c = mix(scale(S["verre"], 0.70), S["verre"], smoothstep(-0.2, 0.7, up))
        hl = max(0.0, -n[0] * 0.3 - n[2] * 0.8 + n[1] * 0.2)       # reflet terne en haut
        c = mix(c, S["verre_hi"], 0.7 * smoothstep(0.55, 0.85, hl))
        c = mix(c, (104, 98, 86), 0.25 * mid)                       # poussière
    # ombre du relief des bagues peintes
    be = band_edge(T)
    if be < 1.0:
        c = scale(c, 0.70 + 0.30 * smoothstep(0.0, 1.1 * tx, be))
    # crasse dans les creux (occlusion ambiante), lumière peinte douce
    c = mix(c, S["crasse"], 0.8 * smoothstep(0.08, 0.55, T.ao) + 0.45 * smoothstep(0.15, 0.6, T.cav))
    c = scale(c, 1.0 + 0.04 * up - 0.06 * max(0.0, n[2]))
    c = (c[0] + g, c[1] + g, c[2] + g * 0.9)
    # pas de blanc, pas d'aplat noir
    L = lum(c)
    if L > 188:
        c = scale(c, 188 / L)
    if L < 26:
        c = mix(c, S["crasse"], 0.5)
    return c


def texture(m, V, N, UV, F, FC, st, vox=None):
    vox = vox or K.Voxels(V, F, h=0.0009)
    tx = K.texels(m, V, N, UV, F, FC, vox)
    img = [(0, 0, 0)] * (TEX * TEX)
    painted = bytearray(TEX * TEX)
    for T in tx:
        k = T.y * TEX + T.x
        img[k] = paint_texel(T, st); painted[k] = 1
    K.dilate_fill(img, TEX, TEX, painted)
    return [[tuple(int(max(0, min(255, round(v)))) for v in img[y * TEX + x]) + (255,) for x in range(TEX)]
            for y in range(TEX)], vox, tx


MAT_ID = {"peint": 1, "bague": 2, "metal": 3, "sombre": 4, "verre": 5}


def id_atlas(tx, st):
    """Atlas des matières (rouge = numéro de matière) : sert à dessiner l'icône pixel art."""
    img = [(0, 0, 0)] * (TEX * TEX); painted = bytearray(TEX * TEX)
    for T in tx:
        k = T.y * TEX + T.x
        img[k] = (MAT_ID[material_of(T, st)], 0, 0); painted[k] = 1
    K.dilate_fill(img, TEX, TEX, painted, maxd=4, fill=(0, 0, 0))
    return [[img[y * TEX + x] + (255,) for x in range(TEX)] for y in range(TEX)]


def texture_texels(m, V, N, UV, F, FC):
    """Texels de l'atlas (sans occlusion : seule la matière sert, pour l'icône)."""
    return K.texels(m, V, N, UV, F, FC, None)


def build(st="A", vox=None):
    m = geometry()
    m.pack(TEX, TEX, dmax=330.0, pad=2)
    V, N_, UV, F, FC = m.flatten()
    img, vox, tx = texture(m, V, N_, UV, F, FC, st, vox)
    return m, (V, N_, UV, F, FC), img, vox, tx


def write_variant(st, folder, vox=None):
    """Écrit RayGun.x et RayGun.png du style st dans folder ; renvoie les chemins (et la grille de voxels, réutilisable)."""
    m, (V, N_, UV, F, FC), img, vox, tx = build(st, vox)
    os.makedirs(folder, exist_ok=True)
    x = os.path.join(folder, "RayGun.x") if len(st) == 1 and folder.endswith(st) else os.path.join(folder, "RayGun_%s.x" % st)
    png = x[:-2] + ".png"
    K.write_x(x, V, N_, UV, F, "RayGun", os.path.splitext(os.path.basename(png))[0])
    K.write_png(png, img)
    idp = os.path.join(folder, "_ids" + ("" if png.endswith("RayGun.png") else "_" + st) + ".png")
    K.write_png(idp, id_atlas(tx, st))
    return {"ids": idp, "x": x, "png": png, "rendu_x": x, "vox": vox, "triangles": len(F), "sommets": len(V), "densite": m.density}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
    st = opts.get("style", "A").upper()
    m, (V, N_, UV, F, FC), img, _, _ = build(st)
    if opts.get("sortie"):
        mdir = tdir = opts["sortie"]
    else:
        mdir = os.path.join(args[0], "media", "models_X", "RetroRayGun")
        tdir = os.path.join(args[0], "media", "textures", "RetroRayGun")
    os.makedirs(mdir, exist_ok=True); os.makedirs(tdir, exist_ok=True)
    K.write_x(os.path.join(mdir, "RayGun.x"), V, N_, UV, F, "RayGun", "RayGun")
    K.write_png(os.path.join(tdir, "RayGun.png"), img)
    if not opts.get("sortie") and "sans-icones" not in opts:
        # icônes 32 x 32 assorties (pixel art), à côté des autres icônes du mod
        import icone
        idir = os.path.join(args[0], "media", "textures")
        ids = id_atlas(texture_texels(m, V, N_, UV, F, FC), st)
        K.write_png(os.path.join(idir, "Item_RRG_RayGun.png"),
                    icone.gun_icon(os.path.join(mdir, "RayGun.x"), os.path.join(tdir, "RayGun.png"), ids))
        K.write_png(os.path.join(idir, "Item_RRG_EnergyCell.png"), icone.cell_icon(st))
    xs = [p[0] for p in V]; ys = [p[1] for p in V]; zs = [p[2] for p in V]
    print(f"style {st} : {len(V)} sommets, {len(F)} triangles, {m.density:.0f} px/m ; x {min(xs):+.4f}..{max(xs):+.4f}"
          f"  y {min(ys):+.4f}..{max(ys):+.4f}  z {min(zs):+.4f}..{max(zs):+.4f}")


if __name__ == "__main__":
    main()
