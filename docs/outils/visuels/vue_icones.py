"""Planche de travail : icones x6 + taille reelle + 16 px, sur fond sombre.  python3 -I -B vue_icones.py <sortie> <png>..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rendu3d import read_png
from toile import Toile
out = sys.argv[1]; files = sys.argv[2:]
k = 6; cw = 32 * k + 20
cv = Toile(len(files) * cw + 20, 32 * k + 90, (52, 50, 48))
for i, f in enumerate(files):
    im = read_png(f); x = 20 + i * cw
    cv.rect(x, 10, 32 * k, 32 * k, (44, 42, 40)); cv.paste(im, x, 10, k)
    cv.paste(im, x, 32 * k + 20, 1); cv.rect(x + 40, 32 * k + 26, 20, 20, (30, 30, 30)); cv.paste_scaled(im, x + 42, 32 * k + 28, 16)
    cv.text(os.path.basename(f)[9:-4][:22], x + 70, 32 * k + 30, (220, 220, 220))
cv.save(out)
