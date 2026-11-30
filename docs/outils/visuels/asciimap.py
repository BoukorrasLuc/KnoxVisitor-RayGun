"""Affiche une icone PNG en caracteres (une lettre par couleur) pour etudier la geometrie.  python3 -I asciimap.py <img.png>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from png_rw import read
from collections import Counter
w, h, px = read(sys.argv[1])
cols = Counter(tuple(px[i:i+4]) for i in range(0, len(px), 4) if px[i+3] > 0)
keys = {c: 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'[i] for i, (c, _) in enumerate(cols.most_common())}
for y in range(h):
    print(''.join(keys.get(tuple(px[(y*w+x)*4:(y*w+x)*4+4]), '.') if px[(y*w+x)*4+3] else '.' for x in range(w)))
print(' '.join('%s=#%02x%02x%02x' % (k, *c[:3]) for c, k in keys.items()))
