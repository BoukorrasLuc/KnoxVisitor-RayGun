"""Cherche des endroits pour le site du crash (Retro Ray Gun 0.3) dans les fichiers de carte du jeu 42.22.2.

Lecture seule des fichiers du jeu. Critères, case par case (lotpack, lu comme IsoLot.load) :
  - empreinte de la scène (carré de 2R+1 cases) : toutes les cases existent à z=0, sol naturel (herbe, terre,
    sable : propriété natureFloor / grassFloor / FloorMaterial Grass* Dirt* Sand), pas d'eau, pas de route, aucune
    pièce (room -1), aucun mur / meuble / clôture / objet construit, rien aux étages au-dessus ;
  - aucun bâtiment (pièces des .lotheader) à moins de BUILD_D cases du centre ;
  - zone du jeu (objects.lua) au centre : Forest, DeepForest ou FarmLand ; pas de TownZone, Nav (route),
    TrailerPark, Ranch, Farm, ZoneStory, WaterZone, WaterFlow sur l'empreinte + marge ;
  - étiquette de ville (worldmap-annotations.lua) à plus de TOWN_D cases ;
  - une route (zone Nav) à moins de ROAD_D cases (on y va en voiture puis à pied).
Usage (Python standard, lecture seule ; utilise ~/.claude/skills/pz-mod-docs/scripts) :
  python3 -I -B dev/find_sites.py --mod [media du mod]   vérifie les endroits de RetroRayGun.Site.SPOTS (RRG_Site.lua)
  python3 -I -B dev/find_sites.py --check x,y ...        vérifie des endroits donnés
  python3 -I -B dev/find_sites.py [--top 40]             cherche des candidats sur toute la carte (≈ 10 min)
Les fondus de sol (blends_natural en 2e tuile) comptent comme sol naturel.
"""
import os, re, sys, math, struct, json
from collections import defaultdict

SKILL = os.path.expanduser("~/.claude/skills/pz-mod-docs/scripts")
sys.path.insert(0, SKILL)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pz_lotheader as LH
import pz_where as W
import pz_tiles as TL

MEDIA = os.path.expanduser("~/Library/Application Support/Steam/steamapps/common/ProjectZomboid/"
                           "Project Zomboid.app/Contents/Java/media")
MAPDIR = os.path.join(MEDIA, "maps", "Muldraugh, KY")
R = 13            # demi-côté de la scène (27 x 27 cases)
BUILD_D = 70      # pas de bâtiment à moins de ... cases
TOWN_D = 650      # pas d'étiquette de ville à moins de ... cases
ROAD_D = 220      # une route à moins de ... cases
BAD_ZONES = {"TownZone", "Nav", "TrailerPark", "Ranch", "Farm", "ZoneStory", "WaterZone", "WaterFlow",
             "Basement", "LootZone", "ParkingStall", "Mannequin", "SpawnPoint"}
GOOD_CENTER = {"Forest", "DeepForest", "FarmLand"}
NATURAL_PREFIX = ("vegetation_foliage", "vegetation_groundcover", "vegetation_trees", "jumbo_tree", "e_",
                  "d_plants", "blends_grassoverlays", "blends_natural", "d_generic", "boulders", "vegetation_wild")
TREE_PREFIX = ("vegetation_trees", "jumbo_tree", "e_")

TILES = TL.load()


# ------------------------------------------------------------------ cellules, bâtiments
def cells():
    out = set()
    for fn in os.listdir(MAPDIR):
        m = re.match(r"(-?\d+)_(-?\d+)\.lotheader$", fn)
        if m:
            out.add((int(m.group(1)), int(m.group(2))))
    return out


CELLS = cells()
HEADERS = {}


def header(cx, cy):
    if (cx, cy) not in HEADERS:
        HEADERS[(cx, cy)] = LH.parse(os.path.join(MAPDIR, "%d_%d.lotheader" % (cx, cy)), want_tiles=True)
    return HEADERS[(cx, cy)]


def building_chunks():
    """Chunks 8x8 qui contiennent au moins une case de pièce (tous étages)."""
    out = set()
    for cx, cy in CELLS:
        h = header(cx, cy)
        for r in h["rooms"]:
            for x, y, w, hh in r["rects"]:
                for X in range(x // 8, (x + w - 1) // 8 + 1):
                    for Y in range(y // 8, (y + hh - 1) // 8 + 1):
                        out.add((X, Y))
    return out


# ------------------------------------------------------------------ zones (objects.lua)
ZRE = re.compile(r'type = "([A-Za-z]*)"(.*)$')


def load_zones():
    zones = []
    for line in open(os.path.join(MAPDIR, "objects.lua"), encoding="utf-8", errors="replace"):
        m = ZRE.search(line)
        if not m:
            continue
        t, rest = m.group(1), m.group(2)
        g = re.search(r'geometry = "([a-z]+)"', rest)
        if g:
            pts = [int(v) for v in re.findall(r"-?\d+", rest.split("points = {", 1)[1].split("}", 1)[0])]
            xy = list(zip(pts[0::2], pts[1::2]))
            lw = re.search(r"lineWidth = (\d+)", rest)
            zones.append({"type": t, "geom": g.group(1), "pts": xy, "lw": int(lw.group(1)) if lw else 1,
                          "bbox": (min(p[0] for p in xy), min(p[1] for p in xy),
                                   max(p[0] for p in xy), max(p[1] for p in xy))})
        else:
            v = dict(re.findall(r"(x|y|width|height) = (-?\d+)", rest))
            if "x" not in v:
                continue
            x, y, w, h = int(v["x"]), int(v["y"]), int(v.get("width", 1)), int(v.get("height", 1))
            zones.append({"type": t, "geom": "rect", "bbox": (x, y, x + w - 1, y + h - 1)})
    return zones


def pip(x, y, pts):
    inside = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]; xj, yj = pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-9) + xi:
            inside = not inside
        j = i
    return inside


def seg_d(x, y, a, b):
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    L2 = dx * dx + dy * dy
    t = 0 if L2 == 0 else max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / L2))
    return math.hypot(x - (x1 + t * dx), y - (y1 + t * dy))


def zone_dist(z, x, y):
    """0 si (x, y) est dans la zone, sinon distance approchée."""
    x0, y0, x1, y1 = z["bbox"]
    if z["geom"] == "rect":
        dx = max(x0 - x, 0, x - x1); dy = max(y0 - y, 0, y - y1)
        return math.hypot(dx, dy)
    if z["geom"] == "polygon":
        if x0 <= x <= x1 and y0 <= y <= y1 and pip(x + 0.5, y + 0.5, z["pts"]):
            return 0.0
        pts = z["pts"]
        return min(seg_d(x, y, pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts)))
    pts = z["pts"]  # polyline
    d = min(seg_d(x, y, pts[i], pts[i + 1]) for i in range(len(pts) - 1)) if len(pts) > 1 else 1e9
    return max(0.0, d - z["lw"] / 2)


ZONES = load_zones()
ZB = defaultdict(list)  # seau de 256 cases -> zones
for i, z in enumerate(ZONES):
    x0, y0, x1, y1 = z["bbox"]
    for X in range(x0 // 256 - 1, x1 // 256 + 2):
        for Y in range(y0 // 256 - 1, y1 // 256 + 2):
            ZB[(X, Y)].append(i)


def zones_near(x, y, d):
    seen = set()
    out = []
    for X in range((x - d) // 256, (x + d) // 256 + 1):
        for Y in range((y - d) // 256, (y + d) // 256 + 1):
            for i in ZB.get((X, Y), ()):
                if i in seen:
                    continue
                seen.add(i)
                z = ZONES[i]
                x0, y0, x1, y1 = z["bbox"]
                if x0 - d <= x <= x1 + d and y0 - d <= y <= y1 + d:
                    dd = zone_dist(z, x, y)
                    if dd <= d:
                        out.append((z["type"], dd))
    return out


# ------------------------------------------------------------------ lotpack (IsoLot.load)
SQ = {}


SQ_ORDER = []


def load_cell_squares(cx, cy):
    if (cx, cy) in SQ:
        return SQ[(cx, cy)]
    while len(SQ_ORDER) >= 6:          # petite mémoire : 6 cellules gardées
        SQ.pop(SQ_ORDER.pop(0), None)
    SQ_ORDER.append((cx, cy))
    out = {}
    h = header(cx, cy)
    names, mn, mx = h["tiles"], h["min_level"], h["max_level"]
    d = open(os.path.join(MAPDIR, "world_%d_%d.lotpack" % (cx, cy)), "rb").read()
    assert d[:4] == b"LOTP"
    ri = lambda o: struct.unpack_from("<i", d, o)[0]
    for ix in range(32):
        for iy in range(32):
            p = ri(12 + (ix * 32 + iy) * 8)
            skip = 0
            for z in range(mn, mx + 1):
                for x in range(8):
                    for y in range(8):
                        if skip > 0:
                            skip -= 1; continue
                        c = ri(p); p += 4
                        if c == -1:
                            skip = ri(p); p += 4
                            if skip > 0:
                                skip -= 1
                            continue
                        if c > 1:
                            room = ri(p); p += 4
                            if z <= 3:
                                tl = tuple(names[ri(p + 4 * k)] for k in range(c - 1))
                                out[(cx * 256 + ix * 8 + x, cy * 256 + iy * 8 + y, z)] = (room, tl)
                            p += 4 * (c - 1)
    SQ[(cx, cy)] = out
    return out


def square(x, y, z=0):
    c = (x // 256, y // 256)
    if c not in CELLS:
        return None
    return load_cell_squares(*c).get((x, y, z))


def classify(x, y):
    """('ok'|raison, arbre?)"""
    s = square(x, y, 0)
    if s is None:
        return "vide", False
    room, tl = s
    if room != -1:
        return "pièce", False
    tree = False
    for i, t in enumerate(tl):
        p = TILES.get(t, {})
        if "water" in p or p.get("FloorMaterial") == "Water":
            return "eau", False
        if i == 0:
            fm = p.get("FloorMaterial", "")
            if t.startswith(("blends_street", "floors_exterior_street")) or fm.startswith("Road"):
                return "route", False
            if not ("natureFloor" in p or "grassFloor" in p or fm.startswith(("Grass", "Dirt", "Sand"))):
                return "sol:" + t, False
            continue
        if t.startswith(TREE_PREFIX):
            tree = True
            continue
        if t.startswith(NATURAL_PREFIX):
            continue
        return "objet:" + t, False
    return "ok", tree


def above_free(x, y, cx_levels=(1, 2, 3)):
    return all(square(x, y, z) is None for z in cx_levels)


def check(x, y, r=R, verbose=False):
    res = {"x": x, "y": y}
    # 1. zones
    zn = zones_near(x, y, r + 6)
    center = [t for t, d in zn if d == 0]
    res["center_zones"] = sorted(set(center))
    bad = sorted(set(t for t, d in zn if t in BAD_ZONES))
    res["bad_zones"] = bad
    roads = [d for t, d in zones_near(x, y, ROAD_D) if t == "Nav"]
    res["road_d"] = round(min(roads)) if roads else None
    # 2. villes
    labels, lou = W.load_labels(MEDIA) if "LBL" not in globals() else LBL
    towns = sorted((math.hypot(x - lx, y - ly), t) for t, s, lx, ly in labels if s == "text-town")
    res["town"] = (towns[0][1], round(towns[0][0])) if towns else None
    res["in_louisville"] = any(rx <= x < rx + w and ry <= y < ry + h for rx, ry, w, h in lou)
    # 3. bâtiments
    bd = None
    for X in range((x - BUILD_D - 8) // 8, (x + BUILD_D + 8) // 8 + 1):
        for Y in range((y - BUILD_D - 8) // 8, (y + BUILD_D + 8) // 8 + 1):
            if (X, Y) in BCH:
                d = math.hypot(max(X * 8 - x, 0, x - X * 8 - 7), max(Y * 8 - y, 0, y - Y * 8 - 7))
                bd = d if bd is None else min(bd, d)
    res["building_d"] = None if bd is None else round(bd)
    # 4. cases
    reasons = defaultdict(int)
    trees = 0; inner_trees = 0
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            k, tr = classify(x + dx, y + dy)
            if k != "ok":
                reasons[k.split(":")[0] if not verbose else k] += 1
            if tr:
                trees += 1
                if abs(dx) <= 6 and abs(dy) <= 6:
                    inner_trees += 1
            if not above_free(x + dx, y + dy):
                reasons["étage"] += 1
    res["bad_squares"] = dict(reasons)
    res["trees"] = trees
    res["inner_trees"] = inner_trees
    res["ok"] = (not reasons and not bad and (bd is None or bd >= BUILD_D) and res["road_d"] is not None
                 and (not towns or towns[0][0] >= TOWN_D) and not res["in_louisville"]
                 and any(t in GOOD_CENTER for t in center))
    return res


LBL = W.load_labels(MEDIA)
BCH = building_chunks()

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--mod" in args:
        i = args.index("--mod")
        media = args[i + 1] if len(args) > i + 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                                                    "mod/Contents/mods/RetroRayGun/42/media")
        src = open(os.path.join(media, "lua/shared/RetroRayGun/RRG_Site.lua"), encoding="utf-8").read()
        spots = re.findall(r'id = "(\w+)",\s*x = (\d+),\s*y = (\d+)', src)
        bad = 0
        for sid, x, y in spots:
            r = check(int(x), int(y), r=14)
            print(sid, x, y, "OK" if r["ok"] else "PAS BON", json.dumps({k: r[k] for k in (
                "center_zones", "road_d", "building_d", "town", "bad_squares", "bad_zones")}, ensure_ascii=False))
            bad += 0 if r["ok"] else 1
        print("%d endroits, %d pas bons" % (len(spots), bad))
        sys.exit(1 if bad else 0)
    if "--check" in args:
        for a in args[args.index("--check") + 1:]:
            x, y = map(int, a.split(","))
            print(json.dumps(check(x, y, verbose=True), ensure_ascii=False))
        sys.exit(0)
    top = int(args[args.index("--top") + 1]) if "--top" in args else 40
    step = 48
    xs = [c[0] for c in CELLS]; ys = [c[1] for c in CELLS]
    found = []
    n = 0
    cand = []
    for X in range(min(xs) * 256 + 64, (max(xs) + 1) * 256 - 64, step):
        for Y in range(min(ys) * 256 + 64, (max(ys) + 1) * 256 - 64, step):
            if (X // 256, Y // 256) in CELLS:
                cand.append((X, Y))
    cand.sort(key=lambda p: (p[0] // 256, p[1] // 256))
    for X, Y in cand:
        if True:
            # filtres rapides
            towns = min((math.hypot(X - lx, Y - ly) for t, s, lx, ly in LBL[0] if s == "text-town"), default=1e9)
            if towns < TOWN_D:
                continue
            near_b = any((cx, cy) in BCH for cx in range((X - BUILD_D) // 8, (X + BUILD_D) // 8 + 1)
                         for cy in range((Y - BUILD_D) // 8, (Y + BUILD_D) // 8 + 1))
            if near_b:
                continue
            zc = [t for t, d in zones_near(X, Y, 0)]
            if not any(t in GOOD_CENTER for t in zc):
                continue
            n += 1
            res = check(X, Y)
            if res["ok"]:
                found.append(res)
    print("candidats testés", n, "bons", len(found), file=sys.stderr)
    json.dump(found, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "found.json"), "w"), ensure_ascii=False)
    for r in sorted(found, key=lambda r: (r["inner_trees"], r["trees"]))[:top]:
        print(json.dumps(r, ensure_ascii=False))
