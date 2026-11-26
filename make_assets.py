"""Génère les images et le son du mod Retro Ray Gun (Python standard, sans dépendance).
Usage : python3 -I make_assets.py <dossier Contents/mods/RetroRayGun> <dossier racine Workshop/RetroRayGun>"""
import math, os, random, struct, sys, wave, zlib

MOD, ROOT = sys.argv[1], sys.argv[2]
V42 = os.path.join(MOD, "42")

def write_png(path, img):
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)

K = (24, 22, 34, 255)     # contour
W = (250, 252, 255, 255)  # reflet
S = (196, 202, 214, 255)  # chrome
D = (112, 120, 138, 255)  # chrome sombre
R = (214, 52, 44, 255)    # rouge
r = (138, 28, 26, 255)    # rouge sombre
G = (140, 255, 110, 255)  # vert lumineux
g = (40, 170, 60, 255)    # vert sombre
Y = (240, 255, 210, 255)  # cœur de la lueur
GLOW = {G, g, Y}

def blank(n=32):
    return [[None] * n for _ in range(n)]

def outline(grid):
    n = len(grid)
    out = [row[:] for row in grid]
    for y in range(n):
        for x in range(n):
            if grid[y][x] is None:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < n and 0 <= yy < n and grid[yy][xx] is not None and grid[yy][xx] not in GLOW:
                        out[y][x] = K
                        break
    return out

def raygun():
    g_ = blank()
    def put(x, y, c):
        if 0 <= x < 32 and 0 <= y < 32:
            g_[y][x] = c
    # crosse
    for y in range(17, 28):
        t = (y - 17) / 10
        xl, xr = round(8 - 2 * t), round(12 - 2.5 * t)
        for x in range(xl, xr + 1):
            put(x, y, R if x == xl else r)
    # détente
    put(14, 18, D); put(14, 19, D)
    for x, y in ((16, 18), (16, 19), (16, 20), (15, 21), (14, 21), (13, 21)):
        put(x, y, K)
    # aileron supérieur
    for y in range(3, 9):
        for x in range(5, 5 + (y - 3) + 3):
            put(x, y, r if x == 5 + (y - 3) + 2 else R)
    # dôme arrière
    cx, cy, rx, ry = 9.5, 13.5, 6.5, 5.5
    for y in range(32):
        for x in range(32):
            nx, ny = (x - cx) / rx, (y - cy) / ry
            if nx * nx + ny * ny <= 1:
                put(x, y, W if (ny < -0.45 and nx < 0.3) else D if ny > 0.45 else S)
    put(2, 12, D); put(2, 13, D); put(2, 14, D); put(2, 15, D)
    # voyant vert sur le dôme
    put(8, 13, Y); put(9, 13, G); put(8, 14, G); put(9, 14, g)
    # collier
    for y in range(9, 19):
        put(15, y, R); put(16, y, r)
    # canon
    for x in range(17, 26):
        top, bot = (11, 16) if x <= 20 else (12, 15)
        for y in range(top, bot + 1):
            c = W if y == top else D if y == bot else S
            if x in (19, 23) and y != top:
                c = D
            put(x, y, c)
    # aileron inférieur
    for y, xs in ((16, range(21, 24)), (17, range(18, 24)), (18, range(19, 23)), (19, range(20, 22))):
        for x in xs:
            put(x, y, R)
    # disque émetteur
    for y in range(7, 21):
        put(26, y, R)
    for y in range(8, 20):
        put(27, y, r)
    # embout et lueur
    for x in (28, 29):
        for y in range(12, 16):
            put(x, y, W if y == 12 else D if y == 15 else S)
    put(30, 12, g); put(30, 13, G); put(30, 14, G); put(30, 15, g)
    put(31, 13, Y); put(31, 14, Y)
    return outline(g_)

def cell():
    g_ = blank()
    def put(x, y, c):
        g_[y][x] = c
    for x in range(14, 18):
        for y in range(3, 6):
            put(x, y, W if x == 14 else D if x == 17 else S)
    for y in list(range(6, 10)) + list(range(24, 28)):
        for x in range(12, 20):
            put(x, y, W if x == 13 else D if x >= 18 else S)
    glass = [g, G, Y, G, G, G, g, g]
    for y in range(10, 24):
        for i, x in enumerate(range(12, 20)):
            put(x, y, D if y in (10, 23) else glass[i])
    for y in (14, 19):
        for x in range(12, 20):
            put(x, y, g)
    return outline(g_)

def cell_box():
    """Boîte en carton avec une étiquette sombre et une cellule verte dessinée dessus."""
    CL = (226, 186, 132, 255)  # carton clair (dessus)
    CB = (186, 140, 88, 255)   # carton
    cb = (138, 98, 58, 255)    # carton sombre (côté)
    N_ = (34, 34, 66, 255)     # étiquette
    g_ = blank()
    def put(x, y, c):
        g_[y][x] = c
    for y in range(8, 12):
        for x in range(6, 26):
            put(x, y, CL)
    for y in range(12, 27):
        for x in range(6, 26):
            put(x, y, cb if x >= 23 else CB)
    for x in range(6, 26):
        put(x, 12, cb)
    for y in range(15, 25):
        for x in range(9, 21):
            put(x, y, N_)
    for x in range(13, 17):
        put(x, 16, S); put(x, 23, S)
        for y in range(17, 23):
            put(x, y, Y if x == 14 else G if x < 16 else g)
    return outline(g_)

def to_rgba(grid, scale=1, n=None):
    size = len(grid) * scale
    img = [[(0, 0, 0, 0)] * size for _ in range(size)]
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c:
                for yy in range(y * scale, (y + 1) * scale):
                    for xx in range(x * scale, (x + 1) * scale):
                        img[yy][xx] = c
    return img

def poster(gun):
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
    # planète rouge en bas à droite
    pcx, pcy, pr = 440, 500, 150
    for y in range(N):
        for x in range(N):
            dx, dy = x - pcx, y - pcy
            d = math.hypot(dx, dy)
            if d <= pr:
                shade = 0.55 + 0.45 * max(0.0, -(dx + dy) / (pr * 1.4))
                crater = any(math.hypot(x - cx, y - cy) < cr for cx, cy, cr in ((390, 420, 16), (470, 395, 10), (420, 470, 22), (500, 450, 12)))
                base = (150, 60, 40) if crater else (205, 88, 52)
                img[y][x] = tuple(int(c * shade) for c in base) + (255,)
    # rayon vert depuis l'embout
    scale, ox, oy = 11, 20, 90
    beam_y = oy + int(13.5 * scale) + scale // 2
    x0 = ox + 32 * scale
    for x in range(x0, N):
        for y in range(beam_y - 40, beam_y + 40):
            dist = abs(y - beam_y)
            a = 1.0 if dist < 6 else max(0.0, 1 - (dist - 6) / 34) ** 2 * 0.8
            if a > 0:
                core = (230, 255, 210) if dist < 3 else (120, 255, 100)
                p = img[y][x]
                img[y][x] = tuple(int(p[i] * (1 - a) + core[i] * a) for i in range(3)) + (255,)
    for y, row in enumerate(gun):
        for x, c in enumerate(row):
            if c:
                for yy in range(oy + y * scale, oy + (y + 1) * scale):
                    for xx in range(ox + x * scale, ox + (x + 1) * scale):
                        img[yy][xx] = c
    return img

def downscale2(img):
    n = len(img) // 2
    return [[tuple(sum(img[2 * y + j][2 * x + i][k] for i in (0, 1) for j in (0, 1)) // 4 for k in range(4))
             for x in range(n)] for y in range(n)]

def zap(path):
    sr, dur = 44100, 0.5
    n = int(sr * dur)
    ph = ph2 = 0.0
    out = []
    for i in range(n):
        t = i / sr
        f = 260 + 1500 * math.exp(-t * 7)
        vib = 1 + 0.18 * math.sin(2 * math.pi * 38 * t)
        ph += 2 * math.pi * f * vib / sr
        ph2 += 2 * math.pi * f * 1.5 * vib / sr
        s = math.tanh(2.5 * math.sin(ph)) * 0.65 + 0.35 * math.sin(ph2)
        env = min(1.0, t / 0.004) * math.exp(-t * 5.5) * min(1.0, (dur - t) / 0.02)
        out.append(s * env)
    peak = max(abs(v) for v in out)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(v / peak * 0.85 * 32767)) for v in out))

gun = raygun()
write_png(os.path.join(V42, "media/textures/Item_RayGun.png"), to_rgba(gun))
write_png(os.path.join(V42, "media/textures/Item_EnergyCell.png"), to_rgba(cell()))
write_png(os.path.join(V42, "media/textures/Item_EnergyCellBox.png"), to_rgba(cell_box()))
write_png(os.path.join(V42, "icon.png"), to_rgba(gun, 2))
big = poster(gun)
write_png(os.path.join(V42, "poster.png"), big)
write_png(os.path.join(ROOT, "preview.png"), downscale2(big))
zap(os.path.join(V42, "media/sound/RRG_RayGunShoot.wav"))
print("ok")
