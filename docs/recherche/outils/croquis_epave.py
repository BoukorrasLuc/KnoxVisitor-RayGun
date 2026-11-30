#!/usr/bin/env python3
"""Croquis des 3 pistes visuelles de l'épave (bibliothèque standard seulement).

Petit moteur 3D maison : z-buffer, ombrage de Gouraud, caméra isométrique du jeu
(azimut 45°, élévation 30°, sol en losange 2:1). Ce n'est PAS un rendu du jeu :
juste des formes simples pour comparer des idées.

    python3 -I -B croquis_epave.py <dossier de sortie>
"""
import math
import random
import struct
import sys
import zlib

# ---------------------------------------------------------------- PNG -----

def write_png(path, w, h, pix):
    """pix : liste de (r, g, b) flottants 0..1, ligne par ligne."""
    rows = []
    for y in range(h):
        row = bytearray(b"\x00")
        for x in range(w):
            r, g, b = pix[y * w + x]
            row += bytes((max(0, min(255, int(r * 255 + 0.5))),
                          max(0, min(255, int(g * 255 + 0.5))),
                          max(0, min(255, int(b * 255 + 0.5)))))
        rows.append(bytes(row))

    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    data = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 9))
            + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)

# --------------------------------------------------------------- maths ----

def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def add(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def mul(a, s): return (a[0] * s, a[1] * s, a[2] * s)
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def norm(a):
    l = math.sqrt(dot(a, a)) or 1.0
    return (a[0] / l, a[1] / l, a[2] / l)
def lerp(a, b, t): return a + (b - a) * t
def mix(c1, c2, t): return tuple(lerp(c1[i], c2[i], t) for i in range(3))

def rot_matrix(yaw=0.0, pitch=0.0, roll=0.0):
    """yaw autour de z, pitch autour de x, roll autour de y (degrés). R = Rz*Rx*Ry."""
    a, b, c = math.radians(yaw), math.radians(pitch), math.radians(roll)
    cz, sz, cx, sx, cy, sy = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    rz = ((cz, -sz, 0), (sz, cz, 0), (0, 0, 1))
    rx = ((1, 0, 0), (0, cx, -sx), (0, sx, cx))
    ry = ((cy, 0, sy), (0, 1, 0), (-sy, 0, cy))
    def mm(p, q):
        return tuple(tuple(sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    return mm(mm(rz, rx), ry)

def apply(m, p):
    return (m[0][0] * p[0] + m[0][1] * p[1] + m[0][2] * p[2],
            m[1][0] * p[0] + m[1][1] * p[1] + m[1][2] * p[2],
            m[2][0] * p[0] + m[2][1] * p[1] + m[2][2] * p[2])

# ------------------------------------------------------------- moteur -----

SIN30, COS30 = 0.5, math.sqrt(3) / 2
C45 = math.sqrt(0.5)
VIEW = norm((C45 * COS30, C45 * COS30, SIN30))     # vers la caméra
LIGHT = norm((-0.35, 0.15, 1.0))                     # lumière surtout d'en haut, comme le jeu


class Scene:
    def __init__(self, w, h, scale, center=(0.0, 0.0)):
        self.w, self.h, self.s = w, h, scale
        self.cx, self.cy = w / 2, h * 0.52
        u0 = (center[0] - center[1]) * C45
        v0 = (center[0] + center[1]) * C45 * SIN30
        self.cx -= u0 * scale
        self.cy -= v0 * scale
        n = w * h
        self.z = [-1e9] * n
        self.r = [0.0] * n
        self.g = [0.0] * n
        self.b = [0.0] * n
        self.ambient = 0.52
        self.diffuse = 0.48
        self.tint = (1.0, 1.0, 1.0)

    def project(self, p):
        x, y, z = p
        u = (x - y) * C45
        v = (x + y) * C45
        return (self.cx + self.s * u,
                self.cy + self.s * (v * SIN30 - z * COS30),
                v * COS30 + z * SIN30)

    def light(self, n, col):
        if dot(n, VIEW) < 0:
            n = mul(n, -1)
        k = self.ambient + self.diffuse * max(0.0, dot(n, LIGHT))
        return (col[0] * k * self.tint[0], col[1] * k * self.tint[1], col[2] * k * self.tint[2])

    def raster(self, v0, v1, v2):
        x0, y0 = v0[0], v0[1]
        x1, y1 = v1[0], v1[1]
        x2, y2 = v2[0], v2[1]
        det = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(det) < 1e-9:
            return
        planes = []
        for k in range(2, 6):
            a0, a1, a2 = v0[k], v1[k], v2[k]
            A = ((a1 - a0) * (y2 - y0) - (a2 - a0) * (y1 - y0)) / det
            B = ((x1 - x0) * (a2 - a0) - (x2 - x0) * (a1 - a0)) / det
            planes.append((A, B, a0 - A * x0 - B * y0))
        (Ad, Bd, Cd), (Ar, Br, Cr), (Ag, Bg, Cg), (Ab, Bb, Cb) = planes
        ymin = max(0, int(math.ceil(min(y0, y1, y2) - 0.5)))
        ymax = min(self.h - 1, int(math.floor(max(y0, y1, y2) - 0.5)))
        edges = ((x0, y0, x1, y1), (x1, y1, x2, y2), (x2, y2, x0, y0))
        W = self.w
        zb, rb, gb, bb = self.z, self.r, self.g, self.b
        for yy in range(ymin, ymax + 1):
            py = yy + 0.5
            xs = []
            for (ax, ay, bx, by) in edges:
                if (ay <= py < by) or (by <= py < ay):
                    xs.append(ax + (py - ay) * (bx - ax) / (by - ay))
            if len(xs) < 2:
                continue
            xl, xr = min(xs), max(xs)
            xa = max(0, int(math.ceil(xl - 0.5)))
            xb = min(W - 1, int(math.floor(xr - 0.5)))
            base = yy * W
            for xx in range(xa, xb + 1):
                px = xx + 0.5
                d = Ad * px + Bd * py + Cd
                i = base + xx
                if d > zb[i]:
                    zb[i] = d
                    rb[i] = Ar * px + Br * py + Cr
                    gb[i] = Ag * px + Bg * py + Cg
                    bb[i] = Ab * px + Bb * py + Cb

    def tri(self, p0, p1, p2, c0, c1=None, c2=None, n0=None, n1=None, n2=None):
        """Triangle monde. Couleurs par sommet (facultatif), normales par sommet (facultatif)."""
        fn = norm(cross(sub(p1, p0), sub(p2, p0)))
        c1 = c1 or c0
        c2 = c2 or c0
        l0 = self.light(n0 or fn, c0)
        l1 = self.light(n1 or fn, c1)
        l2 = self.light(n2 or fn, c2)
        a, b, c = self.project(p0), self.project(p1), self.project(p2)
        self.raster((a[0], a[1], a[2]) + l0, (b[0], b[1], b[2]) + l1, (c[0], c[1], c[2]) + l2)

    def quad(self, p0, p1, p2, p3, col, cols=None):
        if cols:
            self.tri(p0, p1, p2, cols[0], cols[1], cols[2])
            self.tri(p0, p2, p3, cols[0], cols[2], cols[3])
        else:
            self.tri(p0, p1, p2, col)
            self.tri(p0, p2, p3, col)

    # ---- primitives ----
    def box(self, c, size, col, yaw=0.0, pitch=0.0, roll=0.0, top=None):
        m = rot_matrix(yaw, pitch, roll)
        sx, sy, sz = size[0] / 2, size[1] / 2, size[2] / 2
        P = [add(c, apply(m, (dx * sx, dy * sy, dz * sz)))
             for dz in (-1, 1) for dy in (-1, 1) for dx in (-1, 1)]
        faces = ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))
        for k, f in enumerate(faces):
            self.quad(P[f[0]], P[f[1]], P[f[2]], P[f[3]], top if (top and k == 1) else col)

    def cylinder(self, base, radius, height, col, seg=10, m=None, r_top=None, cap=True):
        m = m or rot_matrix()
        r_top = radius if r_top is None else r_top
        ring0, ring1 = [], []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            ring0.append(add(base, apply(m, (radius * math.cos(a), radius * math.sin(a), 0))))
            ring1.append(add(base, apply(m, (r_top * math.cos(a), r_top * math.sin(a), height))))
        for i in range(seg):
            j = (i + 1) % seg
            a = 2 * math.pi * (i + 0.5) / seg
            self.quad(ring0[i], ring0[j], ring1[j], ring1[i], col)
        if cap and r_top > 0:
            top = add(base, apply(m, (0, 0, height)))
            for i in range(seg):
                self.tri(top, ring1[i], ring1[(i + 1) % seg], col)

    def revolve(self, profile, m, t, col_fn, seg=48, a0=0.0, a1=2 * math.pi, skip=None, deform=None):
        """Surface de révolution. profile : [(r, z)] ; col_fn(angle, k_profil, monde) -> couleur."""
        n_a = seg
        verts = []
        for i in range(n_a + 1):
            a = a0 + (a1 - a0) * i / n_a
            ca, sa = math.cos(a), math.sin(a)
            row = []
            for k, (r, z) in enumerate(profile):
                if deform:
                    r, z = deform(a, k, r, z)
                row.append(add(t, apply(m, (r * ca, r * sa, z))))
            verts.append(row)
        # normales lissées
        nrm = [[(0.0, 0.0, 0.0)] * len(profile) for _ in range(n_a + 1)]
        faces = []
        for i in range(n_a):
            for k in range(len(profile) - 1):
                p00, p10 = verts[i][k], verts[i + 1][k]
                p01, p11 = verts[i][k + 1], verts[i + 1][k + 1]
                fn = cross(sub(p10, p00), sub(p01, p00))
                if dot(fn, fn) < 1e-12:
                    fn = cross(sub(p11, p10), sub(p01, p10))
                for (ii, kk) in ((i, k), (i + 1, k), (i, k + 1), (i + 1, k + 1)):
                    nrm[ii][kk] = add(nrm[ii][kk], fn)
                faces.append((i, k))
        closed = abs((a1 - a0) - 2 * math.pi) < 1e-6
        if closed:
            for k in range(len(profile)):
                s = add(nrm[0][k], nrm[n_a][k])
                nrm[0][k] = s
                nrm[n_a][k] = s
        for (i, k) in faces:
            if skip and skip(a0 + (a1 - a0) * (i + 0.5) / n_a, k):
                continue
            q = [(i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1)]
            P = [verts[a][b] for a, b in q]
            N = [norm(nrm[a][b]) for a, b in q]
            C = [col_fn(a0 + (a1 - a0) * a / n_a, b, verts[a][b]) for a, b in q]
            self.tri(P[0], P[1], P[2], C[0], C[1], C[2], N[0], N[1], N[2])
            self.tri(P[0], P[2], P[3], C[0], C[2], C[3], N[0], N[2], N[3])
        return verts

    def ground(self, R, step, h_fn, col_fn, cx=0.0, cy=0.0):
        n = int(2 * R / step)
        for i in range(n):
            for j in range(n):
                x0, y0 = cx - R + i * step, cy - R + j * step
                x1, y1 = x0 + step, y0 + step
                P = [(x0, y0, h_fn(x0, y0)), (x1, y0, h_fn(x1, y0)),
                     (x1, y1, h_fn(x1, y1)), (x0, y1, h_fn(x0, y1))]
                cols = [col_fn(p[0], p[1]) for p in P]
                self.quad(P[0], P[1], P[2], P[3], None, cols)

    # ---- après le rendu ----
    def image(self, bg=(0.16, 0.17, 0.19)):
        out = []
        for i in range(self.w * self.h):
            if self.z[i] < -1e8:
                out.append(bg)
            else:
                out.append((self.r[i], self.g[i], self.b[i]))
        return out


def downsample(pix, w, h, f):
    W, H = w // f, h // f
    out = []
    inv = 1.0 / (f * f)
    for y in range(H):
        for x in range(W):
            r = g = b = 0.0
            for dy in range(f):
                base = (y * f + dy) * w + x * f
                for dx in range(f):
                    p = pix[base + dx]
                    r += p[0]; g += p[1]; b += p[2]
            out.append((r * inv, g * inv, b * inv))
    return out, W, H


def glow(pix, w, h, x, y, radius, col, strength):
    x0, x1 = max(0, int(x - radius)), min(w - 1, int(x + radius))
    y0, y1 = max(0, int(y - radius)), min(h - 1, int(y + radius))
    for yy in range(y0, y1 + 1):
        for xx in range(x0, x1 + 1):
            d = math.hypot(xx - x, yy - y) / radius
            if d < 1:
                k = strength * (1 - d) ** 2
                p = pix[yy * w + xx]
                pix[yy * w + xx] = (p[0] + col[0] * k, p[1] + col[1] * k, p[2] + col[2] * k)


def blob(pix, w, h, x, y, radius, col, alpha):
    x0, x1 = max(0, int(x - radius)), min(w - 1, int(x + radius))
    y0, y1 = max(0, int(y - radius)), min(h - 1, int(y + radius))
    for yy in range(y0, y1 + 1):
        for xx in range(x0, x1 + 1):
            d = math.hypot(xx - x, yy - y) / radius
            if d < 1:
                a = alpha * (1 - d * d)
                p = pix[yy * w + xx]
                pix[yy * w + xx] = mix(p, col, a)


def grade(pix, desat=0.22, lift=0.03, warm=(1.0, 0.98, 0.94)):
    out = []
    for (r, g, b) in pix:
        l = 0.3 * r + 0.59 * g + 0.11 * b
        r, g, b = lerp(r, l, desat), lerp(g, l, desat), lerp(b, l, desat)
        out.append((lift + r * (1 - lift) * warm[0], lift + g * (1 - lift) * warm[1], lift + b * (1 - lift) * warm[2]))
    return out

# petits chiffres 3x5 pour numéroter les panneaux
DIGITS = {"1": ["010", "110", "010", "010", "111"],
          "2": ["111", "001", "111", "100", "111"],
          "3": ["111", "001", "111", "001", "111"],
          "A": ["010", "101", "111", "101", "101"],
          "B": ["110", "101", "110", "101", "110"],
          "C": ["111", "100", "100", "100", "111"],
          "D": ["110", "101", "101", "101", "110"]}


def label(pix, w, h, x, y, text, size=4, col=(0.93, 0.90, 0.80)):
    for n, ch in enumerate(text):
        g = DIGITS[ch]
        for r, line in enumerate(g):
            for c, v in enumerate(line):
                if v == "1":
                    for dy in range(size):
                        for dx in range(size):
                            xx, yy = x + n * 4 * size + c * size + dx, y + r * size + dy
                            if 0 <= xx < w and 0 <= yy < h:
                                pix[yy * w + xx] = col

# --------------------------------------------------------------- bruit ----

def hash2(i, j, seed=0):
    n = (i * 374761393 + j * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def vnoise(x, y, seed=0):
    i, j = math.floor(x), math.floor(y)
    fx, fy = x - i, y - j
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = hash2(i, j, seed), hash2(i + 1, j, seed)
    c, d = hash2(i, j + 1, seed), hash2(i + 1, j + 1, seed)
    return lerp(lerp(a, b, fx), lerp(c, d, fx), fy)

# -------------------------------------------------------------- palette ---
# tons ternes du jeu : herbe olive, terre brune, alu sale
GRASS = (0.42, 0.46, 0.30)
GRASS2 = (0.36, 0.41, 0.27)
DIRT = (0.40, 0.34, 0.26)
SCORCH = (0.16, 0.14, 0.13)
ASH = (0.30, 0.29, 0.27)
HULL = (0.70, 0.71, 0.70)
HULL_DARK = (0.42, 0.43, 0.45)
GLASS = (0.20, 0.29, 0.28)
GREEN = (0.55, 1.0, 0.45)
PINE = (0.20, 0.28, 0.20)
TRUNK = (0.30, 0.22, 0.16)
BURNT = (0.10, 0.09, 0.09)
OLIVE = (0.33, 0.35, 0.22)
SAND = (0.62, 0.56, 0.42)
TARP = (0.35, 0.37, 0.25)
BONE = (0.85, 0.82, 0.72)

# ------------------------------------------------------------- objets -----

def saucer(sc, center, yaw, tilt, radius=4.0, crack=True, soot_z=0.6, glow_list=None, a0=0.0, a1=2 * math.pi,
           extra_m=None, cut=False):
    """Soucoupe années 50 : coque lenticulaire, bande de hublots, dôme de verre fumé."""
    R = radius
    s = R / 4.0
    hull = [(0.0, -0.55 * s), (1.2 * s, -0.55 * s), (2.6 * s, -0.42 * s), (3.6 * s, -0.18 * s),
            (3.97 * s, -0.07 * s), (4.0 * s, 0.0), (3.97 * s, 0.07 * s), (3.6 * s, 0.22 * s),
            (2.6 * s, 0.42 * s), (1.65 * s, 0.52 * s), (1.5 * s, 0.56 * s)]
    dome = [(1.5 * s, 0.56 * s)] + [(1.5 * s * math.cos(t), 0.56 * s + 1.0 * s * math.sin(t))
                                    for t in [math.pi / 2 * k / 6 for k in range(1, 7)]]
    m = rot_matrix(yaw, tilt, 0)
    if extra_m:
        m = extra_m
    PORT = 48

    def hull_col(a, k, wp):
        if k <= 2:
            c = HULL_DARK
        elif k in (4, 5, 6):  # bande des hublots
            slot = int((a % (2 * math.pi)) / (2 * math.pi) * PORT)
            c = (0.30, 0.40, 0.36) if slot % 4 == 1 else (0.60, 0.61, 0.60)
            if slot % 4 == 1 and (slot // 4) % 3 == 0:
                c = (0.55, 0.85, 0.50)
        else:
            c = HULL
            if k == 8 and int(a / (2 * math.pi) * 24) % 2 == 0:
                c = (0.64, 0.65, 0.64)   # joints de tôles
        # suie près du sol + taches
        z = wp[2]
        if z < soot_z:
            c = mix(c, (0.13, 0.12, 0.11), min(0.85, (soot_z - z) / 1.2))
        n = vnoise(wp[0] * 0.9, wp[1] * 0.9, 7)
        c = mix(c, (0.35, 0.33, 0.30), max(0.0, n - 0.6) * 1.2)
        return c

    def dome_col(a, k, wp):
        c = GLASS
        if crack and k >= 2 and 0.6 < (a % (2 * math.pi)) < 1.4:
            c = (0.35, 0.62, 0.38)  # fente : lueur verte dedans
        if k >= 5:
            c = mix(c, (0.45, 0.55, 0.52), 0.4)
        return c

    sc.revolve(hull, m, center, hull_col, seg=PORT, a0=a0, a1=a1)
    sc.revolve(dome, m, center, dome_col, seg=PORT, a0=a0, a1=a1)
    if cut:
        # coque ouverte : paroi intérieure sombre, pont, tableau de bord qui luit
        inner = [(r * 0.93, z * 0.85) for (r, z) in hull + dome[1:]]
        def inner_col(a, k, wp):
            return (0.20, 0.21, 0.21) if k % 3 else (0.26, 0.33, 0.29)
        sc.revolve(inner, m, center, inner_col, seg=PORT // 2, a0=a0, a1=a1)
        deck = [(0.0, -0.05 * s), (3.4 * s, -0.05 * s)]
        sc.revolve(deck, m, center, lambda a, k, wp: (0.30, 0.31, 0.30), seg=PORT // 2, a0=a0, a1=a1)
        # liseré de la cassure (bord de tôle déchirée)
        for (r, z) in ((4.0 * s, 0.0), (2.6 * s, 0.42 * s), (2.6 * s, -0.42 * s)):
            for a in (a0, a1):
                p = add(center, apply(m, (r * math.cos(a), r * math.sin(a), z)))
                sc.box(p, (0.25, 0.25, 0.25), (0.55, 0.56, 0.55))
    if glow_list is not None:
        # lueurs : fente du dôme et hublots allumés
        for a in (1.0,):
            if a0 <= a <= a1:
                glow_list.append((add(center, apply(m, (1.0 * s * math.cos(a), 1.0 * s * math.sin(a), 1.2 * s))), 1.0))
        for slot in range(1, PORT, 12):
            a = (slot + 0.5) / PORT * 2 * math.pi
            if a0 <= a <= a1:
                glow_list.append((add(center, apply(m, (4.0 * s * math.cos(a), 4.0 * s * math.sin(a), 0.0))), 0.45))
    return m


def pine(sc, x, y, h=4.0, burnt=False, rnd=None):
    z = 0.0
    trunk = BURNT if burnt else TRUNK
    if burnt:   # tronc cassé, calciné
        sc.cylinder((x, y, z), 0.24, h * 0.32, trunk, seg=6, r_top=0.10)
        sc.cylinder((x, y, h * 0.2), 0.06, 0.8, trunk, seg=4, m=rot_matrix(rnd.random() * 360 if rnd else 30, 0, 55))
        return
    sc.cylinder((x, y, z), 0.16, h * 0.45, trunk, seg=6)
    if not burnt:
        col = mix(PINE, (0.26, 0.33, 0.22), rnd.random() * 0.6) if rnd else PINE
        sc.cylinder((x, y, h * 0.25), 1.15, h * 0.55, col, seg=8, r_top=0.35)
        sc.cylinder((x, y, h * 0.6), 0.85, h * 0.55, mix(col, (0.3, 0.38, 0.26), 0.2), seg=8, r_top=0.0)


def log(sc, x, y, length, yaw, col=BURNT):
    m = rot_matrix(yaw, 0, 90)
    sc.cylinder((x, y, 0.18), 0.17, length, col, seg=6, m=m)


def person(sc, x, y, col=(0.30, 0.30, 0.26), head=(0.72, 0.60, 0.50), lean=0.0):
    m = rot_matrix(0, lean, 0)
    sc.cylinder((x, y, 0.0), 0.10, 0.85, (0.22, 0.22, 0.24), seg=6, m=m)
    sc.cylinder(add((x, y, 0), apply(m, (0, 0, 0.8))), 0.24, 0.65, col, seg=8, m=m)
    hp = add((x, y, 0), apply(m, (0, 0, 1.62)))
    sc.cylinder(add(hp, (0, 0, -0.13)), 0.13, 0.26, head, seg=8)


def sandbags(sc, x0, y0, x1, y1, layers=2):
    L = math.hypot(x1 - x0, y1 - y0)
    n = max(1, int(L / 0.6))
    yaw = math.degrees(math.atan2(y1 - y0, x1 - x0))
    for k in range(layers):
        for i in range(n):
            t = (i + 0.5 + (0.5 if k % 2 else 0)) / n
            if t > 1:
                continue
            c = (lerp(x0, x1, t), lerp(y0, y1, t), 0.13 + k * 0.24)
            col = mix(SAND, (0.52, 0.48, 0.36), hash2(i, k, 3))
            sc.box(c, (0.58, 0.36, 0.24), col, yaw=yaw)


def tent(sc, x, y, yaw, L=4.0, W=3.0, H=2.2, col=OLIVE):
    m = rot_matrix(yaw)
    def P(a, b, c): return add((x, y, 0), apply(m, (a, b, c)))
    a, b, c, d = P(-L / 2, -W / 2, 0), P(L / 2, -W / 2, 0), P(L / 2, W / 2, 0), P(-L / 2, W / 2, 0)
    r0, r1 = P(-L / 2, 0, H), P(L / 2, 0, H)
    sc.quad(a, b, r1, r0, col)
    sc.quad(d, r0, r1, c, mix(col, (0.25, 0.27, 0.18), 0.3))
    sc.tri(a, r0, d, mix(col, (0.2, 0.2, 0.15), 0.4))
    sc.tri(b, c, r1, mix(col, (0.2, 0.2, 0.15), 0.25))


def floodlight(sc, x, y, yaw, glow_list):
    sc.cylinder((x, y, 0), 0.07, 3.2, (0.25, 0.25, 0.25), seg=5)
    m = rot_matrix(yaw, -30, 0)
    c = (x, y, 3.25)
    sc.box(c, (0.55, 0.35, 0.45), (0.28, 0.29, 0.26), yaw=yaw, pitch=-30)
    glow_list.append((add(c, apply(m, (0, 0.3, 0))), 0.9, (1.0, 0.92, 0.7)))

# --------------------------------------------------------------- scènes ---

def scene_plantee(sc, glows, rnd):
    """Piste 1 : soucoupe plantée au bout de son sillon, sol brûlé, arbres couchés."""
    # sillon vers le nord-ouest (direction -x, -y)
    fx, fy = norm((-1.0, -0.55, 0))[:2]

    def furrow_d(x, y):
        # distance au sillon (segment entre la soucoupe et 22 m derrière)
        px, py = x - 0.0, y - 0.0
        t = -(px * fx + py * fy)
        t2 = px * fx + py * fy
        along = t2
        if along < 0 or along > 22:
            return 99, along
        perp = abs(px * fy - py * fx)
        return perp, along

    def h(x, y):
        z = 0.0
        d = math.hypot(x - 0.8, y - 0.4)
        z -= 0.55 * math.exp(-(d / 3.2) ** 2)          # cratère
        z += 0.35 * math.exp(-((d - 5.2) / 1.1) ** 2)  # bourrelet de terre
        perp, along = furrow_d(x, y)
        if perp < 3:
            z -= 0.25 * math.exp(-(perp / 1.2) ** 2) * (1 - along / 26)
            z += 0.18 * math.exp(-((perp - 2.0) / 0.6) ** 2) * (1 - along / 26)
        return z + 0.06 * (vnoise(x * 0.7, y * 0.7, 2) - 0.5)

    def col(x, y):
        n = vnoise(x * 0.35, y * 0.35, 1)
        c = mix(GRASS, GRASS2, n)
        d = math.hypot(x - 0.5, y - 0.2)
        perp, along = furrow_d(x, y)
        burn = max(0.0, 1 - (d / 6.5) ** 2)
        if perp < 2.6:
            burn = max(burn, (1 - perp / 2.6) * (1 - along / 30))
        burn += 0.25 * (vnoise(x * 1.3, y * 1.3, 4) - 0.5)
        if burn > 0:
            c = mix(c, DIRT, min(1, burn * 2.2))
            c = mix(c, SCORCH, max(0, min(1, (burn - 0.25) * 1.8)))
        return c

    sc.ground(15, 0.5, h, col, cx=-3, cy=-2)
    saucer(sc, (0.6, 0.3, 0.95), yaw=75, tilt=21, glow_list=glows, soot_z=1.0)
    # débris le long du sillon
    for i in range(9):
        t = 4 + i * 2.1 + rnd.random()
        x, y = fx * t + (rnd.random() - 0.5) * 3.2, fy * t + (rnd.random() - 0.5) * 3.2
        sc.box((x, y, 0.05), (0.7 + rnd.random() * 0.6, 0.4 + rnd.random() * 0.4, 0.06),
               (0.56, 0.57, 0.56), yaw=rnd.random() * 180, pitch=rnd.random() * 25)
    # arbres couchés et brûlés le long du sillon
    for i, t in enumerate((7, 11, 15, 19)):
        side = 1 if i % 2 else -1
        x, y = fx * t + fy * side * 2.6, fy * t - fx * side * 2.6
        log(sc, x, y, 2.5 + rnd.random(), rnd.random() * 180)
        sc.cylinder((x + fy * side * 0.8, y - fx * side * 0.8, 0), 0.22, 0.9 + rnd.random() * 0.6, BURNT, seg=6, r_top=0.12)
    # forêt autour
    for _ in range(26):
        a = rnd.random() * 2 * math.pi
        d = 8.5 + rnd.random() * 6
        x, y = 0.6 + math.cos(a) * d - 3, 0.3 + math.sin(a) * d - 2
        perp, along = furrow_d(x, y)
        if perp < 4.5:
            continue
        if x + y > -1.0 and abs(x - y) < 15:
            continue  # garder la vue dégagée devant
        pine(sc, x, y, h=3.6 + rnd.random() * 1.6, rnd=rnd)
    # squelettes (zombies tués par la soucoupe) en anneau
    for i in range(7):
        a = rnd.random() * 2 * math.pi
        d = 5.5 + rnd.random() * 2
        sc.box((0.6 + math.cos(a) * d, 0.3 + math.sin(a) * d, 0.05), (0.75, 0.22, 0.07), BONE, yaw=rnd.random() * 180)
    person(sc, 5.2, 3.0)
    return [(1.4, 1.1, 1.2), (-6, -4, 0.6)]   # fumée


def scene_eclatee(sc, glows, rnd):
    """Piste 2 : coque fendue en deux, champ de débris, intérieur visible."""
    def h(x, y):
        z = 0.0
        for (cx, cy, r, dz) in ((-1.5, -1.0, 3.0, -0.35), (5.0, 3.5, 2.2, -0.25)):
            d = math.hypot(x - cx, y - cy)
            z += dz * math.exp(-(d / r) ** 2)
        return z + 0.06 * (vnoise(x * 0.7, y * 0.7, 2) - 0.5)

    def col(x, y):
        c = mix(GRASS, GRASS2, vnoise(x * 0.35, y * 0.35, 1))
        burn = 0.0
        for (cx, cy, r) in ((-1.5, -1.0, 5.5), (5.0, 3.5, 4.0), (1.8, 1.2, 3.0)):
            burn = max(burn, 1 - (math.hypot(x - cx, y - cy) / r) ** 2)
        burn += 0.3 * (vnoise(x * 1.2, y * 1.2, 5) - 0.5)
        if burn > 0:
            c = mix(c, DIRT, min(1, burn * 2))
            c = mix(c, ASH, max(0, min(1, (burn - 0.3) * 1.6)))
        return c

    sc.ground(15, 0.5, h, col, cx=-1, cy=0)
    # coque éventrée : une part de 80° manque, l'ouverture face à la caméra
    gap0, gap1 = math.radians(45 - 40), math.radians(45 + 40)
    saucer(sc, (-1.4, -0.9, 0.42), yaw=0, tilt=0, a0=gap1, a1=gap0 + 2 * math.pi, cut=True,
           glow_list=glows, soot_z=0.25)
    # dans l'ouverture : siège du pilote, console qui luit, câbles
    sc.box((-0.6, -0.1, 0.35), (0.6, 0.6, 0.45), (0.36, 0.38, 0.36), yaw=45)
    sc.box((-1.1, -0.6, 0.85), (0.7, 0.15, 0.75), (0.36, 0.38, 0.36), yaw=45)
    sc.box((-2.0, -1.5, 0.75), (1.4, 0.3, 0.5), (0.24, 0.32, 0.27), yaw=45, pitch=-20)
    glows.append(((-1.9, -1.4, 1.0), 0.9))
    for k in range(3):
        sc.cylinder((-0.2 + 0.4 * k, 0.6 - 0.3 * k, 0.15), 0.05, 1.6, (0.15, 0.15, 0.15), seg=4,
                    m=rot_matrix(30 * k, 0, 80))
    # la part arrachée, retournée à 7 m
    saucer(sc, (5.2, 3.4, 0.30), yaw=200, tilt=168, a0=gap0, a1=gap1, cut=True, crack=False, soot_z=-5)
    # débris et petits feux
    for i in range(16):
        t = rnd.random()
        x, y = lerp(-1.5, 5.0, t) + (rnd.random() - 0.5) * 5, lerp(-1.0, 3.5, t) + (rnd.random() - 0.5) * 5
        sc.box((x, y, 0.06), (0.4 + rnd.random() * 0.9, 0.3 + rnd.random() * 0.5, 0.07),
               (0.64, 0.65, 0.64) if i % 3 else (0.30, 0.31, 0.30), yaw=rnd.random() * 180, pitch=rnd.random() * 30)
    for (x, y) in ((2.0, 1.5), (-4.0, 1.5)):
        glows.append(((x, y, 0.3), 0.7, (1.0, 0.55, 0.2)))
    for _ in range(22):
        a = rnd.random() * 2 * math.pi
        d = 9 + rnd.random() * 5
        x, y = math.cos(a) * d - 1, math.sin(a) * d
        if x - y > -3 and x + y > 8:
            continue
        pine(sc, x, y, h=3.6 + rnd.random() * 1.6, burnt=(d < 10 and rnd.random() < 0.5), rnd=rnd)
    person(sc, 6.5, -1.0)
    return [(2.0, 1.5, 0.6), (-1.8, -1.2, 2.5)]


def scene_bache(sc, glows, rnd):
    """Piste 3 : sous la bâche de l'armée, cordon de sacs de sable, tentes, projecteurs."""
    def h(x, y):
        d = math.hypot(x, y)
        return -0.25 * math.exp(-(d / 4) ** 2) + 0.05 * (vnoise(x * 0.7, y * 0.7, 2) - 0.5)

    def col(x, y):
        c = mix(GRASS, GRASS2, vnoise(x * 0.35, y * 0.35, 1))
        d = math.hypot(x, y)
        burn = 1 - (d / 6.0) ** 2 + 0.25 * (vnoise(x * 1.2, y * 1.2, 5) - 0.5)
        if burn > 0:
            c = mix(c, DIRT, min(1, burn * 2))
            c = mix(c, SCORCH, max(0, min(1, (burn - 0.35) * 1.4)))
        return c

    sc.ground(15, 0.5, h, col)
    saucer(sc, (0.0, 0.0, 0.40), yaw=-30, tilt=7, glow_list=glows)

    # bâche : couvre tout sauf un secteur ouvert face à la caméra
    def tarp_col(a, k, wp):
        n = vnoise(wp[0] * 0.8, wp[1] * 0.8, 9)
        c = (0.42, 0.44, 0.30) if n < 0.45 else ((0.33, 0.31, 0.22) if n < 0.7 else (0.50, 0.50, 0.36))
        return c
    prof = [(0.0, 2.45), (1.0, 2.38), (1.9, 2.15), (2.9, 1.85), (3.8, 1.45), (4.5, 0.95), (5.0, 0.35), (5.4, -0.1)]

    def drape(a, k, r, z):
        sag = abs(math.sin(a * 4.5))          # festons entre les cordes
        return r + 0.25 * sag * (k >= 5), z - 0.22 * (1 - sag) * (k >= 3) * (k < 7)
    m = rot_matrix(0, 0, 0)

    def wrinkle(a, k):
        return False
    # ouverture : entre 20° et 95° (côté caméra = angle 45°)
    verts = sc.revolve(prof, m, (0, 0, 0.0), tarp_col, seg=56, a0=math.radians(100), a1=math.radians(370), deform=drape)
    # cordes et piquets
    for a in range(110, 375, 35):
        ar = math.radians(a)
        p = (5.0 * math.cos(ar), 5.0 * math.sin(ar), 0.0)
        q = (6.4 * math.cos(ar), 6.4 * math.sin(ar), 0.0)
        sc.cylinder(q, 0.04, 0.5, (0.35, 0.28, 0.2), seg=4)
    # cordon de sacs de sable (carré ouvert vers la caméra)
    sandbags(sc, -8, -8, 8, -8)
    sandbags(sc, -8, -8, -8, 8)
    sandbags(sc, 8, -8, 8, 1.5)
    sandbags(sc, -8, 8, -1.5, 8)
    # tentes et caisses
    tent(sc, 10.5, 2.0, 90, col=OLIVE)
    tent(sc, 3.0, 10.8, 0, col=(0.31, 0.33, 0.21))
    for i, (x, y) in enumerate(((9.6, -2.5), (10.4, -3.2), (9.8, -3.9))):
        sc.box((x, y, 0.3), (0.9, 0.6, 0.6), (0.27, 0.30, 0.20), yaw=10 * i)
    # brancard avec drap blanc (le « visiteur »)
    sc.box((6.6, 9.0, 0.45), (2.0, 0.7, 0.08), (0.40, 0.40, 0.42))
    for (dx, dy) in ((-0.9, -0.3), (0.9, -0.3), (-0.9, 0.3), (0.9, 0.3)):
        sc.cylinder((6.6 + dx, 9.0 + dy, 0), 0.03, 0.45, (0.3, 0.3, 0.3), seg=4)
    sc.box((6.5, 9.0, 0.58), (1.6, 0.6, 0.18), (0.82, 0.82, 0.78))
    sc.box((5.85, 9.0, 0.62), (0.35, 0.4, 0.22), (0.80, 0.80, 0.76))
    # groupe électrogène et projecteurs
    sc.box((-6.5, 9.8, 0.35), (1.0, 0.7, 0.7), (0.62, 0.52, 0.18))
    floodlight(sc, 7.2, -7.2, 135, glows)
    floodlight(sc, -7.2, 7.2, -45, glows)
    # zombies : un soldat, une combinaison jaune, un scientifique
    person(sc, 5.6, 4.2, col=(0.30, 0.33, 0.22), head=(0.55, 0.58, 0.50), lean=8)
    person(sc, 1.5, 6.5, col=(0.70, 0.62, 0.22), head=(0.68, 0.62, 0.30), lean=-6)
    person(sc, 11.5, 6.0, col=(0.78, 0.78, 0.76), head=(0.55, 0.58, 0.50), lean=5)
    for _ in range(20):
        a = rnd.random() * 2 * math.pi
        d = 13 + rnd.random() * 3
        x, y = math.cos(a) * d, math.sin(a) * d
        if x + y > 8:
            continue
        pine(sc, x, y, h=3.8 + rnd.random() * 1.4, rnd=rnd)
    return []


def render_panel(fn, w, h, scale, center, seed, ss=2, dusk=True):
    rnd = random.Random(seed)
    sc = Scene(w * ss, h * ss, scale * ss, center)
    if dusk:
        sc.ambient, sc.diffuse, sc.tint = 0.50, 0.42, (0.92, 0.93, 1.0)
    glows = []
    smoke = fn(sc, glows, rnd)
    pix = sc.image()
    pix, W, H = downsample(pix, sc.w, sc.h, ss)
    proj = lambda p: (sc.project(p)[0] / ss, sc.project(p)[1] / ss)
    # lueurs (vertes par défaut)
    for g in glows:
        p, k = g[0], g[1]
        col = g[2] if len(g) > 2 else GREEN
        x, y = proj(p)
        glow(pix, W, H, x, y, 26 * scale / 24, col, 0.30 * k)
        glow(pix, W, H, x, y, 70 * scale / 24, col, 0.07 * k)
    # fumée
    for (sx, sy, sz) in smoke:
        for i in range(9):
            x, y = proj((sx - i * 0.7, sy + i * 0.2, sz + i * 0.8))
            blob(pix, W, H, x, y, (10 + i * 4) * scale / 24, (0.50, 0.50, 0.51), 0.16 - i * 0.014)
    return grade(pix), W, H


def main(out_dir):
    W, H = 440, 340
    panels = [
        render_panel(scene_plantee, W, H, 21, (-1.5, -1.0), 11),
        render_panel(scene_eclatee, W, H, 21, (0.8, 0.6), 12),
        render_panel(scene_bache, W, H, 17, (1.2, 1.2), 13),
    ]
    gap = 8
    TW, TH = W * 3 + gap * 4, H + gap * 2
    canvas = [(0.13, 0.13, 0.14)] * (TW * TH)
    for n, (pix, w, h) in enumerate(panels):
        ox, oy = gap + n * (W + gap), gap
        for y in range(h):
            canvas[(oy + y) * TW + ox: (oy + y) * TW + ox + w] = pix[y * w:(y + 1) * w]
        label(canvas, TW, TH, ox + 10, oy + 10, str(n + 1), size=5)
    write_png(out_dir + "/croquis_epave_3_pistes.png", TW, TH, canvas)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
