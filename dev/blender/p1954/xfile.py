"""Fichiers DirectX .x texte du pistolet de 1954 : écriture depuis un maillage Blender, et lecture (rendus de
référence du M9 du jeu, contrôles).

Pourquoi un .x et pas un FBX : le pistolet à rayons du mod est un .x depuis la 0.1.0 et il est vu en jeu dans la
main et au sol (0.2.0) ; ses points d'attache (Bip01_Prop2, world, muzzle) sont ceux du M9 du jeu (M9_Pistol.x),
dans le même repère. L'export FBX des armes n'est pas encore calibré (skill pz-mod-docs, blender.md). Le modèle est
fait dans Blender ; ce module ne fait qu'écrire ses sommets dans le format que le mod utilise déjà.

Repère :
  Blender : +Y avant (canon), +Z haut, +X côté droit du pistolet ;
  jeu (M9_Pistol.x, RayGun.x) : +Y avant, +Z bas, +X côté gauche.
  jeu = (-x, y, -z) de Blender : un demi-tour autour de Y, sans miroir. Les faces gardent leur sens (volume signé
  positif, comme M9_Pistol.x, ToyGun_Hand.x et RayGun.x : vérifié par mesure le 03/12/2026).
  uv : v du .x vers le bas (ligne 0 du PNG en haut) = 1 - v de Blender.
"""
import re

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


def to_game(co):
    """Blender -> repère du jeu (demi-tour autour de Y)."""
    return (-co[0], co[1], -co[2])


def mesh_arrays(me):
    """Maillage Blender (déjà transformé) -> sommets, normales, uv, triangles dans le repère du jeu.
    Un sommet du .x par (sommet, normale de coin, uv) distincts : les arêtes vives et les coutures d'uv restent."""
    me.calc_loop_triangles()
    uvl = me.uv_layers.active.data
    cn = me.corner_normals
    index, V, N, UV, F = {}, [], [], [], []
    for tri in me.loop_triangles:
        face = []
        for li in tri.loops:
            vi = me.loops[li].vertex_index
            co = me.vertices[vi].co
            n = cn[li].vector
            u, v = uvl[li].uv
            key = (vi, round(n.x, 5), round(n.y, 5), round(n.z, 5), round(u, 6), round(v, 6))
            k = index.get(key)
            if k is None:
                k = index[key] = len(V)
                V.append(to_game(co)); N.append(to_game(n)); UV.append((u, 1.0 - v))
            face.append(k)
        F.append(tuple(face))
    return V, N, UV, F


def write_x(path, V, N, UV, F, name, texture):
    """Même écriture que texkit.write_x (RayGun.x) : un maillage, un matériau, une texture."""
    L = ["xof 0303txt 0032"]
    L += TEMPLATES.strip("\n").split("\n")
    L += ["", f"Material {name}_Material {{", " 1.000000;1.000000;1.000000;1.000000;;", " 9.999999;",
          " 0.000000;0.000000;0.000000;;", " 0.000000;0.000000;0.000000;;", "", " TextureFilename {",
          f'  "{texture}.png";', " }", "}", "", f"Frame {name} {{", " ", "", " FrameTransformMatrix {",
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


def read_x(path):
    """.x texte -> (sommets, faces, uv) dans le repère du fichier (le premier « Mesh » hors des templates)."""
    txt = open(path, encoding="latin-1").read()
    m = None
    for mm in re.finditer(r"\bMesh\s+\w*\s*\{", txt):
        if not txt[max(0, mm.start() - 10):mm.start()].strip().endswith("template"):
            m = mm
            break
    body = txt[m.end():]
    num = r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?"
    it = iter(re.findall(num, body))
    nv = int(next(it))
    verts = [tuple(float(next(it)) for _ in range(3)) for _ in range(nv)]
    faces = []
    for _ in range(int(next(it))):
        k = int(next(it))
        faces.append(tuple(int(next(it)) for _ in range(k)))
    uv = None
    mt = re.search(r"MeshTextureCoords\s*\w*\s*\{", body)
    if mt:
        it = iter(re.findall(num, body[mt.end():]))
        uv = [(float(next(it)), float(next(it))) for _ in range(int(next(it)))]
    return verts, faces, uv


def signed_volume(V, F):
    vol = 0.0
    for f in F:
        for k in range(1, len(f) - 1):
            a, b, c = V[f[0]], V[f[k]], V[f[k + 1]]
            vol += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                    + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6.0
    return vol
