"""Génère les images et les sons du mod Retro Ray Gun (Python standard, sans dépendance).

Usage (après make_model.py, dont il utilise le modèle 3D) :
    python3 -I make_assets.py <dossier Contents/mods/RetroRayGun> <dossier racine Workshop/RetroRayGun>

Produit :
- icônes 32x32 (media/textures/Item_RRG_*.png) : le pistolet est rendu depuis son modèle 3D ;
- textures 3D de la cellule, de la boîte et de la revue (media/textures/RetroRayGun/*.png),
  dessinées sur la même disposition que les textures du jeu (pile, boîte de munitions, magazine)
  dont elles réutilisent les maillages ;
- icon.png (64x64), poster.png (512x512), preview.png (256x256) ;
- les sons .wav (media/sound/RRG_*.wav)."""
import math, os, random, struct, sys, wave, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # python3 -I n'ajoute pas le dossier du script
from preview_model import parse_x, read_png, render, rot, mul, apply  # noqa: E402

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


# ---------------------------------------------------------------- couleurs
K = (24, 22, 34, 255)     # contour des icônes dessinées
OUT = (40, 44, 58, 255)   # contour des icônes rendues (gris-bleu foncé, comme les icônes B42)
W = (250, 252, 255, 255)  # reflet
S = (196, 202, 214, 255)  # chrome
D = (112, 120, 138, 255)  # chrome sombre
R = (214, 52, 44, 255)    # rouge
r = (138, 28, 26, 255)    # rouge sombre
G = (140, 255, 110, 255)  # vert lumineux
g = (40, 170, 60, 255)    # vert sombre
Y = (240, 255, 210, 255)  # cœur de la lueur
GOLD = (255, 214, 64, 255)
NAVY = (28, 34, 72, 255)
GLOW = {G, g, Y}


def blank(n=32):
    return [[None] * n for _ in range(n)]


def outline(grid, color=K, skip=GLOW):
    n = len(grid)
    out = [row[:] for row in grid]
    for y in range(n):
        for x in range(len(grid[0])):
            if grid[y][x] is None:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= yy < n and 0 <= xx < len(grid[0]) and grid[yy][xx] is not None and grid[yy][xx] not in skip:
                        out[y][x] = color
                        break
    return out


def to_rgba(grid, scale=1):
    size = len(grid) * scale
    img = [[(0, 0, 0, 0)] * size for _ in range(size)]
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c:
                for yy in range(y * scale, (y + 1) * scale):
                    for xx in range(x * scale, (x + 1) * scale):
                        img[yy][xx] = c
    return img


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


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c[:3]) + (255,)


# ---------------------------------------------------------------- icônes dessinées
def cell_icon():
    """Cellule d'énergie : verre vert lumineux, capuchons ROUGES (pour ne pas la confondre avec une pile)."""
    g_ = blank()
    def p(x, y, c):
        g_[y][x] = c
    for x in range(14, 18):
        for y in range(3, 6):
            p(x, y, W if x == 14 else D if x == 17 else S)
    for y in list(range(6, 10)) + list(range(24, 28)):
        for x in range(12, 20):
            p(x, y, (255, 120, 100, 255) if x == 13 else r if x >= 18 else R)
    glass = [g, G, Y, G, G, G, g, g]
    for y in range(10, 24):
        for i, x in enumerate(range(12, 20)):
            p(x, y, D if y in (10, 23) else glass[i])
    for y in (14, 19):
        for x in range(12, 20):
            p(x, y, g)
    return outline(g_)


def cell_box_icon():
    """Boîte bleu marine avec une cellule verte dessinée dessus."""
    NL = (60, 70, 130, 255)
    ND = (20, 24, 52, 255)
    g_ = blank()
    def p(x, y, c):
        g_[y][x] = c
    for y in range(8, 12):
        for x in range(6, 26):
            p(x, y, NL)
    for y in range(12, 27):
        for x in range(6, 26):
            p(x, y, ND if x >= 23 else NAVY)
    for x in range(6, 26):
        p(x, 12, ND)
    for y in range(15, 25):
        for x in range(9, 21):
            p(x, y, (236, 230, 210, 255))
    for x in range(13, 17):
        p(x, 16, R); p(x, 23, R)
        for y in range(17, 23):
            p(x, y, Y if x == 14 else G if x < 16 else g)
    return outline(g_)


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


def rgba_outline(img, color=OUT):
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


def gun_icon(size):
    k = 4
    return rgba_outline(downscale(render_gun(size * k, gun_view(), fill=0.88), k))


# ---------------------------------------------------------------- textures des modèles 3D
def cell_texture():
    """64x128, disposition de textures/WorldItems/Battery.png : corps en haut (y 0-59),
    les deux bouts en bas (ellipses centrées en (11, 93) et (47, 93))."""
    img = [[(0, 0, 0, 255)] * 64 for _ in range(128)]
    for y in range(60):
        for x in range(64):
            t = abs(x - 22) / 42
            img[y][x] = shade((90, 240, 110), 1.08 - 0.45 * t)
    rect(img, 0, 0, 64, 6, R); rect(img, 0, 54, 64, 60, R)
    rect(img, 0, 6, 64, 8, r); rect(img, 0, 52, 64, 54, r)
    rect(img, 8, 8, 12, 52, (235, 255, 225, 255))           # reflet du verre
    for y in (20, 30, 40):
        rect(img, 0, y, 64, y + 1, (40, 150, 60, 255))        # spires internes
    rect(img, 0, 60, 64, 128, (200, 205, 215, 255))           # bouts : métal clair
    ellipse(img, 11, 93, 10, 23, R)
    ellipse(img, 11, 93, 6.5, 15, (170, 176, 190, 255))
    ellipse(img, 47, 93, 17, 33, R)
    ellipse(img, 47, 93, 12, 23, (220, 226, 236, 255))
    ellipse(img, 47, 93, 6, 12, G)
    ellipse(img, 47, 93, 3, 6, Y)
    return img


def box_texture():
    """64x128, disposition de textures/WorldItems/BoxOfRounds38Special.png : étiquette en haut
    (y 0-17), faces (y 18-95, panneau avant x 6-36), dessus avec les munitions (y 96-127, x 0-43)."""
    img = [[NAVY] * 64 for _ in range(128)]
    rect(img, 0, 0, 64, 18, (44, 52, 104, 255))
    rect(img, 4, 4, 34, 17, (236, 230, 210, 255))             # étiquette blanche
    draw_text(img, 6, 7, "CELLS", R)
    for x in range(37, 62, 3):
        rect(img, x, 5, x + 2, 15, (20, 24, 52, 255))          # aérations
    rect(img, 6, 28, 37, 90, (236, 230, 210, 255))            # panneau avant
    rect(img, 7, 29, 36, 89, (250, 246, 232, 255))
    rect(img, 15, 36, 28, 40, R); rect(img, 15, 78, 28, 82, R)  # cellule dessinée
    for y in range(40, 78):
        for x in range(15, 28):
            put(img, x, y, Y if x == 17 else G if x < 25 else g)
    rect(img, 19, 32, 24, 36, (196, 202, 214, 255))
    draw_text(img, 16, 84, "16", NAVY)
    for y in range(24, 92):                                   # éclair sur le côté
        x = 50 + int(6 * math.sin(y / 6.0))
        rect(img, x - 1, y, x + 2, y + 1, GOLD)
    rect(img, 0, 96, 44, 128, (40, 46, 70, 255))               # dessus : rangées de cellules
    for cy in range(100, 128, 8):
        for cx in range(4, 44, 8):
            ellipse(img, cx, cy, 3.4, 3.4, (196, 202, 214, 255))
            ellipse(img, cx, cy, 1.8, 1.8, G)
    rect(img, 44, 96, 64, 128, (60, 70, 130, 255))
    return img


def magazine_cover(w=52, h=64):
    """Couverture pulp : bandeau rouge, espace étoilé, planète rouge, le pistolet."""
    rnd = random.Random(7)
    img = [[NAVY] * w for _ in range(h)]
    for y in range(18, h):
        for x in range(w):
            img[y][x] = shade((24, 28, 66), 0.8 + 0.5 * (y - 18) / (h - 18))
    for _ in range(40):
        put(img, rnd.randrange(w), rnd.randrange(18, h), (230, 230, 255, 255))
    ellipse(img, w - 6, h - 4, 16, 16, (205, 88, 52, 255))
    ellipse(img, w - 11, h - 10, 3, 3, (150, 60, 40, 255))
    rect(img, 0, 0, w, 18, (196, 36, 32, 255))
    draw_text(img, (w - text_width("THRILLING")) // 2, 1, "THRILLING", GOLD)
    draw_text(img, (w - text_width("RAY GUN", 2, 1)) // 2, 7, "RAY GUN", (255, 246, 214, 255), 2, 2, 1)
    gun = gun_icon(32)
    for y in range(32):
        for x in range(32):
            if gun[y][x][3]:
                put(img, x + (w - 32) // 2, y + 22, gun[y][x])
    draw_text(img, 2, h - 7, "VOL.1", GOLD)
    return img


def magazine_texture():
    """64x64, disposition de textures/WorldItems/MagazineElectronics1.png : tranche à gauche
    (x 0-3), couverture (x 4-55), bord des pages à droite (x 56-63)."""
    img = [[(60, 20, 20, 255)] * 64 for _ in range(64)]
    cover = magazine_cover()
    for y in range(64):
        for x in range(52):
            img[y][4 + x] = cover[y][x]
    for x in range(56, 64):
        for y in range(64):
            img[y][x] = (236, 236, 230, 255) if x % 2 == 0 else (200, 200, 196, 255)
    return img


def magazine_icon():
    """Version simplifiée de la couverture (le titre serait illisible en 32 px) : bandeau rouge
    avec un trait doré, espace étoilé, planète, petit pistolet, tranche des pages à droite."""
    img = [[(0, 0, 0, 0)] * 32 for _ in range(32)]
    rect(img, 5, 2, 26, 30, NAVY)
    rect(img, 5, 2, 26, 9, (196, 36, 32, 255))
    rect(img, 7, 4, 24, 6, GOLD)
    rect(img, 9, 7, 22, 8, (255, 246, 214, 255))
    for x, y in ((7, 12), (22, 11), (12, 26), (20, 15), (8, 20)):
        put(img, x, y, (230, 230, 255, 255))
    for y in range(22, 30):
        for x in range(17, 26):
            if (x - 26) ** 2 + (y - 31) ** 2 <= 64:
                img[y][x] = (205, 88, 52, 255)
    gun = gun_icon(16)
    for y in range(16):
        for x in range(16):
            if gun[y][x][3]:
                put(img, 8 + x, 10 + y, gun[y][x])
    for y in range(3, 30):
        img[y][26] = (236, 236, 230, 255)
    return rgba_outline(img)


# ---------------------------------------------------------------- affiche et aperçu
def poster():
    N = 512
    rnd = random.Random(42)
    img = []
    for y in range(N):
        t = y / (N - 1)
        img.append([(int(10 + 30 * t), int(8 + 4 * t), int(30 + 30 * t), 255)] * N)
    for _ in range(260):
        x, y = rnd.randrange(N), rnd.randrange(N)
        b = rnd.randint(140, 255)
        img[y][x] = (b, b, b, 255)
        if rnd.random() < 0.15 and x + 1 < N and y + 1 < N:
            img[y][x + 1] = img[y + 1][x] = img[y + 1][x + 1] = (b, b, b, 255)
    pcx, pcy, pr = 440, 500, 150
    for y in range(N):
        for x in range(N):
            dx, dy = x - pcx, y - pcy
            if math.hypot(dx, dy) <= pr:
                k = 0.55 + 0.45 * max(0.0, -(dx + dy) / (pr * 1.4))
                crater = any(math.hypot(x - cx, y - cy) < cr for cx, cy, cr in ((390, 420, 16), (470, 395, 10), (420, 470, 22), (500, 450, 12)))
                img[y][x] = shade((150, 60, 40) if crater else (205, 88, 52), k)
    view = gun_view()
    gun = downscale(render_gun(440 * 2, view, fill=0.9), 2)
    ox, oy = 20, 50
    # lueur verte autour de l'embout : point le plus haut à droite du pistolet
    tip = max(((x, y) for y in range(len(gun)) for x in range(len(gun)) if gun[y][x][3]), key=lambda p: p[0] - p[1])
    gx, gy = ox + tip[0], oy + tip[1]
    for y in range(max(0, gy - 70), min(N, gy + 70)):
        for x in range(max(0, gx - 70), min(N, gx + 70)):
            d = math.hypot(x - gx, y - gy)
            a = max(0.0, 1 - d / 70) ** 2 * 0.9
            if a > 0:
                p = img[y][x]
                img[y][x] = tuple(int(p[i] * (1 - a) + (150, 255, 120)[i] * a) for i in range(3)) + (255,)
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
    write_png(os.path.join(TEX, "Item_RRG_RayGun.png"), gun_icon(32))
    write_png(os.path.join(TEX, "Item_RRG_EnergyCell.png"), to_rgba(cell_icon()))
    write_png(os.path.join(TEX, "Item_RRG_EnergyCellBox.png"), to_rgba(cell_box_icon()))
    write_png(os.path.join(TEX, "Item_RRG_RayGunMagazine.png"), magazine_icon())
    write_png(os.path.join(TEX, "RetroRayGun", "EnergyCell.png"), cell_texture())
    write_png(os.path.join(TEX, "RetroRayGun", "EnergyCellBox.png"), box_texture())
    write_png(os.path.join(TEX, "RetroRayGun", "RayGunMagazine.png"), magazine_texture())
    write_png(os.path.join(V42, "icon.png"), gun_icon(64))
    big = poster()
    write_png(os.path.join(V42, "poster.png"), big)
    write_png(os.path.join(ROOT, "preview.png"), downscale2(big))
    sounds()
    print("ok")


if __name__ == "__main__":
    main()
