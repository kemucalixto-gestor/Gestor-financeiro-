#!/usr/bin/env python3
"""Ficha técnica de uma inspiração: TONS medidos (não chutados) + grade de PROPORÇÕES.
Uso: python3 -I ficha_inspiracao.py <imagem> [pasta-saida]
Gera:
  - paleta dominante (k-means, 8 cores) com % de área, papel provável (fundo / sombra / destaque / texto)
  - amostras por região (cantos, centro, terços) → de onde vem cada tom
  - luminância média, contraste, saturação média, temperatura (quente/fria)
  - <nome>_grade.png: a imagem com grade de 5% (linhas a cada 10% numeradas) para medir posições e tamanhos em %
  - <nome>_paleta.png: tira com as cores e os hex
Use os números para preencher a ficha em references/fidelidade.md ANTES de montar a peça."""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw

path = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(path))
os.makedirs(out, exist_ok=True)
nome = os.path.splitext(os.path.basename(path))[0]
img = Image.open(path).convert('RGB')
W, H = img.size
a = np.asarray(img).astype(float)

def hexc(c): return '#%02X%02X%02X' % tuple(int(round(x)) for x in c)
def lum(c): return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]
def sat(c):
    mx, mn = c.max(-1), c.min(-1)
    return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)

# k-means simples (numpy) em amostra reduzida
small = np.asarray(img.resize((max(1, W // 4), max(1, H // 4)))).reshape(-1, 3).astype(float)
rng = np.random.default_rng(7)
k = 8
cent = small[rng.choice(len(small), k, replace=False)]
for _ in range(30):
    d = ((small[:, None, :] - cent[None]) ** 2).sum(-1)
    lab = d.argmin(1)
    for i in range(k):
        if (lab == i).any(): cent[i] = small[lab == i].mean(0)
cont = np.bincount(lab, minlength=k) / len(lab)
ordem = np.argsort(-cont)
pal = []
for i in ordem:
    c = cent[i]; L = float(lum(c)); S = float(sat(c[None])[0])
    papel = 'fundo/sombra' if L < 45 else ('texto/realce claro' if L > 200 and S < .25 else ('DESTAQUE (cor de acento)' if S > .55 and L > 70 else 'meio-tom'))
    pal.append({'hex': hexc(c), 'area': round(float(cont[i]) * 100, 1), 'lum': round(L), 'sat': round(S, 2), 'papel': papel})

# acento mais saturado (mesmo que ocupe pouca área — costuma ser a cor do título/bloco)
flat = a.reshape(-1, 3); s = sat(flat); L = lum(flat)
mask = (s > .6) & (L > 60)
acento = hexc(np.median(flat[mask], 0)) if mask.sum() > 50 else None
claro = flat[(L > 200) & (s < .3)]
creme = hexc(np.median(claro, 0)) if len(claro) > 50 else None

def reg(x0, y0, x1, y1):
    r = a[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)].reshape(-1, 3)
    return hexc(np.median(r, 0))
regioes = {'canto sup. esq': reg(0, 0, .15, .1), 'canto sup. dir': reg(.85, 0, 1, .1), 'canto inf. esq': reg(0, .9, .15, 1),
           'canto inf. dir': reg(.85, .9, 1, 1), 'centro': reg(.4, .4, .6, .6), 'faixa esq (texto)': reg(0, .3, .3, .7)}
r_, g_, b_ = a[..., 0].mean(), a[..., 1].mean(), a[..., 2].mean()
geral = {'tamanho': f'{W}x{H}', 'proporcao': round(W / H, 3), 'luminancia_media': round(float(L.mean())),
         'contraste_desvio': round(float(L.std())), 'saturacao_media': round(float(s.mean()), 2),
         'temperatura': 'quente' if r_ - b_ > 8 else ('fria' if b_ - r_ > 8 else 'neutra'),
         'pct_area_escura(<40)': round(float((L < 40).mean()) * 100), 'pct_area_clara(>200)': round(float((L > 200).mean()) * 100)}
ficha = {'geral': geral, 'acento_saturado': acento, 'claro_texto': creme, 'paleta': pal, 'regioes': regioes}
json.dump(ficha, open(os.path.join(out, f'{nome}_ficha.json'), 'w'), ensure_ascii=False, indent=2)

# grade de proporções
g = img.copy().convert('RGBA'); ov = Image.new('RGBA', g.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for p in range(5, 100, 5):
    forte = p % 10 == 0; cor = (0, 255, 255, 150) if forte else (0, 255, 255, 60)
    x = W * p / 100; y = H * p / 100
    d.line([(x, 0), (x, H)], fill=cor, width=1); d.line([(0, y), (W, y)], fill=cor, width=1)
    if forte:
        d.text((x + 2, 2), str(p), fill=(255, 255, 0, 255)); d.text((2, y + 2), str(p), fill=(255, 255, 0, 255))
Image.alpha_composite(g, ov).convert('RGB').save(os.path.join(out, f'{nome}_grade.png'))
# tira de paleta
tira = Image.new('RGB', (110 * len(pal), 140), 'white'); dt = ImageDraw.Draw(tira)
for i, p in enumerate(pal):
    dt.rectangle([i * 110, 0, i * 110 + 109, 100], fill=p['hex']); dt.text((i * 110 + 4, 104), f"{p['hex']}\n{p['area']}%", fill='black')
tira.save(os.path.join(out, f'{nome}_paleta.png'))

print(json.dumps(ficha, ensure_ascii=False, indent=2))
print(f'\nGrade: {os.path.join(out, nome + "_grade.png")}  (meça posições/tamanhos em % de L e A)')
