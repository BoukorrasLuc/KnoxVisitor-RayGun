"""Minimal PNG read/write with numpy (8-bit gray/RGB/RGBA/palette, non-interlaced)."""
import struct, zlib
import numpy as np


def read(path):
    d = open(path, "rb").read(); assert d[:8] == b"\x89PNG\r\n\x1a\n", path
    p, idat, pal, trns = 8, b"", None, None
    while p < len(d):
        n, t = struct.unpack(">I4s", d[p:p + 8]); c = d[p + 8:p + 8 + n]; p += 12 + n
        if t == b"IHDR": w, h, bd, ct, _, _, il = struct.unpack(">IIBBBBB", c)
        elif t == b"PLTE": pal = np.frombuffer(c, np.uint8).reshape(-1, 3)
        elif t == b"tRNS": trns = np.frombuffer(c, np.uint8)
        elif t == b"IDAT": idat += c
    assert bd == 8 and il == 0, (path, bd, il)
    bpp = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ct]
    raw = np.frombuffer(zlib.decompress(idat), np.uint8)
    stride = w * bpp
    out = np.zeros((h, stride), np.int32); prev = np.zeros(stride, np.int32); pos = 0
    for y in range(h):
        f = raw[pos]; line = raw[pos + 1:pos + 1 + stride].astype(np.int32); pos += 1 + stride
        if f == 0: cur = line
        elif f == 2: cur = (line + prev) & 255
        else:
            cur = np.zeros(stride, np.int32)
            for i in range(stride):
                a = cur[i - bpp] if i >= bpp else 0
                b = prev[i]; cc = prev[i - bpp] if i >= bpp else 0
                if f == 1: v = line[i] + a
                elif f == 3: v = line[i] + ((a + b) >> 1)
                else:
                    pa, pb, pc = abs(b - cc), abs(a - cc), abs(a + b - 2 * cc)
                    v = line[i] + (a if pa <= pb and pa <= pc else (b if pb <= pc else cc))
                cur[i] = v & 255
        out[y] = cur; prev = cur
    a = out.astype(np.uint8).reshape(h, w, bpp)
    if ct == 3:
        rgb = pal[a[..., 0]]; al = np.full((h, w, 1), 255, np.uint8)
        if trns is not None:
            t = np.full(256, 255, np.uint8); t[:len(trns)] = trns; al = t[a[..., 0]][..., None]
        return np.concatenate([rgb, al], 2)
    if ct == 0: a = np.repeat(a, 3, 2)
    if ct == 4: a = np.concatenate([np.repeat(a[..., :1], 3, 2), a[..., 1:]], 2)
    if a.shape[2] == 3: a = np.concatenate([a, np.full((h, w, 1), 255, np.uint8)], 2)
    return a


def write(path, a):
    a = np.clip(np.round(np.asarray(a, np.float32)), 0, 255).astype(np.uint8)
    if a.ndim == 2: a = np.repeat(a[..., None], 3, 2)
    if a.shape[2] == 3: a = np.concatenate([a, np.full(a.shape[:2] + (1,), 255, np.uint8)], 2)
    h, w = a.shape[:2]
    raw = b"".join(b"\x00" + a[y].tobytes() for y in range(h))
    def chunk(t, b): return struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b) & 0xffffffff)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def up(a, k):
    return a.repeat(k, 0).repeat(k, 1)
