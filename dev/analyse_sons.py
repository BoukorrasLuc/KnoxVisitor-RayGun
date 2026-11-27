"""Mesure si un son .wav est une « note » ou un bruit.

Pour chaque fichier : la part d'énergie des 3 bandes les plus fortes (par sixième d'octave, de 60 Hz
à 3,8 kHz). Une note pure met presque toute son énergie dans une ou deux bandes (l'ancien son de
cellule : 83 %) ; un bruit mécanique la répartit (les sons de la 0.2.6 : environ 50 %).

Usage : python3 -I dev/analyse_sons.py fichier.wav [...]
"""
import math
import struct
import sys
import wave


def load(path):
    with wave.open(path) as w:
        n = w.getnframes()
        data = struct.unpack("<%dh" % n, w.readframes(n))
        return [v / 32768 for v in data], w.getframerate()


def goertzel(x, f, sr):
    k = 2 * math.cos(2 * math.pi * f / sr)
    s1 = s2 = 0.0
    for v in x:
        s1, s2 = v + k * s1 - s2, s1
    return s1 * s1 + s2 * s2 - k * s1 * s2


FREQS = [60 * 2 ** (i / 6) for i in range(37)]

for path in sys.argv[1:]:
    x, sr = load(path)
    power = [goertzel(x, f, sr) for f in FREQS]
    total = sum(power)
    top = sorted(range(len(power)), key=lambda i: -power[i])[:3]
    bands = ", ".join(f"{FREQS[i]:5.0f} Hz {power[i] / total * 100:3.0f} %" for i in top)
    share = sum(power[i] for i in top) / total * 100
    print(f"{path.split('/')[-1]:22s} {len(x) / sr * 1000:4.0f} ms  bandes : {bands}  (3 plus fortes = {share:.0f} %)")
