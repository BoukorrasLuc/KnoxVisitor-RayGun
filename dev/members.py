"""Liste les champs et méthodes d'une classe Java du jeu (avec leurs signatures).

Usage : python3 -I dev/members.py <Classe.class> [...]
"""
import struct, sys
def members(path):
    d = open(path, "rb").read()
    p = 8
    n = struct.unpack(">H", d[p:p+2])[0]; p += 2
    cp = [None]*n; i = 1
    while i < n:
        t = d[p]
        if t == 1:
            l = struct.unpack(">H", d[p+1:p+3])[0]; cp[i] = d[p+3:p+3+l].decode("utf8","replace"); p += 3+l
        elif t in (3,4): p += 5
        elif t in (5,6): p += 9; i += 1
        elif t in (7,8,16,19,20): cp[i] = ("ref", struct.unpack(">H", d[p+1:p+3])[0]); p += 3
        elif t in (9,10,11,12,17,18): p += 5
        elif t == 15: p += 4
        else: raise ValueError(t)
        i += 1
    acc, this, sup = struct.unpack(">HHH", d[p:p+6]); p += 6
    print("class", cp[cp[this][1]], "extends", cp[cp[sup][1]] if sup else None)
    ni = struct.unpack(">H", d[p:p+2])[0]; p += 2
    print("  implements", [cp[cp[struct.unpack('>H', d[p+2*k:p+2*k+2])[0]][1]] for k in range(ni)]); p += 2*ni
    for sec in ("F", "M"):
        cnt = struct.unpack(">H", d[p:p+2])[0]; p += 2
        for _ in range(cnt):
            a, nm, ds, ac = struct.unpack(">HHHH", d[p:p+8]); p += 8
            for _ in range(ac):
                an, al = struct.unpack(">HI", d[p:p+6]); p += 6+al
            flags = ("pub " if a & 1 else "") + ("priv " if a & 2 else "") + ("prot " if a & 4 else "") + ("static " if a & 8 else "") + ("native " if a & 0x100 else "")
            print(f"  {sec} {flags}{cp[nm]} {cp[ds]}")
for f in sys.argv[1:]:
    members(f)
