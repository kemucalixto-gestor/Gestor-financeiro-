#!/usr/bin/env python3
"""Estudo analítico em lote do acervo (banners finais e PSDs).
Uso: python3 estudo_acervo.py <pasta-com-arquivos> <pasta-saida>
Gera:
  - estudo.json  : métricas por peça (formato, paleta dominante, temperatura, luminância, contraste, saturação,
                   textura/grão, profundidade do fundo, zonas) + camadas de fundo detectadas nos PSDs
  - estudo.csv   : resumo tabular
  - folha-contato-N.jpg : miniaturas numeradas para a análise visual (é ela que o designer olha)
  - fundos/      : camadas de fundo exportadas dos PSDs (candidatas ao banco de fundos)
Nome dos arquivos: AAAA-MM_serie_FORMATO.ext ajuda a análise (formato = LED/SOCIAL/STORIES/FEED)."""
import sys, os, json, csv, colorsys, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True); os.makedirs(os.path.join(out, 'fundos'), exist_ok=True)

def hexc(c): return '#%02X%02X%02X' % tuple(int(v) for v in c)
def formato(w, h):
    r = w / h
    return 'LED/paisagem' if r > 1.5 else 'stories' if r < .62 else 'feed' if r < .9 else 'quadrado' if r < 1.1 else 'paisagem'

def metricas(img):
    im = img.convert('RGB'); im.thumbnail((480, 480))
    a = np.asarray(im).astype(float) / 255
    L = .2126 * a[..., 0] + .7152 * a[..., 1] + .0722 * a[..., 2]
    hsv = np.asarray(im.convert('HSV')).astype(float) / 255
    q = im.quantize(6, method=Image.Quantize.MEDIANCUT); pal = q.getpalette()[:18]
    cores = sorted(q.getcolors(), reverse=True)
    dom = [{'cor': hexc(pal[i * 3:i * 3 + 3]), 'peso': round(n / L.size, 3)} for n, i in cores]
    warm = float((a[..., 0] - a[..., 2]).mean())
    g = np.asarray(im.convert('L')).astype(float)
    grao = float(np.abs(g - np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(1))).astype(float)).mean())
    # profundidade do fundo: variação de luminância em baixa frequência (fundo chapado ~ 0)
    low = np.asarray(im.convert('L').resize((16, 16)).filter(ImageFilter.GaussianBlur(1))).astype(float)
    prof = float(low.std())
    bordas = np.concatenate([L[:12].ravel(), L[-12:].ravel(), L[:, :12].ravel(), L[:, -12:].ravel()])
    vinheta = float(L[L.shape[0]//3:2*L.shape[0]//3, L.shape[1]//3:2*L.shape[1]//3].mean() - bordas.mean())
    return {
        'luminancia': round(float(L.mean()), 3), 'contraste': round(float(L.std()), 3),
        'saturacao': round(float(hsv[..., 1].mean()), 3), 'temperatura': round(warm, 3),
        'grao': round(grao, 2), 'profundidade_fundo': round(prof, 1), 'vinheta': round(vinheta, 3),
        'tom': 'escuro' if L.mean() < .35 else 'claro' if L.mean() > .65 else 'médio',
        'clima_cor': 'quente' if warm > .06 else 'frio' if warm < -.03 else 'neutro',
        'dominantes': dom,
    }

FUNDO_NOMES = re.compile(r'(fundo|bg|background|textura|texture|gradient|gradiente|luz|light|papel|paper|grain|grão|overlay|smoke|fuma|bokeh|camada 0|layer 0)', re.I)
def psd(path):
    from psd_tools import PSDImage
    p = PSDImage.open(path); camadas = []; exportadas = []
    area = p.width * p.height
    for i, c in enumerate(p):  # topo da pilha = fim da lista
        info = {'nome': c.name, 'tipo': c.kind, 'w': c.width, 'h': c.height, 'visivel': c.visible,
                'blend': str(getattr(c.blend_mode, 'name', c.blend_mode)).lower()}
        camadas.append(info)
        grande = c.width * c.height > .6 * area
        candidato = c.kind in ('pixel', 'smartobject', 'group', 'shape') and (grande and i < 3 or FUNDO_NOMES.search(c.name or ''))
        if candidato and c.kind != 'type':
            try:
                im = c.composite()
                if im is not None:
                    nome = f"{os.path.splitext(os.path.basename(path))[0]}__{i:02d}_{re.sub(r'[^a-z0-9]+','-',c.name.lower())}.png"
                    im.save(os.path.join(out, 'fundos', nome)); exportadas.append(nome)
            except Exception as e:
                info['erro'] = str(e)
    comp = p.composite()
    return comp, {'psd_tamanho': [p.width, p.height], 'camadas': camadas, 'fundos_exportados': exportadas}

itens = []
for f in sorted(os.listdir(src)):
    path = os.path.join(src, f); ext = f.lower().rsplit('.', 1)[-1]
    if ext not in ('png', 'jpg', 'jpeg', 'webp', 'psd'): continue
    try:
        extra = {}
        if ext == 'psd': img, extra = psd(path)
        else: img = Image.open(path)
        w, h = img.size
        it = {'arquivo': f, 'w': w, 'h': h, 'formato': formato(w, h), **metricas(img), **extra}
        m = re.match(r'(\d{4})-(\d{2})_([^_]+)', f)
        if m: it.update(ano=m.group(1), mes=m.group(2), serie=m.group(3))
        itens.append(it); it['_thumb'] = img.convert('RGB')
        print('✔', f)
    except Exception as e:
        print('✘', f, e)

# folhas de contato (12 por folha)
T = 360
for n in range(0, len(itens), 12):
    grupo = itens[n:n + 12]; cols = 4; rows = (len(grupo) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (T + 20) + 20, rows * (T + 60) + 20), (24, 24, 24)); d = ImageDraw.Draw(sheet)
    for k, it in enumerate(grupo):
        t = it['_thumb'].copy(); t.thumbnail((T, T))
        x = 20 + (k % cols) * (T + 20); y = 20 + (k // cols) * (T + 60)
        sheet.paste(t, (x + (T - t.width) // 2, y + (T - t.height) // 2))
        d.text((x, y + T + 6), f"{n + k + 1}. {it['arquivo'][:44]}", fill=(230, 230, 230))
        for j, c in enumerate(it['dominantes'][:6]):
            d.rectangle([x + j * 30, y + T + 24, x + j * 30 + 26, y + T + 44], fill=c['cor'])
    sheet.save(os.path.join(out, f'folha-contato-{n // 12 + 1}.jpg'), quality=85)

for it in itens: it.pop('_thumb', None)
json.dump(itens, open(os.path.join(out, 'estudo.json'), 'w'), ensure_ascii=False, indent=2)
campos = ['arquivo', 'formato', 'tom', 'clima_cor', 'luminancia', 'contraste', 'saturacao', 'grao', 'profundidade_fundo', 'vinheta']
with open(os.path.join(out, 'estudo.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(campos + ['cores'])
    for it in itens: w.writerow([it.get(c) for c in campos] + [' '.join(x['cor'] for x in it['dominantes'][:4])])
print(f'\n{len(itens)} peças analisadas → {out}')
