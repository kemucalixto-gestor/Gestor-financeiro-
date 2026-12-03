#!/usr/bin/env python3
"""Recolore um elemento (textura, luz, fogo, forma) para a paleta da peça com mapa de gradiente.
Preserva luzes, sombras e transparência. Uso:
  python3 recolorir.py entrada.png saida.png "#cor_sombra" "#cor_luz" [--meio "#cor_meio"] [--forca 1.0]"""
import sys
import numpy as np
from PIL import Image

def rgb(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)
ent, sai, c0, c1 = sys.argv[1:5]
args = sys.argv[5:]
meio = rgb(args[args.index('--meio') + 1]) if '--meio' in args else None
forca = float(args[args.index('--forca') + 1]) if '--forca' in args else 1.0
im = Image.open(ent).convert('RGBA'); a = np.asarray(im).astype(float)
L = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) / 255
lo, hi = rgb(c0), rgb(c1)
if meio is None:
    novo = lo + (hi - lo) * L[..., None]
else:
    t = L[..., None]
    novo = np.where(t < .5, lo + (meio - lo) * (t * 2), meio + (hi - meio) * ((t - .5) * 2))
out = a.copy(); out[..., :3] = a[..., :3] * (1 - forca) + novo * forca
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(sai)
print('ok', sai)
