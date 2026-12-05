"""Génère les images et les sons du mod Retro Ray Gun (Python standard, sans dépendance).

Usage (après make_model.py, dont il utilise le modèle 3D et les deux icônes) :
    python3 -I make_assets.py <dossier Contents/mods/RetroRayGun> <dossier racine Workshop/RetroRayGun>

Produit :
- icônes 32x32 de la boîte et de la revue (media/textures/Item_RRG_*.png). Celles du pistolet et de la
  cellule viennent de make_model.py (icone.py) : ce script ne les touche pas ;
- textures 3D de la cellule, de la boîte et de la revue (media/textures/RetroRayGun/*.png),
  dessinées sur la même disposition que les textures du jeu (pile, boîte de munitions, magazine)
  dont elles réutilisent les maillages ;
- icon.png (64x64 : l'icône du pistolet agrandie deux fois sans flou), poster.png (512x512)
  (mod/preview.png, image Workshop : bannieres du skill, voir docs/developper.md) ;
- les sons .wav (media/sound/RRG_*.wav).

Depuis la 0.4.1, les images suivent l'esprit graphique du jeu (pz-mod-docs/references/style-pz.md) :
couleurs sourdes, aucun néon, aucun blanc pur, grain, usure et crasse."""
import math, os, random, struct, sys, wave, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # python3 -I n'ajoute pas le dossier du script
from preview_model import parse_x, read_png, render, rot, mul, apply  # noqa: E402
from rendu3d import read_png as read_rgba  # noqa: E402
from texkit import fbm3, hsh, smoothstep, mix as cmix, scale as cscale  # noqa: E402  (mix : nom pris par les sons)

MOD, ROOT = sys.argv[1], sys.argv[2]
V42 = os.path.join(MOD, "42")
MEDIA = os.path.join(V42, "media")
TEX = os.path.join(MEDIA, "textures")
SND = os.path.join(MEDIA, "sound")


def write_png(path, img):
    """img : lignes de pixels RGBA."""
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)


# ---------------------------------------------------------------- couleurs (esprit du jeu, 0.4.1)
# Couleurs sourdes : pas de néon, pas de blanc pur (règles : pz-mod-docs/references/style-pz.md).
INK = (34, 28, 23, 255)        # contour des icônes (#221c17), le même que icone.py
CAP = (76, 77, 78)             # métal sombre usé (bouchons de la cellule)
CAP_HI = (124, 124, 120)       # arête frottée, rayures
ENAMEL = (124, 50, 42)         # émail rouge passé, celui du pistolet (anneaux des bouchons)
RUST = (98, 64, 46)
DIRT = (70, 61, 49)
LIQ = (112, 132, 112)          # liquide vert pâle : les tons de l'icône de la cellule (icone.py)
LIQ_HI = (150, 164, 146)
LIQ_LO = (84, 104, 88)
SPIRE = (60, 74, 64)
CAP_RED = ((150, 74, 62), (124, 46, 38), (88, 32, 28))   # bouchons de l'icône de la cellule (style A)
CARD = (58, 64, 84)            # carton bleu marine passé
CARD_LO = (42, 46, 62)
CARD_HI = (76, 82, 102)
PAPER = (206, 198, 176)        # papier vieilli (étiquette, pages) : jamais de blanc pur
PAPER_LO = (176, 168, 148)
PRINT_RED = (148, 54, 44)      # rouge d'imprimerie passé
OCHRE = (182, 150, 80)         # jaune d'imprimerie passé (l'ancien doré)
CREAM = (214, 204, 178)
SPACE = (38, 42, 64)           # bleu nuit de la couverture
STAR = (176, 176, 182)
PLANET = (158, 98, 74)
PLANET_LO = (126, 72, 54)


def grain(x, y, seed, k=4.5):
    """Grain peint : ±k niveaux par pixel."""
    return (hsh(x, y, seed) - 0.5) * 2 * k


def addg(c, g):
    return (c[0] + g, c[1] + g, c[2] + g * 0.9)


def rgba(c):
    return tuple(max(0, min(255, int(round(v)))) for v in c[:3]) + (255,)


def paint(ids, painters):
    """ids : lignes de clés (nom de matière) ou de couleurs ; chaque clé est peinte pixel par pixel."""
    return [[rgba(painters[k](x, y) if isinstance(k, str) else addg(k, grain(x, y, 90, 2.5)))
             for x, k in enumerate(row)] for y, row in enumerate(ids)]


# ---------------------------------------------------------------- petite police 3x5
FONT = {
    "A": ("010", "101", "111", "101", "101"), "C": ("011", "100", "100", "100", "011"),
    "E": ("111", "100", "110", "100", "111"), "G": ("011", "100", "101", "101", "011"),
    "H": ("101", "101", "111", "101", "101"), "I": ("111", "010", "010", "010", "111"),
    "L": ("100", "100", "100", "100", "111"), "N": ("101", "111", "111", "101", "101"),
    "O": ("010", "101", "101", "101", "010"), "R": ("110", "101", "110", "101", "101"),
    "S": ("011", "100", "010", "001", "110"), "T": ("111", "010", "010", "010", "010"),
    "U": ("101", "101", "101", "101", "111"), "V": ("101", "101", "101", "101", "010"),
    "Y": ("101", "101", "010", "010", "010"), "1": ("010", "110", "010", "010", "111"),
    "6": ("011", "100", "110", "101", "010"), ".": ("000", "000", "000", "000", "010"),
}


def text_width(text, sx=1, gap=None):
    gap = sx if gap is None else gap
    return sum((2 if ch == " " else 3) * sx + gap for ch in text) - gap


def draw_text(img, x, y, text, color, sx=1, sy=1, gap=None):
    gap = sx if gap is None else gap
    for ch in text:
        if ch == " ":
            x += 2 * sx + gap
            continue
        for j, row in enumerate(FONT[ch]):
            for i, bit in enumerate(row):
                if bit == "1":
                    for yy in range(sy):
                        for xx in range(sx):
                            put(img, x + i * sx + xx, y + j * sy + yy, color)
        x += 3 * sx + gap


def put(img, x, y, c):
    if 0 <= y < len(img) and 0 <= x < len(img[0]):
        img[y][x] = c


def rect(img, x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            put(img, x, y, c)


def ellipse(img, cx, cy, rx, ry, c, inner=0.0):
    """Ellipse pleine (inner=0) ou anneau (inner = rayon intérieur relatif)."""
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            d = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
            if inner * inner <= d <= 1:
                put(img, x, y, c)


def icon_outline(grid, seed):
    """Grille de couleurs (None = vide) -> icône RGBA : léger grain (pas d'aplat), contour sombre de 1 px."""
    n = len(grid)
    out = [[(0, 0, 0, 0)] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            if grid[y][x]:
                out[y][x] = rgba(addg(grid[y][x], grain(x, y, seed, 3.0)))
            elif any(0 <= x + dx < n and 0 <= y + dy < n and grid[y + dy][x + dx]
                     for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out[y][x] = INK
    return out


# ---------------------------------------------------------------- icônes dessinées
# L'icône du pistolet et celle de la cellule sont faites par make_model.py (icone.py, pixel art tiré du modèle).
def cell_box_icon():
    """Boîte en carton bleu marine passé, étiquette de papier vieilli avec la cellule dessinée (comme son icône :
    bouchons rouge passé, verre vert pâle) ; lumière en haut à gauche."""
    g_ = [[None] * 32 for _ in range(32)]
    for y in range(8, 12):                                     # dessus
        for x in range(6, 26):
            g_[y][x] = (110, 116, 136) if x == 6 or y == 8 else (96, 102, 124)
    for y in range(12, 27):                                    # face avant, côté droit dans l'ombre
        for x in range(6, 26):
            g_[y][x] = (52, 56, 74) if x >= 23 else (82, 88, 110) if x == 6 else (70, 76, 98)
    for x in range(6, 26):
        g_[12][x] = (46, 50, 66)                               # arête du couvercle
        g_[26][x] = (48, 50, 62)                               # bas, sali
    for y in range(15, 25):                                    # étiquette
        for x in range(9, 21):
            g_[y][x] = PAPER_LO if (y == 24 or x == 20) else PAPER
    for x in range(13, 17):                                    # cellule dessinée
        g_[16][x] = g_[23][x] = CAP_RED[0] if x == 13 else CAP_RED[1]
        for y in range(17, 23):
            g_[y][x] = LIQ_HI if x == 13 else LIQ if x < 16 else LIQ_LO
    g_[8][24] = g_[13][25] = (124, 128, 140)                   # coins frottés
    return icon_outline(g_, 61)


# ---------------------------------------------------------------- rendu du modèle 3D
SENTINEL = (255, 0, 254)


def gun_view(angle=-32.0, pitch=18.0, yaw=-14.0):
    """Vue de côté inclinée : canon vers le haut à droite, un peu de dessus."""
    side = ((0, 1, 0), (0, 0, 1), (1, 0, 0))   # écran x = avant (Y), écran y = bas (Z)
    v = mul(side, mul(rot("y", pitch), rot("z", yaw)))
    return mul(rot("z", angle), v)


def render_gun(size, view, fill=0.92):
    mesh = parse_x(os.path.join(MEDIA, "models_X", "RetroRayGun", "RayGun.x"))
    tex = read_png(os.path.join(TEX, "RetroRayGun", "RayGun.png"))
    pts = [apply(view, p) for p in mesh[0]]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    ext = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, size * fill / span)
    img = render(mesh, tex, view, size, ext, bg=SENTINEL)
    return [[(0, 0, 0, 0) if c == SENTINEL else c + (255,) for c in row] for row in img]


def downscale(img, k):
    """Réduction par k avec moyenne pondérée par l'opacité."""
    n = len(img) // k
    out = []
    for y in range(n):
        row = []
        for x in range(n):
            acc = [0, 0, 0]; a = 0
            for j in range(k):
                for i in range(k):
                    p = img[y * k + j][x * k + i]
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


def rgba_outline(img, color=INK):
    h, w = len(img), len(img[0])
    out = [row[:] for row in img]
    for y in range(h):
        for x in range(w):
            if img[y][x][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < w and 0 <= yy < h and img[yy][xx][3]:
                        out[y][x] = color
                        break
    return out


def gun_icon_pixels():
    """L'icône du pistolet (32 x 32, pixel art), écrite par make_model.py."""
    return read_rgba(os.path.join(TEX, "Item_RRG_RayGun.png"))


def gun_icon_16():
    """L'icône du pistolet réduite à 16 px pour l'icône de la revue : couleur médiane de chaque bloc de 2 x 2 (sans
    le contour), puis un nouveau contour sombre de 1 px."""
    src = gun_icon_pixels()
    out = [[(0, 0, 0, 0)] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            inner = sorted((p for p in (src[2 * y + j][2 * x + i] for j in (0, 1) for i in (0, 1)) if p[3] and p != INK),
                           key=lambda p: 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2])
            if len(inner) >= 2:
                out[y][x] = inner[len(inner) // 2]
    return rgba_outline(out)


def upscale(img, k):
    """Agrandit sans flou (chaque pixel devient un carré de k x k)."""
    return [[p for p in row for _ in range(k)] for row in img for _ in range(k)]


# ---------------------------------------------------------------- textures des modèles 3D
def worn_metal(x, y, seed, wear=1.0):
    """Métal sombre usé : marbrure lente, rayures claires, piqûres de rouille, grain."""
    c = cmix(CAP, cscale(CAP, 0.84), fbm3(x * 0.15, y * 0.08, 0.37, seed))
    c = cscale(c, 0.92 + 0.16 * fbm3(x * 0.4, y * 0.2, 0.71, seed + 1))
    if hsh(y, 7, seed) < 0.10 * wear and abs(x - 64 * hsh(y, 9, seed)) < 6:
        c = cmix(c, CAP_HI, 0.45)                                     # rayure
    if fbm3(x * 0.5, y * 0.5, 0.13, seed + 2) > 0.70:
        c = cmix(c, RUST, 0.5 * wear)                                 # piqûres de rouille
    return addg(c, grain(x, y, seed + 3))


def enamel(x, y, seed):
    """Émail rouge passé, écaillé ; None là où un éclat montre le métal."""
    if fbm3(x * 0.35, y * 0.5, 0.29, seed) > 0.66:
        return None
    return addg(cscale(ENAMEL, 0.88 + 0.22 * fbm3(x * 0.2, y * 0.3, 0.53, seed + 1)), grain(x, y, seed + 2, 3.5))


def cell_body(x, y):
    """Corps de la cellule (y 0 à 59 ; x = le tour, 8 pans) : bouchons de métal sombre et leur anneau d'émail,
    sertissages, verre terne et liquide vert pâle, spires, reflet terne, poussière."""
    if y <= 7 or y >= 52:
        c = worn_metal(x, y, 21)
        if y in (3, 4, 55, 56):
            c = enamel(x, y, 27) or c                                 # anneau d'émail rouge passé
        if y in (0, 59):
            c = cmix(c, CAP_HI, 0.35)                                 # arête usée
        if y in (7, 52):
            c = cscale(c, 0.74)                                       # ombre du sertissage
        return c
    if y in (8, 51):
        return addg(cscale(CAP, 0.6), grain(x, y, 22, 3))             # sertissage sombre
    c = cscale(LIQ, 0.84 + 0.16 * smoothstep(9, 14, y) * smoothstep(50, 45, y))     # ombre peinte vers les bouchons
    c = cscale(c, 0.92 + 0.16 * fbm3(x * 0.12, y * 0.10, 0.41, 23))                 # liquide trouble
    if y in (20, 30, 40) or (y in (21, 31, 41) and hsh(x, y, 24) < 0.5):
        c = cmix(c, SPIRE, 0.7)                                       # spires vues à travers le verre
    if 8 <= x <= 10 and 12 <= y <= 47:
        c = cmix(c, LIQ_HI, 0.45)                                     # reflet terne du verre
    c = cmix(c, DIRT, 0.35 * smoothstep(0.55, 0.80, fbm3(x * 0.20, y * 0.16, 0.77, 25)))   # poussière, doigts
    return addg(c, grain(x, y, 26, 4))


def cell_ends(x, y):
    """Bas de la texture (y 60 à 127) : bout plat (ellipse de centre (11, 94), 7 x 15), épaulement du bout +
    (centre (47, 94), 15,5 x 31) et son contact (8 x 16), flanc du contact (x 21 à 29). Disposition relevée dans les
    uv de models_X/WorldItems/Battery.fbx du jeu (Knox Visitor, docs/outils/visuels/charge_style.py)."""
    d1 = math.hypot((x + 0.5 - 11) / 7.0, (y + 0.5 - 94) / 15.0)
    d2 = math.hypot((x + 0.5 - 47) / 15.5, (y + 0.5 - 94) / 31.0)
    if d2 <= 1.05:
        if d2 < 0.52:                                                 # contact : métal plus clair, terni
            c = cmix((136, 136, 130), (98, 98, 94), smoothstep(0.0, 0.52, d2))
            c = cmix(c, DIRT, 0.25 * smoothstep(0.5, 0.8, fbm3(x * 0.3, y * 0.2, 0.19, 31)))
            return addg(c, grain(x, y, 32, 4))
        if d2 < 0.60:
            return addg((46, 46, 46), grain(x, y, 33, 3))             # sertissage
        c = worn_metal(x, y, 34)
        if d2 > 0.93:
            c = enamel(x, y, 28) or c                                 # anneau d'émail au bord
        return c
    if d1 <= 1.05:
        c = worn_metal(x, y, 35)
        if 0.70 < d1 < 0.80:
            c = cscale(c, 0.75)                                       # anneau embouti
        elif d1 < 0.25:
            c = cscale(c, 0.85)
        return c
    c = worn_metal(x, y, 36, wear=0.6)
    if 21 <= x <= 29 and 61 <= y <= 126 and (y - 61) % 8 == 0:
        c = cscale(c, 0.78)                                           # stries du flanc du contact
    return c


def cell_texture():
    """64x128, disposition de textures/WorldItems/Battery.png (la cellule posée réutilise le maillage de la pile du
    jeu) : fiole de verre terne, liquide vert pâle, bouchons de métal sombre avec un anneau d'émail rouge passé."""
    return [[rgba(cell_body(x, y) if y < 60 else cell_ends(x, y)) for x in range(64)] for y in range(128)]


def cardboard(base, seed):
    """Carton peint : taches larges, éraflures plus claires, crasse, grain."""
    def f(x, y):
        c = cscale(base, 0.92 + 0.14 * fbm3(x * 0.10, y * 0.10, 0.23, seed))
        c = cmix(c, CARD_HI, 0.35 * smoothstep(0.66, 0.82, fbm3(x * 0.35, y * 0.35, 0.61, seed + 1)))
        c = cmix(c, DIRT, 0.30 * smoothstep(0.70, 0.86, fbm3(x * 0.18, y * 0.18, 0.47, seed + 2)))
        return addg(c, grain(x, y, seed + 3, 4.0))
    return f


def printed(base, seed, k=3.5):
    """Papier ou encre d'imprimerie : un peu irrégulier, jauni par endroits, grain."""
    def f(x, y):
        c = cscale(base, 0.94 + 0.08 * fbm3(x * 0.15, y * 0.15, 0.43, seed))
        c = cmix(c, (170, 152, 116), 0.25 * smoothstep(0.62, 0.80, fbm3(x * 0.22, y * 0.22, 0.83, seed + 1)))
        return addg(c, grain(x, y, seed + 2, k))
    return f


def box_texture():
    """64x128, disposition de textures/WorldItems/BoxOfRounds38Special.png : étiquette en haut (y 0-17), faces
    (y 18-95, panneau avant x 6-36), dessus avec les munitions (y 96-127, x 0-43). Carton bleu marine passé,
    étiquette de papier vieilli, cellule dessinée comme son icône, éclair ocre."""
    img = [["carton"] * 64 for _ in range(128)]
    rect(img, 0, 0, 64, 18, "carton_clair")
    rect(img, 4, 4, 34, 17, "papier")                                 # étiquette
    draw_text(img, 6, 7, "CELLS", "rouge")
    for x in range(37, 62, 3):
        rect(img, x, 5, x + 2, 15, "carton_sombre")                   # aérations
    rect(img, 6, 28, 37, 90, "papier_sombre")                         # panneau avant
    rect(img, 7, 29, 36, 89, "papier")
    rect(img, 15, 36, 28, 40, "bouchon"); rect(img, 15, 78, 28, 82, "bouchon")   # cellule dessinée
    for y in range(40, 78):
        for x in range(15, 28):
            put(img, x, y, "verre_clair" if x == 17 else "verre" if x < 25 else "verre_sombre")
    rect(img, 19, 32, 24, 36, "contact")
    draw_text(img, 16, 84, "16", "carton")
    for y in range(24, 92):                                           # éclair sur le côté
        x = 50 + int(6 * math.sin(y / 6.0))
        rect(img, x - 1, y, x + 2, y + 1, "ocre")
    rect(img, 0, 96, 44, 128, "carton_sombre")                        # dessus : rangées de cellules
    for cy in range(100, 128, 8):
        for cx in range(4, 44, 8):
            ellipse(img, cx, cy, 3.4, 3.4, "contact")
            ellipse(img, cx, cy, 1.8, 1.8, "verre")
    rect(img, 44, 96, 64, 128, "carton_clair")
    return paint(img, {
        "carton": cardboard(CARD, 101), "carton_clair": cardboard(CARD_HI, 105),
        "carton_sombre": cardboard(CARD_LO, 109), "papier": printed(PAPER, 113), "papier_sombre": printed(PAPER_LO, 116),
        "rouge": printed(PRINT_RED, 119), "ocre": printed(OCHRE, 122), "bouchon": printed(CAP_RED[1], 125),
        "verre": printed(LIQ, 128), "verre_clair": printed(LIQ_HI, 131), "verre_sombre": printed(LIQ_LO, 134),
        "contact": printed((128, 128, 124), 137)})


def magazine_cover(w=52, h=64):
    """Couverture pulp, imprimée et vieillie : bandeau rouge passé, titre ocre et crème, espace bleu nuit étoilé,
    planète rouille, le pistolet (son icône en pixel art) ; bords frottés, coin corné, jaunissement."""
    rnd = random.Random(7)
    img = [["espace"] * w for _ in range(h)]
    for _ in range(40):
        put(img, rnd.randrange(w), rnd.randrange(18, h), "etoile")
    ellipse(img, w - 6, h - 4, 16, 16, "planete")
    ellipse(img, w - 11, h - 10, 3, 3, "cratere")
    rect(img, 0, 0, w, 18, "rouge")
    draw_text(img, (w - text_width("THRILLING")) // 2, 1, "THRILLING", "ocre")
    draw_text(img, (w - text_width("RAY GUN", 2, 1)) // 2, 7, "RAY GUN", "creme", 2, 2, 1)
    gun = gun_icon_pixels()
    for y in range(32):
        for x in range(32):
            if gun[y][x][3]:
                put(img, x + (w - 32) // 2, y + 22, gun[y][x])
    draw_text(img, 2, h - 7, "VOL.1", "ocre")

    def space(x, y):
        c = cscale(SPACE, 0.85 + 0.30 * max(0, y - 18) / (h - 18))
        c = cscale(c, 0.94 + 0.12 * fbm3(x * 0.2, y * 0.2, 0.31, 141))   # encre irrégulière
        return addg(c, grain(x, y, 142, 3.5))

    def planet(x, y):
        lit = max(0.0, -((x - (w - 6)) + (y - (h - 4)))) / (16 * 1.4)     # éclairée en haut à gauche
        return addg(cscale(PLANET, 0.78 + 0.30 * lit + 0.06 * fbm3(x * 0.3, y * 0.3, 0.57, 146)), grain(x, y, 147, 3.5))

    img = paint(img, {"espace": space, "etoile": printed(STAR, 144, 6), "planete": planet,
                      "cratere": printed(PLANET_LO, 149), "rouge": printed(PRINT_RED, 151),
                      "ocre": printed(OCHRE, 154), "creme": printed(CREAM, 157)})
    for y in range(h):
        for x in range(w):
            c = img[y][x][:3]
            e = min(x, y, w - 1 - x, h - 1 - y)
            rub = (0.32 if e == 0 else 0.12 if e == 1 else 0.0) * (0.6 + 0.8 * fbm3(x * 0.5, y * 0.5, 0.11, 161))
            corner = x + (h - 1 - y)
            if corner <= 5:
                rub = max(rub, 0.30)                                  # coin corné, frotté
            elif corner == 6:
                c = cscale(c, 0.82)                                   # pli du coin
            c = cmix(c, PAPER_LO, rub)
            c = cmix(c, (150, 130, 96), 0.18 * smoothstep(0.60, 0.80, fbm3(x * 0.12, y * 0.12, 0.29, 163)))
            img[y][x] = rgba(c)
    return img


def magazine_texture():
    """64x64, disposition de textures/WorldItems/MagazineElectronics1.png : tranche à gauche
    (x 0-3), couverture (x 4-55), bord des pages à droite (x 56-63)."""
    cover = magazine_cover()
    spine = printed((92, 40, 34), 171)
    pages = (printed(PAPER, 173, 3.0), printed(PAPER_LO, 175, 3.0))
    return [[rgba(spine(x, y)) if x < 4 else cover[y][x - 4] if x < 56 else rgba(pages[x % 2](x, y))
             for x in range(64)] for y in range(64)]


def magazine_icon():
    """Version simplifiée de la couverture (le titre serait illisible en 32 px) : bandeau rouge passé avec un trait
    ocre et une ligne crème, espace étoilé, planète, petit pistolet (son icône réduite), tranche des pages à droite."""
    g_ = [[None] * 32 for _ in range(32)]
    for y in range(2, 30):
        for x in range(5, 26):
            g_[y][x] = (76, 80, 106) if x == 5 else (64, 68, 94)       # espace, bord gauche éclairé
    for y in range(2, 9):
        for x in range(5, 26):
            g_[y][x] = (160, 80, 68) if (y == 2 or x == 5) else (150, 56, 46)   # bandeau
    for y in (4, 5):
        for x in range(7, 24):
            g_[y][x] = OCHRE
    for x in range(9, 22):
        g_[7][x] = CREAM
    for x, y in ((7, 12), (22, 11), (12, 26), (20, 15), (8, 20)):
        g_[y][x] = STAR
    for y in range(22, 30):
        for x in range(17, 26):
            if (x - 26) ** 2 + (y - 31) ** 2 <= 64:
                g_[y][x] = PLANET if (x - 26) + (y - 31) < -7 else PLANET_LO
    gun = gun_icon_16()
    for y in range(16):
        for x in range(16):
            if gun[y][x][3]:
                g_[10 + y][8 + x] = gun[y][x]
    for y in range(3, 30):
        g_[y][26] = PAPER
    return icon_outline(g_, 67)


# ---------------------------------------------------------------- affiche et aperçu
def poster():
    """512 x 512 : espace sombre, étoiles ternes, planète rouille, le pistolet rendu depuis son modèle et une lueur
    vert pâle à la bouche du canon (l'éclair du tir). Couleurs sourdes, sans blanc pur (esprit du jeu)."""
    N = 512
    rnd = random.Random(42)
    img = []
    for y in range(N):
        t = y / (N - 1)
        img.append([rgba(addg((14 + 24 * t, 13 + 8 * t, 26 + 22 * t), grain(x, y, 180, 2.5)
                             + 6 * fbm3(x * 0.012, y * 0.012, 0.5, 179))) for x in range(N)])   # grain, voile
    for _ in range(260):
        x, y = rnd.randrange(N), rnd.randrange(N)
        b = rnd.randint(110, 190)
        img[y][x] = (b, b, b - 6, 255)
        if rnd.random() < 0.15 and x + 1 < N and y + 1 < N:
            img[y][x + 1] = img[y + 1][x] = img[y + 1][x + 1] = (b, b, b - 6, 255)
    pcx, pcy, pr = 440, 500, 150
    for y in range(N):
        for x in range(N):
            dx, dy = x - pcx, y - pcy
            if math.hypot(dx, dy) <= pr:
                k = 0.55 + 0.45 * max(0.0, -(dx + dy) / (pr * 1.4))
                crater = any(math.hypot(x - cx, y - cy) < cr for cx, cy, cr in ((390, 420, 16), (470, 395, 10), (420, 470, 22), (500, 450, 12)))
                k *= 0.92 + 0.16 * fbm3(x * 0.03, y * 0.03, 0.5, 181)
                img[y][x] = rgba(addg(cscale(PLANET_LO if crater else PLANET, k), grain(x, y, 182, 3.0)))
    view = gun_view()
    gun = downscale(render_gun(440 * 2, view, fill=0.9), 2)
    ox, oy = 20, 50
    # lueur vert pâle autour de l'embout : point le plus haut à droite du pistolet
    tip = max(((x, y) for y in range(len(gun)) for x in range(len(gun)) if gun[y][x][3]), key=lambda p: p[0] - p[1])
    gx, gy = ox + tip[0], oy + tip[1]
    for y in range(max(0, gy - 60), min(N, gy + 60)):
        for x in range(max(0, gx - 60), min(N, gx + 60)):
            d = math.hypot(x - gx, y - gy)
            a = max(0.0, 1 - d / 60) ** 2 * 0.55
            if a > 0:
                p = img[y][x]
                img[y][x] = tuple(int(p[i] * (1 - a) + (138, 168, 124)[i] * a) for i in range(3)) + (255,)
    for y, row in enumerate(gun):
        for x, c in enumerate(row):
            if c[3] and 0 <= oy + y < N and 0 <= ox + x < N:
                img[oy + y][ox + x] = c
    return img


def downscale2(img):
    n = len(img) // 2
    return [[tuple(sum(img[2 * y + j][2 * x + i][k] for i in (0, 1) for j in (0, 1)) // 4 for k in range(4))
             for x in range(n)] for y in range(n)]


# ---------------------------------------------------------------- sons
SR = 44100


def save_wav(name, samples, gain=0.85):
    peak = max(1e-9, max(abs(v) for v in samples))
    with wave.open(os.path.join(SND, name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(v / peak * gain * 32767)) for v in samples))


def env(t, dur, attack=0.004, release=0.02):
    return min(1.0, t / attack) * min(1.0, max(0.0, (dur - t) / release))


def sweep(f0, f1, dur, curve=1.0, shape=1.5, trem=0.0, trem_hz=30.0, decay=0.0):
    out, ph = [], 0.0
    n = int(SR * dur)
    for i in range(n):
        t = i / SR
        k = (t / dur) ** curve
        f = f0 + (f1 - f0) * k
        ph += 2 * math.pi * f / SR
        s = math.tanh(shape * math.sin(ph))
        if trem:
            s *= 1 - trem * (0.5 + 0.5 * math.sin(2 * math.pi * trem_hz * t))
        out.append(s * env(t, dur) * math.exp(-decay * t))
    return out


def tone(f, dur, decay=8.0):
    return [math.sin(2 * math.pi * f * i / SR) * env(i / SR, dur, 0.002, 0.01) * math.exp(-decay * i / SR)
            for i in range(int(SR * dur))]


def click(dur=0.012, seed=1, ring=2200.0):
    rnd = random.Random(seed)
    return [(rnd.uniform(-1, 1) * 0.7 + 0.5 * math.sin(2 * math.pi * ring * i / SR)) * math.exp(-i / SR * 380)
            for i in range(int(SR * dur))]


def noise(dur, seed):
    rnd = random.Random(seed)
    return [rnd.uniform(-1, 1) for _ in range(int(SR * dur))]


def bandpass(samples, freq, q=3.0):
    """Filtre passe-bande (biquad). freq : un nombre ou une fonction du temps."""
    out = []
    x1 = x2 = y1 = y2 = 0.0
    for i, x in enumerate(samples):
        f = freq(i / SR) if callable(freq) else freq
        w = 2 * math.pi * f / SR
        alpha = math.sin(w) / (2 * q)
        a0, a1, a2 = 1 + alpha, -2 * math.cos(w), 1 - alpha
        y = (alpha * x - alpha * x2 - a1 * y1 - a2 * y2) / a0
        x2, x1, y2, y1 = x1, x, y1, y
        out.append(y)
    return out


def slide(dur, f0, f1, seed, q=3.0):
    """Frottement métallique : du bruit dont la bande glisse de f0 à f1 (Hz)."""
    s = bandpass(noise(dur, seed), lambda t: f0 + (f1 - f0) * t / dur, q)
    peak = max(1e-9, max(abs(v) for v in s))
    return [v / peak * env(i / SR, dur, 0.015, 0.025) for i, v in enumerate(s)]


def clunk(seed, body=170.0, ring=1100.0, dur=0.12):
    """Pièce métallique qui se cale : choc grave, bruit d'impact et résonances de plaque.
    Les rapports 1 / 2,76 / 5,40 sont ceux d'une plaque qui vibre : pas une note de musique."""
    rnd = random.Random(seed)
    out, ph = [], 0.0
    for i in range(int(SR * dur)):
        t = i / SR
        ph += 2 * math.pi * body * (1 + 1.5 * math.exp(-t * 60)) / SR
        thump = math.sin(ph) * math.exp(-t * 45)
        hit = rnd.uniform(-1, 1) * math.exp(-t * 300)
        metal = sum(math.sin(2 * math.pi * ring * p * t + p) / (k + 1)
                    for k, p in enumerate((1.0, 2.76, 5.40))) * math.exp(-t * 70)
        out.append((0.9 * thump + 0.6 * hit + 0.25 * metal) * min(1.0, (dur - t) / 0.01))
    return out


def buzz(dur, f=105.0, seed=1):
    """Contact électrique : dent de scie grave et instable, mêlée de grésillement."""
    rnd = random.Random(seed)
    out, ph = [], 0.0
    for i in range(int(SR * dur)):
        t = i / SR
        ph += f * (1 + 0.05 * rnd.uniform(-1, 1)) / SR
        saw = 2 * (ph % 1.0) - 1
        grit = rnd.uniform(-1, 1) * (0.5 + 0.5 * math.sin(2 * math.pi * 60 * t))
        out.append((0.6 * saw + 0.4 * grit) * env(t, dur, 0.003, 0.03) * math.exp(-t * 18))
    return out


def layer(*parts):
    """Superpose des sons : chaque partie est (début en secondes, échantillons, volume)."""
    n = max(int(SR * off) + len(s) for off, s, _ in parts)
    out = [0.0] * n
    for off, s, g in parts:
        o = int(SR * off)
        for i, v in enumerate(s):
            out[o + i] += g * v
    return out


def cell_in(seed, body, ring):
    """Une cellule glisse dans le chargeur, se verrouille (clac) et fait contact (bzz)."""
    return layer((0.0, slide(0.07, 1500, 3200, seed), 0.30),
                 (0.06, clunk(seed + 1, body, ring), 1.0),
                 (0.075, buzz(0.09, body * 0.62, seed + 2), 0.28))


def concat(*parts, gap=0.0):
    out = []
    for p in parts:
        out += p + [0.0] * int(SR * gap)
    return out


def mix(a, b, kb=1.0):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + kb * (b[i] if i < len(b) else 0) for i in range(n)]


def zap(scale=1.0, vib_hz=38.0):
    dur = 0.5
    ph = ph2 = 0.0
    out = []
    for i in range(int(SR * dur)):
        t = i / SR
        f = (260 + 1500 * math.exp(-t * 7)) * scale
        vib = 1 + 0.18 * math.sin(2 * math.pi * vib_hz * t)
        ph += 2 * math.pi * f * vib / SR
        ph2 += 2 * math.pi * f * 1.5 * vib / SR
        s = math.tanh(2.5 * math.sin(ph)) * 0.65 + 0.35 * math.sin(ph2)
        out.append(s * min(1.0, t / 0.004) * math.exp(-t * 5.5) * min(1.0, (dur - t) / 0.02))
    return out


def crackle(dur, density, seed, decay=3.0):
    rnd = random.Random(seed)
    out = [0.0] * int(SR * dur)
    i = 0
    while i < len(out):
        i += int(rnd.expovariate(density) * SR) + 1
        amp = rnd.uniform(0.3, 1.0)
        for j in range(rnd.randint(40, 160)):
            if i + j < len(out):
                out[i + j] += amp * rnd.uniform(-1, 1) * math.exp(-j / 40)
    return [v * math.exp(-decay * k / SR) for k, v in enumerate(out)]


def sounds():
    os.makedirs(SND, exist_ok=True)
    for k, (scale, vib) in enumerate(((1.0, 38.0), (0.93, 34.0), (1.08, 42.0)), 1):
        save_wav(f"RRG_Shoot{k}.wav", zap(scale, vib))
    save_wav("RRG_BringToBear.wav", sweep(320, 980, 0.22, curve=0.7, shape=1.2, trem=0.3, trem_hz=45), 0.6)
    save_wav("RRG_AimRelease.wav", sweep(760, 300, 0.18, curve=0.8, shape=1.0), 0.5)
    fizz = mix(crackle(0.35, 60, 3, decay=6), [0.25 * math.tanh(3 * math.sin(2 * math.pi * 120 * i / SR)) * math.exp(-i / SR * 9) for i in range(int(SR * 0.35))])
    save_wav("RRG_EmptyFizzle.wav", fizz, 0.8)
    save_wav("RRG_PowerUp.wav", concat(sweep(150, 1200, 0.42, curve=1.6, shape=1.4, trem=0.35, trem_hz=22), tone(1760, 0.12, 14)), 0.7)
    save_wav("RRG_PowerDown.wav", sweep(1000, 110, 0.4, curve=0.6, shape=1.4, trem=0.3, trem_hz=18, decay=2.0), 0.7)
    # Rechargement : bruits de mécanique et d'électricité, sans notes de musique (l'ancienne
    # cellule faisait deux notes montantes, comme la pièce d'un jeu de plateforme).
    save_wav("RRG_HatchOpen.wav", layer((0.0, clunk(41, 230, 1700, 0.07), 0.7),
                                        (0.05, slide(0.08, 700, 500, 42, q=8), 0.25),
                                        (0.12, clunk(43, 150, 900, 0.1), 0.6)), 0.8)
    save_wav("RRG_HatchClose.wav", layer((0.0, clunk(44, 140, 850), 1.0),
                                         (0.04, clunk(45, 260, 1900, 0.05), 0.5),
                                         (0.07, buzz(0.16, 80, 46), 0.35)), 0.8)
    # Trois variantes : le pistolet se recharge cellule par cellule, le son joue huit fois de suite.
    for k, (body, ring) in enumerate(((170, 1150), (155, 1040), (185, 1260)), 1):
        save_wav(f"RRG_CellIn{k}.wav", cell_in(50 + 10 * k, body, ring), 0.75)
    save_wav("RRG_CellOut.wav", layer((0.0, buzz(0.05, 95, 47), 0.25),
                                      (0.02, clunk(48, 210, 1500, 0.06), 0.45),
                                      (0.04, slide(0.09, 3000, 1300, 49), 0.40)), 0.75)
    save_wav("RRG_CoolDown.wav", sweep(2400, 1700, 0.35, curve=0.8, shape=0.8, decay=6.0), 0.5)
    glis = sweep(1300, 70, 0.85, curve=0.55, shape=2.0, trem=0.5, trem_hz=55, decay=1.5)
    save_wav("RRG_Disintegrate.wav", mix(glis, crackle(0.85, 90, 11, decay=2.5), 0.8), 0.9)


# ---------------------------------------------------------------- tout générer
def main():
    os.makedirs(os.path.join(TEX, "RetroRayGun"), exist_ok=True)
    # Item_RRG_RayGun.png et Item_RRG_EnergyCell.png : écrites par make_model.py (icone.py), pas ici.
    write_png(os.path.join(TEX, "Item_RRG_EnergyCellBox.png"), cell_box_icon())
    write_png(os.path.join(TEX, "Item_RRG_RayGunMagazine.png"), magazine_icon())
    write_png(os.path.join(TEX, "RetroRayGun", "EnergyCell.png"), cell_texture())
    write_png(os.path.join(TEX, "RetroRayGun", "EnergyCellBox.png"), box_texture())
    write_png(os.path.join(TEX, "RetroRayGun", "RayGunMagazine.png"), magazine_texture())
    write_png(os.path.join(V42, "icon.png"), upscale(gun_icon_pixels(), 2))
    big = poster()
    write_png(os.path.join(V42, "poster.png"), big)
    # mod/preview.png (image Workshop) : carré 512 x 512 au style de la série Knox (gabarit B), fait par
    # make_bannieres.swift du skill pz-mod-docs de l'auteur (CARRES=1) ; ce script ne l'écrit plus (05/12/2026).
    sounds()
    print("ok")


if __name__ == "__main__":
    main()
