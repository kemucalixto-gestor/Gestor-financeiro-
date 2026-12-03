#!/usr/bin/env python3
"""Compara a peça gerada com a inspiração: TONS e distribuição de luz. Gera lado a lado com a mesma grade.
Uso: python3 -I comparar_inspiracao.py <inspiracao> <peca> [saida.png]
Mede (na mesma proporção — a peça é recortada ao centro para a proporção da inspiração):
  - ΔE (CIE76, Lab) entre as cores da inspiração e a cor mais próxima da peça, ponderado pela área
  - diferença de luminância média, contraste, saturação, % de área escura/clara
  - mapa 4×4 de luminância (onde a luz está): diferença média por célula
Metas para "fiel": ΔE paleta ≤ 12 · Δ luminância ≤ 12 · Δ saturação ≤ 0,08 · Δ mapa de luz ≤ 18.
Fora da meta → ajuste tons/luz e renderize de novo. O lado a lado serve para conferir PROPORÇÕES na grade."""
import sys
import numpy as np
from PIL import Image, ImageDraw

ref_p, pec_p = sys.argv[1], sys.argv[2]
saida = sys.argv[3] if len(sys.argv) > 3 else pec_p.rsplit('.', 1)[0] + '_vs_inspiracao.png'
ref = Image.open(ref_p).convert('RGB'); pec = Image.open(pec_p).convert('RGB')
rw, rh = ref.size; pw, ph = pec.size
ar = rw / rh
if pw / ph > ar:  # peça mais larga → corta laterais
    nw = int(ph * ar); pec = pec.crop(((pw - nw) // 2, 0, (pw - nw) // 2 + nw, ph))
else:
    nh = int(pw / ar); pec = pec.crop((0, (ph - nh) // 2, pw, (ph - nh) // 2 + nh))
N = 400
R = np.asarray(ref.resize((N, int(N / ar)))).astype(float)
P = np.asarray(pec.resize((N, int(N / ar)))).astype(float)

def lab(rgb):
    c = rgb / 255; c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]])
    xyz = c @ M.T / np.array([.95047, 1, 1.08883])
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def lum(c): return .2126 * c[..., 0] + .7152 * c[..., 1] + .0722 * c[..., 2]
def sat(c): mx, mn = c.max(-1), c.min(-1); return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
def kmeans(x, k=8, it=25):
    rng = np.random.default_rng(3); c = x[rng.choice(len(x), k, replace=False)]
    for _ in range(it):
        l = ((x[:, None] - c[None]) ** 2).sum(-1).argmin(1)
        for i in range(k):
            if (l == i).any(): c[i] = x[l == i].mean(0)
    return c, np.bincount(l, minlength=k) / len(l)

rc, rw_ = kmeans(R.reshape(-1, 3)); pc, _ = kmeans(P.reshape(-1, 3))
rl, pl = lab(rc), lab(pc)
dist = np.sqrt(((rl[:, None] - pl[None]) ** 2).sum(-1)).min(1)
dE = float((dist * rw_).sum())
hx = lambda c: '#%02X%02X%02X' % tuple(int(v) for v in c)
LR, LP = lum(R), lum(P)
def grid(L, n=4):
    h, w = L.shape; return np.array([[L[i*h//n:(i+1)*h//n, j*w//n:(j+1)*w//n].mean() for j in range(n)] for i in range(n)])
gR, gP = grid(LR), grid(LP)
res = {
    'ΔE paleta (≤12)': round(dE, 1),
    'Δ luminância média (≤12)': round(float(LP.mean() - LR.mean()), 1),
    'Δ contraste': round(float(LP.std() - LR.std()), 1),
    'Δ saturação (≤0,08)': round(float(sat(P).mean() - sat(R).mean()), 3),
    'Δ % área escura': round(float(((LP < 40).mean() - (LR < 40).mean()) * 100), 1),
    'Δ mapa de luz 4x4 (≤18)': round(float(np.abs(gP - gR).mean()), 1),
}
ok = res['ΔE paleta (≤12)'] <= 12 and abs(res['Δ luminância média (≤12)']) <= 12 and abs(res['Δ saturação (≤0,08)']) <= .08 and res['Δ mapa de luz 4x4 (≤18)'] <= 18
for k_, v in res.items(): print(f'{k_}: {v}')
print('Cores da inspiração sem par na peça (ΔE > 15):', [f'{hx(rc[i])} ({rw_[i]*100:.0f}%)' for i in range(len(rc)) if dist[i] > 15] or 'nenhuma')
print('Mapa de luz (peça − inspiração), linhas de cima p/ baixo:'); print(np.round(gP - gR).astype(int))
print('RESULTADO:', 'FIEL ✅' if ok else 'AJUSTAR ⚠️')

# lado a lado com grade
H2 = 900; a1 = ref.resize((int(H2 * ar), H2)); a2 = pec.resize((int(H2 * ar), H2))
lado = Image.new('RGB', (a1.width * 2 + 20, H2), 'white'); lado.paste(a1, (0, 0)); lado.paste(a2, (a1.width + 20, 0))
d = ImageDraw.Draw(lado, 'RGBA')
for off in (0, a1.width + 20):
    for p in range(10, 100, 10):
        x = off + a1.width * p / 100; y = H2 * p / 100
        d.line([(x, 0), (x, H2)], fill=(0, 255, 255, 90)); d.line([(off, y), (off + a1.width, y)], fill=(0, 255, 255, 90))
lado.save(saida); print('Lado a lado:', saida)
