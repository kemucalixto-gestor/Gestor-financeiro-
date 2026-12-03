#!/usr/bin/env python3
"""Contraste WCAG entre duas cores. Uso: python3 contraste.py "#fundo" "#texto"
Texto normal precisa >= 4.5; título grande >= 3.0."""
import sys
def lum(h):
    h = h.lstrip('#'); r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
a, b = sorted((lum(sys.argv[1]), lum(sys.argv[2])), reverse=True)
r = (a + 0.05) / (b + 0.05)
print(f"{r:.2f}:1  texto: {'OK' if r >= 4.5 else 'FALHA'}  título grande: {'OK' if r >= 3 else 'FALHA'}")
