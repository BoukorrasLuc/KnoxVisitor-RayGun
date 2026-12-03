"""Le pistolet de 1954, version V1 « tôle lithographiée » (choix du joueur, 03/12/2026), en pièces low-poly.

Repris tel quel de la maquette montrée sur la page de choix (variants.py, fonction v1), avec deux états :
  « unfinished » (inachevé) : deux coupelles de tôle vides sur le dessus, deux fils qui pendent ;
  « finished » (terminé)    : un ampli rond dans chaque coupelle (comme l'Amplificateur du jeu), un fil entre les deux.

Repère des pièces : +Y avant (canon), +Z haut, +X côté droit (les coupelles penchent de ce côté). Coordonnées « de
dessin » ; pistolet1954.py les met à l'échelle (ECHELLE) et cale la crosse sur celle du M9 du jeu.
Formes et impressions originales : aucun jouet, film ou marque n'est copié.
"""
import math
from mathutils import Matrix, Vector
import geo
from geo import Part

ECHELLE = 0.84          # dessin -> modèle du jeu (longueur 0,155, comme le M9 : 0,151)
AMP_R = 0.0100          # rayon d'un ampli posé
AXE_CANON_Z = 0.027     # hauteur de l'axe du canon (dessin)
COUPELLES_Y = (0.020, 0.052)
INCLINAISON = 40.0      # degrés : les coupelles penchent vers le côté droit (+X)


def offset_poly(pts, d):
    """Décale un polygone (sens trigonométrique) vers l'extérieur de d (onglets bornés)."""
    n = len(pts); out = []
    for i in range(n):
        p0, p1, p2 = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[(i + 1) % n])
        e1 = (p1 - p0).normalized(); e2 = (p2 - p1).normalized()
        n1 = Vector((e1.y, -e1.x)); n2 = Vector((e2.y, -e2.x))
        m = (n1 + n2)
        m = m.normalized() if m.length > 1e-6 else n1
        k = d / max(0.35, m.dot(n1))
        q = p1 + m * k
        out.append((q.x, q.y))
    return out


def amp_driver(c, ax, r=AMP_R, seg=8):
    """Un ampli tel que le joueur le pose : un haut-parleur rond (saladier, cône, cache-poussière), comme
    l'Amplificateur du jeu (Base.Amplifier)."""
    c, ax = Vector(c), Vector(ax).normalized()
    bm = geo.cup(c - ax * 0.003, c + ax * 0.0030, r, wall=0.0016, depth=0.0030, seg=seg, dish=True, cap_r=0.0007,
                 back=False)
    return Part(bm, "amp", c + ax * 0.0030, ax, "amp")


def wire(points, cat="wire_red", r=0.0009):
    return Part(geo.tube(points, r, 3), cat, points[0], (0, 0, 1), "wire")


def axe_coupelle():
    a = math.radians(INCLINAISON)
    return Vector((math.sin(a), 0, math.cos(a)))


def pieces(state):
    """Les pièces du pistolet (state = "unfinished" ou "finished")."""
    P = []
    outline = [(0.030, -0.060), (0.034, -0.035), (0.038, -0.010), (0.044, -0.003), (0.088, 0.004),
               (0.094, 0.013), (0.094, 0.040), (0.082, 0.048), (0.040, 0.052), (0.000, 0.054),
               (-0.018, 0.050), (-0.029, 0.041), (-0.034, 0.027), (-0.031, 0.013), (-0.021, 0.003),
               (-0.013, -0.010), (-0.009, -0.035), (-0.005, -0.058), (0.003, -0.064), (0.016, -0.066),
               (0.026, -0.064)]
    # deux demi-coques de tôle imprimée serties sur un rebord
    P.append(Part(geo.prism(outline, -0.0095, 0.0095, chamfer=0.0022), "litho", (0.02, 0, 0.02), (1, 0, 0), "shell"))
    P.append(Part(geo.prism(offset_poly(outline, 0.0016), -0.0011, 0.0011, caps=False), "flange", (0, 0, 0),
                  (1, 0, 0), "seam"))
    # canon, deux bagues rouges, réflecteur et ampoule de lampe de poche
    z = AXE_CANON_Z
    P.append(Part(geo.cyl((0, 0.090, z), (0, 0.140, z), 0.0088, seg=10), "tin", (0, 0.115, z), (0, 1, 0)))
    for y in (0.106, 0.124):
        P.append(Part(geo.cyl((0, y - 0.0022, z), (0, y + 0.0022, z), 0.0122, seg=8), "tin_red",
                      (0, y, z), (0, 1, 0)))
    P.append(Part(geo.cup((0, 0.137, z), (0, 0.151, z), 0.0095, r1=0.0158, wall=0.0012, depth=0.009, seg=8,
                          back=False), "tin", (0, 0.151, z), (0, 1, 0), "reflector"))
    P.append(Part(geo.sphere((0, 0.1455, z), 0.0062, u=6, v=4, scale=(1, 1.15, 1)), "bulb", (0, 0.1455, z)))
    # aileron arrière (tôle peinte en rouge)
    P.append(Part(geo.prism([(-0.024, 0.047), (-0.004, 0.053), (-0.020, 0.059), (-0.033, 0.062)], -0.0007, 0.0007),
                  "tin_red", (0, -0.02, 0.06), (1, 0, 0), "fin"))
    # détente
    P.append(Part(geo.prism([(0.040, -0.004), (0.046, -0.004), (0.041, -0.019), (0.037, -0.017)], -0.002, 0.002),
                  "tin_red", (0, 0.042, -0.01), (1, 0, 0), "trigger"))
    # pontet : une bande de tôle pliée
    P.append(Part(geo.tube([(0, 0.064, 0.004), (0, 0.061, -0.011), (0, 0.053, -0.018), (0, 0.041, -0.019),
                            (0, 0.034, -0.013)], 0.0019, 4), "tin_red", (0, 0.05, -0.012), (1, 0, 0), "guard"))
    # chatterton autour du bas de la crosse (il tient la trappe des piles)
    rot = Matrix.Rotation(math.radians(-8), 4, "X")
    P.append(Part(geo.box(Vector((0.0, 0.012, -0.053)), (0.0215, 0.040, 0.010), rot=rot), "tape",
                  (0, 0.012, -0.053), (0, 0, 1), "tape"))
    # les deux supports d'amplis : coupelles de tôle rivées sur le dessus, penchées de 40 degrés vers la droite
    ax = axe_coupelle()
    for y in COUPELLES_Y:
        base = Vector((0.0015, y, 0.049))
        P.append(Part(geo.cup(base, base + ax * 0.0090, 0.0112, wall=0.0012, depth=0.0058, seg=8, back=False), "tin",
                      base + ax * 0.0090, ax, "cup"))
    if state == "unfinished":
        # fils libres, bouts torsadés, qui sortent des coupelles vides
        P.append(wire([(0.0040, 0.016, 0.053), (0.0090, 0.012, 0.058), (0.0150, 0.008, 0.059), (0.0200, 0.006, 0.054)]))
        P.append(wire([(0.0045, 0.050, 0.053), (0.0105, 0.057, 0.058), (0.0175, 0.063, 0.058), (0.0210, 0.068, 0.052)],
                      "wire_black"))
    else:
        for y in COUPELLES_Y:
            base = Vector((0.0015, y, 0.049))
            P.append(amp_driver(base + ax * 0.0085, ax))
        P.append(wire([(0.0060, 0.027, 0.060), (0.0085, 0.033, 0.062), (0.0085, 0.040, 0.062), (0.0060, 0.045, 0.060)]))
    return P
