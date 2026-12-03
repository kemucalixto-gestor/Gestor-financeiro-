#!/usr/bin/env python3
"""Análise técnica de foto para banner. Uso: python3 analisar_foto.py <foto> [--led]
Mede: resolução, exposição, contraste, nitidez, ruído, dominante de cor e, se tiver transparência, a dureza do recorte.
É um apoio objetivo — a avaliação final (naturalidade, pele, tratamento) é visual."""
import sys
import numpy as np
from PIL import Image, ImageFilter

path = sys.argv[1]; led = '--led' in sys.argv
img = Image.open(path)
W, H = img.size
rgba = img.convert('RGBA'); a = np.asarray(rgba)[..., 3].astype(float)
mask = a > 128 if (a < 250).any() else np.ones_like(a, bool)
rgb = np.asarray(rgba.convert('RGB')).astype(float)
px = rgb[mask]
lum = 0.2126 * px[:, 0] + 0.7152 * px[:, 1] + 0.0722 * px[:, 2]
res = []
def item(nome, status, msg): res.append((nome, status, msg))

minimo = 2000 if led else 1500
lado = max(W, H)
item('Resolução', '✅' if lado >= minimo else ('⚠️' if lado >= minimo * .7 else '❌'), f'{W}x{H} (mín. {minimo}px no lado maior{" p/ LED" if led else ""})')

m = lum.mean(); alto = (lum > 250).mean(); baixo = (lum < 5).mean()
st = '✅'
msg = f'luminância média {m:.0f}/255'
if alto > .05: st, msg = '⚠️', msg + f'; {alto:.0%} estourado'
if baixo > .08: st, msg = '⚠️', msg + f'; {baixo:.0%} preto sem detalhe'
if m < 70: st, msg = '⚠️', msg + ' (escura)'
if m > 190: st, msg = '⚠️', msg + ' (clara demais)'
item('Exposição', st, msg)

c = lum.std()
item('Contraste', '✅' if 40 <= c <= 85 else '⚠️', f'desvio {c:.0f} ({"chapada/lavada" if c < 40 else "duro" if c > 85 else "ok"})')

g = img.convert('L')
scale = 1000 / max(W, H)
if scale < 1: g = g.resize((int(W * scale), int(H * scale)))
lap = np.asarray(g.filter(ImageFilter.FIND_EDGES)).astype(float)
nit = lap.var()
item('Nitidez', '✅' if nit > 150 else ('⚠️' if nit > 60 else '❌'), f'índice {nit:.0f} ({"boa" if nit > 150 else "suave" if nit > 60 else "desfocada"})')

ga = np.asarray(g).astype(float)
blur = np.asarray(g.filter(ImageFilter.GaussianBlur(1.2))).astype(float)
flat = np.abs(np.asarray(g.filter(ImageFilter.GaussianBlur(4))).astype(float) - blur) < 2
ruido = np.abs(ga - blur)[flat].std() if flat.any() else 0
item('Ruído', '✅' if ruido < 3 else '⚠️', f'{ruido:.1f} ({"limpa" if ruido < 3 else "granulada/comprimida"})')

r, gg, b = px[:, 0].mean(), px[:, 1].mean(), px[:, 2].mean()
med = (r + gg + b) / 3
desv = {'vermelho/laranja': r - med, 'verde': gg - med, 'azul': b - med}
k, v = max(desv.items(), key=lambda x: x[1])
item('Dominante de cor', '✅' if v < 18 else '⚠️', f'leve puxada para {k} (+{v:.0f})' if v >= 8 else 'neutra')

if (a < 250).any():
    borda = (a > 5) & (a < 250)
    contorno = np.asarray(Image.fromarray((a > 128).astype(np.uint8) * 255).filter(ImageFilter.FIND_EDGES)) > 0
    suav = borda.sum() / max(contorno.sum(), 1)
    item('Recorte', '✅' if suav > 1.5 else '⚠️', f'transição média {suav:.1f}px ({"suave" if suav > 1.5 else "duro/serrilhado — aplicar feather"})')

def componentes(m):
    """Rótulos de ilhas (4-vizinhança) numa máscara pequena, sem scipy."""
    h, w = m.shape; lab = np.zeros((h, w), int); areas = []; n = 0
    for y in range(h):
        for x in range(w):
            if m[y, x] and not lab[y, x]:
                n += 1; pilha = [(y, x)]; lab[y, x] = n; area = 0
                while pilha:
                    cy, cx = pilha.pop(); area += 1
                    for ny, nx in ((cy+1, cx), (cy-1, cx), (cy, cx+1), (cy, cx-1)):
                        if 0 <= ny < h and 0 <= nx < w and m[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n; pilha.append((ny, nx))
                areas.append(area)
    return areas

if (a < 250).any():
    # Resíduos: pedaços soltos fora do corpo principal (chão, reflexo, sombra que sobrou do recorte)
    s = 300 / max(W, H)
    pm = np.asarray(Image.fromarray((a > 128).astype(np.uint8) * 255).resize((max(1, int(W * s)), max(1, int(H * s))))) > 128
    areas = sorted(componentes(pm), reverse=True)
    total = max(sum(areas), 1)
    soltos = [ar for ar in areas[1:] if ar / total > 0.002]
    item('Resíduos do recorte', '✅' if not soltos else '⚠️',
         'nenhum pedaço solto' if not soltos else f'{len(soltos)} pedaço(s) solto(s) fora da pessoa (chão/reflexo/sombra) — apagar antes de usar')
    # Ocupação: pessoa pequena num canvas enorme = perda de resolução útil
    ys, xs = np.where(a > 128)
    if len(ys):
        alt = (ys.max() - ys.min() + 1)
        ocup = (alt * (xs.max() - xs.min() + 1)) / (W * H)
        item('Enquadramento', '✅' if ocup > 0.3 else '⚠️',
             f'pessoa ocupa {ocup:.0%} do arquivo; altura útil {alt}px' + ('' if ocup > 0.3 else ' — cortar o canvas e conferir se a altura útil aguenta o formato'))
else:
    # Sem transparência: verificar se é "recorte" falso sobre fundo chapado (branco/preto/cor única)
    bw = max(4, min(W, H) // 50)
    lados = [rgb[:bw].reshape(-1, 3), rgb[-bw:].reshape(-1, 3), rgb[:, :bw].reshape(-1, 3), rgb[:, -bw:].reshape(-1, 3)]
    lisos = [l for l in lados if l.std(0).mean() < 8]
    if len(lisos) >= 3:  # pessoa costuma encostar em um lado (base); os outros três lisos = fundo chapado
        borda = np.concatenate(lisos)
        cor = '#%02X%02X%02X' % tuple(int(v) for v in borda.mean(0))
        item('Fundo', '⚠️', f'foto sem recorte sobre fundo chapado {cor} — remover o fundo (ex.: Canva remove-background) e refazer a análise; métricas de exposição acima incluem o fundo')

for n, s, mm in res: print(f'{s} {n}: {mm}')
piores = [s for _, s, _ in res]
print('\nClassificação técnica:', '❌ trocar' if '❌' in piores else '⚠️ usável com ajustes' if '⚠️' in piores else '✅ pronta')
print('Lembre de avaliar visualmente: pele natural, olhos em foco, tratamento sem exagero, enquadramento.')
