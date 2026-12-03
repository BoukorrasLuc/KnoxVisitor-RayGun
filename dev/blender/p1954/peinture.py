"""Peinture de la texture du pistolet de 1954 (repris de la maquette paint.py de la page de choix, réduit aux
matières de la version V1, plus le bout de ruban adhésif « 2 amplis »).

Paint the diffuse texture from baked passes, in the vanilla PZ way (style-pz.md § 5):
base colour in the game palette, printed/grain patterns, AO baked in, soft painted top light, edge wear,
chips, rust, grime, mid-scale blots and fine grain. No gloss, no glow, no pure white.

Inputs (arrays R x R, row 0 = bottom of the texture as Blender bakes it):
  pos (R,R,3) object-space position, nrm (R,R,3) normal, cat (R,R) int category id, part (R,R) int part index,
  ao (R,R), edge (R,R), mask (R,R) bool (texel covered by an island).
"""
import numpy as np

# category -> (id, class, base colour sRGB)
CATS = {
    "litho":      (1, "paint", (182, 168, 134)),
    "flange":     (2, "metal", (140, 138, 130)),
    "tin":        (3, "metal", (138, 137, 131)),
    "tin_red":    (4, "paint", (122, 62, 50)),
    "bulb":       (5, "glass", (176, 172, 154)),
    "tape":       (6, "soft",  (46, 44, 42)),
    "wire_red":   (8, "soft",  (112, 56, 47)),
    "wire_black": (9, "soft",  (44, 41, 39)),
    "amp":        (10, "amp",  (66, 66, 68)),
}
ID2CAT = {v[0]: k for k, v in CATS.items()}


# ------------------------------------------------------------------ noise
def _hash(ix, iy, iz, seed):
    h = (ix * 73856093) ^ (iy * 19349663) ^ (iz * 83492791) ^ (seed * 2654435761)
    h = (h ^ (h >> 13)) * 1274126177
    h = h ^ (h >> 16)
    return (h & 0xFFFFFF).astype(np.float32) / float(0xFFFFFF)


def vnoise(P, scale, seed=1):
    Q = P * scale
    i0 = np.floor(Q).astype(np.int64); f = Q - i0
    u = f * f * (3 - 2 * f)
    out = 0.0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (u[..., 0] if dx else 1 - u[..., 0]) * (u[..., 1] if dy else 1 - u[..., 1]) * \
                    (u[..., 2] if dz else 1 - u[..., 2])
                out = out + w * _hash(i0[..., 0] + dx, i0[..., 1] + dy, i0[..., 2] + dz, seed)
    return out


def fbm(P, scale, seed=1, octaves=3):
    s, a, tot, out = scale, 1.0, 0.0, 0.0
    for k in range(octaves):
        out = out + a * vnoise(P, s, seed + 17 * k)
        tot += a; s *= 2.1; a *= 0.5
    return out / tot


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def mix(c, col, k):
    k = np.asarray(k, np.float32)
    if k.ndim == c.ndim - 1:
        k = k[..., None]
    return c + (np.asarray(col, np.float32) - c) * k


# ------------------------------------------------------------------ special patterns
def litho(pos, nrm):
    """Faded tin-litho print : cream body, red grip with printed checkering, concentric rings on the rear dome,
    blue-grey band along the body, printed panel lines, small printed stars."""
    y, z = pos[..., 1], pos[..., 2]
    c = np.zeros(pos.shape[:-1] + (3,), np.float32) + np.array((182, 168, 134), np.float32)
    red = np.array((120, 61, 50), np.float32)
    dred = np.array((90, 46, 39), np.float32)
    blue = np.array((84, 96, 102), np.float32)
    grip = z < 0.002
    c = np.where(grip[..., None], red, c)
    k = 1.0 / 0.0055
    chk = (np.abs(((y + z) * k) % 1.0 - 0.5) > 0.40) | (np.abs(((y - z) * k) % 1.0 - 0.5) > 0.40)
    c = np.where((grip & chk & (z < -0.004))[..., None], dred, c)
    r = np.hypot(y + 0.012, z - 0.028)
    dome = (y < -0.004) & (z > 0.004) & (r < 0.026)
    ring = (np.floor(r / 0.0042) % 2 == 1)
    c = np.where((dome & ring)[..., None], red, c)
    c = np.where((dome & (r < 0.0035))[..., None], blue, c)
    band = (z > 0.023) & (z < 0.032) & (y > 0.000)
    c = np.where(band[..., None], blue, c)
    line = ((np.abs(z - 0.0405) < 0.0007) | (np.abs(z - 0.0145) < 0.0007)) & (y > 0.004) & (y < 0.090)
    c = np.where(line[..., None], np.array((86, 70, 56), np.float32), c)
    # printed stars on the cream panel between the lines
    g = 0.0072
    gy, gz = np.floor(y / g), np.floor(z / g)
    h = _hash(gy.astype(np.int64), gz.astype(np.int64), np.zeros_like(gy, np.int64), 5)
    cy, cz = (gy + 0.3 + 0.4 * h) * g, (gz + 0.3 + 0.4 * _hash(gy.astype(np.int64), gz.astype(np.int64),
                                                               np.ones_like(gy, np.int64), 6)) * g
    star = (h < 0.45) & (np.hypot(y - cy, z - cz) < 0.0010) & (z > 0.033) & (z < 0.0395) & (y > 0.006)
    c = np.where(star[..., None], np.array((124, 58, 46), np.float32), c)
    side = np.abs(nrm[..., 0]) > 0.55
    c = np.where(side[..., None], c, np.array((140, 74, 60), np.float32))      # rims : printed red
    return note_adhesif(pos, nrm, c)


# Le bout de ruban adhésif de papier, collé sur le flanc droit de la crosse rouge (clair sur rouge : il se voit
# en jeu) : au crayon, « 2 amplis » (l'infobulle le dit en toutes lettres). Coordonnées de dessin ; à 128 px, un
# trait de crayon fait 1 pixel.
NOTE_CENTRE = (0.0125, -0.0225)      # (y, z) sur le flanc
NOTE_DEMI = (0.0135, 0.0056)         # demi-longueur, demi-hauteur
NOTE_ANGLE = -8.0                    # degrés


def _segments_dist(u, v, pts):
    d = np.full(u.shape, 1.0, np.float32)
    for (u0, v0), (u1, v1) in zip(pts[:-1], pts[1:]):
        du, dv = u1 - u0, v1 - v0
        L2 = du * du + dv * dv
        t = np.clip(((u - u0) * du + (v - v0) * dv) / L2, 0.0, 1.0)
        d = np.minimum(d, np.hypot(u - (u0 + t * du), v - (v0 + t * dv)))
    return d


def note_adhesif(pos, nrm, c):
    y, z = pos[..., 1], pos[..., 2]
    a = np.radians(NOTE_ANGLE)
    u = (y - NOTE_CENTRE[0]) * np.cos(a) + (z - NOTE_CENTRE[1]) * np.sin(a)
    v = -(y - NOTE_CENTRE[0]) * np.sin(a) + (z - NOTE_CENTRE[1]) * np.cos(a)
    flanc = (nrm[..., 0] > 0.55) & (pos[..., 0] > 0)
    ruban = flanc & (np.abs(u) < NOTE_DEMI[0]) & (np.abs(v) < NOTE_DEMI[1])
    bord = ruban & ((np.abs(u) > NOTE_DEMI[0] - 0.0011) | (np.abs(v) > NOTE_DEMI[1] - 0.0009))
    out = np.where(ruban[..., None], np.array((166, 154, 122), np.float32), c)
    out = np.where(bord[..., None], np.array((146, 134, 104), np.float32), out)
    # « 2 » puis « amplis » en écriture penchée (des traits de crayon, pas des lettres lisibles à 128 px)
    deux = [(-0.0095, 0.0022), (-0.0080, 0.0030), (-0.0066, 0.0021), (-0.0070, 0.0006), (-0.0094, -0.0026),
            (-0.0064, -0.0026)]
    mot = [(-0.0045, -0.0016), (-0.0036, 0.0006), (-0.0028, -0.0018), (-0.0019, 0.0004), (-0.0010, -0.0019),
           (0.0000, 0.0003), (0.0011, -0.0018), (0.0021, 0.0005), (0.0031, -0.0018), (0.0040, 0.0010),
           (0.0049, -0.0019), (0.0060, 0.0002), (0.0072, -0.0016), (0.0084, -0.0004)]
    trait = ruban & ((_segments_dist(u, v, deux) < 0.00055) | (_segments_dist(u, v, mot) < 0.00045))
    out = np.where(trait[..., None], np.array((92, 90, 88), np.float32), out)
    return out


def radial(pos, part, parts, mask_cat):
    """Radius from the part axis and position along it, per texel (for round parts)."""
    rho = np.zeros(pos.shape[:-1], np.float32); along = np.zeros_like(rho)
    for i, p in enumerate(parts):
        sel = (part == i) & mask_cat
        if not sel.any():
            continue
        v = pos[sel] - np.array(p["center"], np.float32)
        ax = np.array(p["axis"], np.float32)
        a = v @ ax
        rho[sel] = np.linalg.norm(v - a[:, None] * ax[None], axis=1)
        along[sel] = a
    return rho, along


def special(cat, pos, nrm, part, parts, c, cid):
    """Per-category patterns over the base colour."""
    sel = cid == CATS[cat][0]
    if not sel.any():
        return c
    if cat == "litho":
        c = np.where(sel[..., None], litho(pos, nrm), c)
    elif cat == "amp":
        rho, along = radial(pos, part, parts, sel)
        rr = rho / 0.0092
        cone = np.array((60, 60, 62), np.float32) * (0.92 + 0.10 * (np.floor(rr * 7) % 2))[..., None]
        col = np.where((rr > 0.80)[..., None], np.array((104, 102, 98), np.float32), cone)
        col = np.where((rr < 0.20)[..., None], np.array((50, 50, 52), np.float32), col)
        back = along < -0.0005
        col = np.where(back[..., None], np.array((84, 82, 78), np.float32), col)
        c = np.where(sel[..., None], col, c)
    return c


# ------------------------------------------------------------------ the painter
def paint(B, parts, seed=7):
    pos, nrm, cid, part = B["pos"], B["nrm"], B["cat"], B["part"]
    ao, edge = np.clip(B["ao"], 0, 1), np.clip(B["edge"], 0, 1)
    R = cid.shape[0]
    c = np.zeros((R, R, 3), np.float32) + 128.0
    klass = np.full(cid.shape, "", object)
    for name, (i, kl, col) in CATS.items():
        sel = cid == i
        c[sel] = col
        klass[sel] = kl
    for name in CATS:
        c = special(name, pos, nrm, part, parts, c, cid)
    is_ = {k: (klass == k) for k in ("paint", "metal", "glass", "soft", "amp", "plastic", "paper", "wood")}

    nz = nrm[..., 2]
    blot = fbm(pos, 70.0, seed + 3)
    chips = fbm(pos, 900.0, seed + 5, 2)
    rustn = fbm(pos, 260.0, seed + 9, 3)
    convex = edge * smooth(0.55, 0.92, ao)

    # edge wear and chips
    k = np.clip(convex * 1.8, 0, 1)
    c = np.where(is_["paint"][..., None], mix(c, (150, 148, 140), k * 0.75), c)
    chip = (chips > 0.62) & (convex > 0.10) & is_["paint"]
    c = np.where(chip[..., None], mix(c, (120, 118, 112), 0.65), c)
    c = np.where(is_["metal"][..., None], mix(c, np.clip(c * 1.18, 0, 255), k * 0.6), c)
    c = np.where(is_["plastic"][..., None], mix(c, np.clip(c * 1.20 + 8, 0, 255), k * 0.45), c)
    c = np.where(is_["wood"][..., None], mix(c, np.clip(c * 1.12 + 10, 0, 255), k * 0.6), c)
    c = np.where(is_["paper"][..., None], mix(c, (170, 160, 136), k * 0.5), c)
    # rust on tin and paint (lower parts and crevices more)
    low = 1 - smooth(-0.02, 0.05, pos[..., 2])
    rk = np.clip((rustn - (0.64 - 0.08 * low - 0.06 * (1 - ao))) * 3.2, 0, 0.75)
    rk = rk * (is_["metal"] | is_["paint"])
    c = mix(c, (110, 70, 46), rk)
    # baked AO (never black), painted top light, mid-scale blots
    c = c * (0.60 + 0.40 * ao ** 1.2)[..., None]
    light = np.where(nz > 0.55, 1.10, np.where(nz < -0.55, 0.84, 0.97 + 0.05 * nz))
    c = c * light[..., None]
    c = c * (0.91 + 0.18 * smooth(0.3, 0.7, blot))[..., None]
    # grime in crevices, dust on top
    grime = (1 - ao) * (0.5 + 0.5 * blot)
    c = mix(c, (88, 76, 58), np.clip(grime * 0.55, 0, 0.5) * (~is_["glass"]))
    c = np.where((nz > 0.5)[..., None], mix(c, (130, 120, 98), 0.10 * (0.5 + blot)), c)
    # glass : frosted, a soft lighter middle, no white
    c = np.where(is_["glass"][..., None], np.minimum(c, 196), c)
    c = np.clip(c, 22, 214)
    return c


def grain(c, seed=991, amp=5.0):
    rng = np.random.default_rng(seed)
    g = (rng.random(c.shape[:2], dtype=np.float32) - 0.5) * 2 * amp
    return np.clip(c + g[..., None] * np.array((1.0, 1.0, 0.92), np.float32), 0, 255)


def down(a, k):
    h, w = a.shape[:2]
    return a.reshape(h // k, k, w // k, k, -1).mean(axis=(1, 3))
