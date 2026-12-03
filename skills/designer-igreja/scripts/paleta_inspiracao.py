#!/usr/bin/env python3
"""Extrai cores dominantes de uma inspiração e sugere 3 paletas (fiel, contraste, suave).
Uso: python3 paleta_inspiracao.py <imagem> [--json]"""
import sys, json, colorsys
import numpy as np
from PIL import Image

def hexc(c): return '#%02X%02X%02X' % tuple(int(max(0, min(255, round(x)))) for x in c)
def lum(c):
    f = lambda v: (v / 255) / 12.92 if v / 255 <= .03928 else (((v / 255) + .055) / 1.055) ** 2.4
    r, g, b = c; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)
def contraste(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)
def hls(c): return colorsys.rgb_to_hls(*(v / 255 for v in c))
def from_hls(h, l, s): return tuple(v * 255 for v in colorsys.hls_to_rgb(h % 1, max(0, min(1, l)), max(0, min(1, s))))

img = Image.open(sys.argv[1]).convert('RGB'); img.thumbnail((300, 300))
q = img.quantize(colors=8, method=Image.Quantize.MEDIANCUT)
pal = q.getpalette()[:24]; counts = sorted(q.getcolors(), reverse=True)
dom = [(n / sum(c for c, _ in counts), tuple(pal[i * 3:i * 3 + 3])) for n, i in counts]

escuras = sorted([c for _, c in dom], key=lum)
fundo = escuras[0]
vivas = sorted([c for _, c in dom], key=lambda c: hls(c)[2] * (1 - abs(hls(c)[1] - .5)), reverse=True)
destaque = vivas[0] if hls(vivas[0])[2] > .25 else from_hls(hls(vivas[0])[0], .55, .75)
claro = max([c for _, c in dom], key=lum)

def montar(nome, fundo, destaque, texto, clima):
    h, l, s = hls(fundo)
    sup = from_hls(h, l + (.08 if l < .5 else -.08), s)
    hd, ld, sd = hls(destaque)
    apoio = from_hls(hd, (l + .5) / 2 + .15 if l < .5 else .35, sd * .4)
    p = {'nome': nome, 'clima': clima, 'cores': {'fundo': hexc(fundo), 'superficie': hexc(sup), 'destaque': hexc(destaque), 'texto': hexc(texto), 'apoio': hexc(apoio)}}
    p['contraste_texto'] = round(contraste(fundo, texto), 2)
    p['contraste_destaque'] = round(contraste(fundo, destaque), 2)
    return p

texto_claro = claro if lum(claro) > .6 else (245, 241, 234)
fh, fl, fs = hls(fundo)
dh, dl, ds = hls(destaque)
paletas = [
    montar('Fiel à inspiração', fundo, destaque, texto_claro, 'mesma atmosfera da referência'),
    montar('Contraste', from_hls(fh, .07, fs * .6), from_hls(dh, .58, min(1, ds * 1.25)), (250, 248, 244), 'mais impacto, ótima para LED'),
    montar('Suave', from_hls(dh, .9, ds * .25), from_hls(dh, .42, ds * .85), from_hls(fh, .15, fs * .5), 'clara e elegante (evitar no LED)'),
]
out = {'dominantes': [{'cor': hexc(c), 'peso': round(p, 3)} for p, c in dom], 'paletas': paletas}
if '--json' in sys.argv: print(json.dumps(out, ensure_ascii=False, indent=2)); sys.exit()
print('Cores dominantes:', ', '.join(f"{d['cor']} ({d['peso']:.0%})" for d in out['dominantes']))
for p in paletas:
    ok = '✅' if p['contraste_texto'] >= 4.5 else '❌'
    print(f"\n{p['nome']} — {p['clima']}\n  " + '  '.join(f'{k}:{v}' for k, v in p['cores'].items()) +
          f"\n  contraste texto {p['contraste_texto']}:1 {ok} | destaque {p['contraste_destaque']}:1")
