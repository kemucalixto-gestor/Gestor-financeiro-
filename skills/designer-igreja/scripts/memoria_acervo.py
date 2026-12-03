#!/usr/bin/env python3
"""Memória do acervo: cataloga TODAS as camadas de todos os PSDs/PSBs (e opcionalmente PNGs finais) para
futuras combinações. Requer: pip install psd-tools numpy pillow

Uso:
  python3 memoria_acervo.py <pasta-do-acervo> <pasta-memoria> [--limite N] [--max-mb 3000] [--sem-export] [--finais]

- Varre a pasta recursivamente. É INCREMENTAL: PSD já catalogado (mesmo caminho + data + tamanho) é pulado,
  então dá para parar e retomar (ex.: rodar em lotes de 10 com --limite 10).
- Cada camada vira um registro com categoria: fundo | cor (fundo liso) | textura | luz | forma | elemento | foto | texto | logo | info (QR/PIX) | ajuste.
- Exporta para <memoria>/<categoria>/ as reaproveitáveis (fundo, textura, luz, forma, elemento), no máx. 2400 px,
  sem duplicar (hash perceptual): o mesmo fundo usado em 5 meses vira 1 arquivo com 5 origens.
- Grava por PSD a "receita" (pilha de camadas de baixo para cima com categoria, blend e opacidade) e as fontes usadas.
- Saída: memoria.json (fonte da verdade), indice.md (resumo legível), folhas de contato por categoria.
Fotos de pessoas e textos NÃO são exportados (pessoas já estão em 01. Pregadores; texto é refeito por código)."""
import sys, os, re, json, time, gc
import numpy as np
from PIL import Image, ImageDraw

args = sys.argv[1:]
if len(args) < 2: print(__doc__); sys.exit(1)
SRC, OUT = args[0], args[1]
LIMITE = int(args[args.index('--limite') + 1]) if '--limite' in args else 10**9
MAX_MB = float(args[args.index('--max-mb') + 1]) if '--max-mb' in args else 3000
EXPORTA = '--sem-export' not in args
FINAIS = '--finais' in args
CATS_EXPORT = ('fundo', 'textura', 'luz', 'forma', 'elemento')
os.makedirs(OUT, exist_ok=True)
MEM_PATH = os.path.join(OUT, 'memoria.json')
mem = json.load(open(MEM_PATH)) if os.path.exists(MEM_PATH) else {'versao': 1, 'arquivos': {}, 'elementos': {}, 'fontes': {}}

def slug(s): return re.sub(r'[^a-z0-9]+', '-', (s or '').lower()).strip('-')[:60] or 'camada'
def hexc(c): return '#%02X%02X%02X' % tuple(int(v) for v in c[:3])

R = lambda p: re.compile(p, re.I)
N_FUNDO = R(r'fundo|\bbg\b|background|gradient|degrad|base|camada 0|layer 0|c[ée]u|sky|palco|stage')
N_TEXT = R(r'textura|texture|papel|paper|grain|gr[ãa]o|noise|ru[ií]do|poeira|dust|grunge|concreto|scratch|risco|halftone|ret[ií]cula|dobra|fold|rasg')
N_LUZ = R(r'luz|light|glow|leak|bokeh|brilho|flare|raio|ray|spot|refletor|feixe|lens|shine|sparkle|estrela|star')
N_LOGO = R(r'logo|s[íi]mbolo|marca|wake|fly|\bama\b|homens fortes|ign[ií][çc][ãa]o')
N_INFO = R(r'qr ?code|\bpix\b|cnpj|chave|telefone|whats|endere[çc]o|link')
N_FOTO = R(r'foto|photo|pregador|preletor|pastor|pra?\.|recorte|cutout|pessoa|img_|dsc|ministr')
BLEND_LUZ = ('screen', 'linear_dodge', 'color_dodge', 'lighten', 'lighter_color', 'add')
BLEND_TEXT = ('overlay', 'multiply', 'soft_light', 'hard_light', 'linear_burn', 'color_burn', 'darken')

def blend(c): return str(getattr(c.blend_mode, 'name', c.blend_mode)).lower().replace('blendmode.', '')

def pele(im):
    """fração de pixels com tom de pele (heurística para detectar foto de pessoa)."""
    a = np.asarray(im.convert('RGBA').resize((64, 64))).astype(int)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    m = (al > 128) & (r > 95) & (g > 40) & (b > 20) & (r > g) & (r > b) & ((r - g) > 15) & ((r - np.minimum(g, b)) > 15)
    return m.sum() / max((al > 128).sum(), 1)

def classificar(c, area_psd, idx, total, im=None):
    k, nome, bl = c.kind, c.name or '', blend(c)
    area = c.width * c.height / max(area_psd, 1)
    if k == 'type': return 'texto'
    if k in ('adjustment', 'gradientmap', 'curves', 'levels', 'huesaturation', 'colorbalance', 'brightnesscontrast',
             'selectivecolor', 'channelmixer', 'photofilter', 'invert', 'posterize', 'threshold', 'vibrance', 'exposure',
             'blackandwhite', 'colorlookup', 'solidcolorfill', 'gradientfill', 'patternfill'):
        return 'fundo' if k in ('solidcolorfill', 'gradientfill', 'patternfill') and area > .6 else 'ajuste'
    if N_LOGO.search(nome): return 'logo'
    if N_INFO.search(nome): return 'info'  # QR/PIX/contatos: dado que muda, nunca reaproveitar
    if N_TEXT.search(nome) or (area > .6 and bl in BLEND_TEXT): return 'textura'
    if N_LUZ.search(nome) or bl in BLEND_LUZ: return 'luz'
    if N_FOTO.search(nome): return 'foto'
    if N_FUNDO.search(nome) or (area > .6 and idx <= 2): return 'fundo'
    if k == 'shape': return 'forma'
    if im is not None and area < .9 and pele(im) > .18: return 'foto'
    return 'elemento' if area < .6 else 'fundo'

def dhash(im, n=12):
    g = np.asarray(im.convert('L').resize((n + 1, n))).astype(int)
    return ''.join('1' if v else '0' for v in (g[:, 1:] > g[:, :-1]).ravel())
def ham(a, b): return sum(x != y for x, y in zip(a, b))

def descritor(im):
    rgba = im.convert('RGBA'); rgba.thumbnail((256, 256))
    a = np.asarray(rgba).astype(float); al = a[..., 3] > 20
    px = a[..., :3][al] if al.any() else a[..., :3].reshape(-1, 3)
    L = (.2126 * px[:, 0] + .7152 * px[:, 1] + .0722 * px[:, 2]) / 255
    q = Image.fromarray(px.reshape(-1, 1, 3).astype('uint8')).quantize(5, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette(); cores = sorted(q.getcolors(), reverse=True)
    warm = float((px[:, 0] - px[:, 2]).mean() / 255)
    sat = float((px.max(1) - px.min(1)).mean() / 255)
    return {'cores': [hexc(pal[i * 3:i * 3 + 3]) for _, i in cores],
            'tom': 'escuro' if L.mean() < .35 else 'claro' if L.mean() > .65 else 'médio',
            'clima': 'quente' if warm > .06 else 'frio' if warm < -.03 else 'neutro',
            'saturacao': round(sat, 3), 'transparencia': round(1 - al.mean(), 3)}

def fontes_da_camada(c):
    try:
        fs = c.resource_dict.get('FontSet', [])
        nomes = [str(f.get('Name', '')).strip("'\" ") for f in fs]
        return [n for n in nomes if n and not n.startswith('AdobeInvis')]
    except Exception:
        return []

def andar(grupo, nivel=0):
    itens = list(grupo)
    for c in itens:  # psd-tools: índice 0 = camada de baixo
        yield c, nivel
        if c.is_group(): yield from andar(c, nivel + 1)

def serie_de(path):
    rel = os.path.relpath(path, SRC).split(os.sep)
    base = os.path.splitext(rel[-1])[0]
    return base, (rel[-2] if len(rel) > 1 else '')

def registrar_elemento(im, cat, meta):
    h = dhash(im)
    for eid, e in mem['elementos'].items():
        if e['categoria'] == cat and ham(e['hash'], h) <= 8:
            e['origens'].append(meta); e['usos'] = len(e['origens']); return eid, False
    d = descritor(im)
    eid = f"{cat}-{len([1 for e in mem['elementos'].values() if e['categoria'] == cat]) + 1:04d}"
    arq = ''
    if EXPORTA:
        os.makedirs(os.path.join(OUT, cat), exist_ok=True)
        im2 = im.copy(); im2.thumbnail((2400, 2400))
        arq = f"{cat}/{eid}__{slug(meta['serie'])}__{slug(meta['camada'])}.png"
        im2.save(os.path.join(OUT, arq))
    mem['elementos'][eid] = {'id': eid, 'categoria': cat, 'arquivo': arq, 'hash': h, 'w': im.width, 'h': im.height,
                             **d, 'blend_original': meta['blend'], 'opacidade_original': meta['opacidade'],
                             'tags': sorted(set(re.findall(r'[a-zà-ú]{3,}', meta['camada'].lower()))),
                             'origens': [meta], 'usos': 1, 'familia': '', 'nota': ''}
    return eid, True

def processar_psd(path):
    from psd_tools import PSDImage
    psd = PSDImage.open(path)
    area = psd.width * psd.height
    serie, pasta = serie_de(path)
    receita, fontes, novos = [], set(), 0
    todas = list(andar(psd))
    for idx, (c, nivel) in enumerate(todas):
        if c.is_group():
            continue
        meta = {'psd': os.path.relpath(path, SRC), 'serie': serie, 'camada': c.name or '', 'blend': blend(c),
                'opacidade': round((getattr(c, 'opacity', 255) or 0) / 255, 2), 'visivel': bool(c.is_visible()),
                'ordem': idx, 'nivel': nivel, 'psd_wh': [psd.width, psd.height]}
        im = None
        if c.kind not in ('type',) and c.width >= 24 and c.height >= 24:
            try: im = c.composite()
            except Exception: im = None
        cat = classificar(c, area, idx, len(todas), im)
        passo = {'cat': cat, 'nome': c.name, 'tipo': c.kind, 'blend': meta['blend'], 'opacidade': meta['opacidade'],
                 'visivel': meta['visivel'], 'area': round(c.width * c.height / max(area, 1), 3)}
        if cat == 'texto':
            fl = fontes_da_camada(c); fontes.update(fl); passo['fontes'] = fl
            try: passo['texto'] = (c.text or '')[:80]
            except Exception: pass
        if cat == 'fundo' and im is not None:
            g = np.asarray(im.convert('RGB').resize((32, 32))).astype(float)
            if g.std(axis=(0, 1)).mean() < 2:  # cor lisa: guarda só a cor na receita
                cat = passo['cat'] = 'cor'; passo['cor'] = hexc(g.mean(axis=(0, 1)))
        if cat in CATS_EXPORT and im is not None and meta['visivel']:
            eid, novo = registrar_elemento(im, cat, meta); passo['elemento'] = eid; novos += novo
        receita.append(passo)
        del im
    for f in fontes:
        mem['fontes'].setdefault(f, []).append(serie)
    st = os.stat(path)
    mem['arquivos'][os.path.relpath(path, SRC)] = {
        'serie': serie, 'pasta': pasta, 'w': psd.width, 'h': psd.height, 'mb': round(st.st_size / 2**20, 1),
        'mtime': int(st.st_mtime), 'fontes': sorted(fontes), 'receita': receita,
        'resumo': ' → '.join(f"{p['cat']}({p['blend']})" for p in receita if p['visivel'] and p['cat'] != 'texto')[:400],
        'novos_elementos': novos, 'quando': time.strftime('%Y-%m-%d %H:%M')}
    del psd; gc.collect()
    return novos

def processar_final(path):
    im = Image.open(path)
    serie, pasta = serie_de(path)
    st = os.stat(path)
    mem['arquivos'][os.path.relpath(path, SRC)] = {'serie': serie, 'pasta': pasta, 'w': im.width, 'h': im.height,
        'mb': round(st.st_size / 2**20, 1), 'mtime': int(st.st_mtime), 'final': True, **descritor(im),
        'quando': time.strftime('%Y-%m-%d %H:%M')}
    return 0

def salvar():
    json.dump(mem, open(MEM_PATH + '.tmp', 'w'), ensure_ascii=False, indent=1)
    os.replace(MEM_PATH + '.tmp', MEM_PATH)

# ---- varredura
alvos = []
for raiz, _, arqs in os.walk(SRC):
    for f in arqs:
        ext = f.lower().rsplit('.', 1)[-1]
        if ext in ('psd', 'psb') or (FINAIS and ext in ('png', 'jpg', 'jpeg')):
            alvos.append(os.path.join(raiz, f))
alvos.sort()
feitos = 0
for p in alvos:
    rel = os.path.relpath(p, SRC); st = os.stat(p)
    ant = mem['arquivos'].get(rel)
    if ant and ant.get('mtime') == int(st.st_mtime): continue
    if st.st_size / 2**20 > MAX_MB:
        print(f'⏭  {rel} ({st.st_size / 2**20:.0f} MB > --max-mb)'); continue
    if feitos >= LIMITE: break
    t = time.time()
    try:
        n = processar_psd(p) if p.lower().endswith(('.psd', '.psb')) else processar_final(p)
        print(f'✔ {rel}  ({st.st_size / 2**20:.0f} MB, {time.time() - t:.0f}s, {n} elementos novos)')
    except MemoryError:
        print(f'✘ {rel}: sem memória — rode sozinho com mais RAM ou exporte as camadas de fundo manualmente')
    except Exception as e:
        print(f'✘ {rel}: {e}')
    feitos += 1; salvar()  # salva a cada arquivo: dá para interromper a qualquer momento

# ---- folhas de contato por categoria + índice
T = 240
for cat in CATS_EXPORT:
    els = [e for e in mem['elementos'].values() if e['categoria'] == cat and e['arquivo']]
    els.sort(key=lambda e: -e['usos'])
    for n in range(0, len(els), 30):
        grupo = els[n:n + 30]; cols = 6; rows = (len(grupo) + cols - 1) // cols
        sh = Image.new('RGB', (cols * (T + 16) + 16, rows * (T + 46) + 16), (30, 30, 30)); d = ImageDraw.Draw(sh)
        for k, e in enumerate(grupo):
            x = 16 + (k % cols) * (T + 16); y = 16 + (k // cols) * (T + 46)
            # xadrez para mostrar transparência
            for i in range(0, T, 16):
                for j in range(0, T, 16):
                    d.rectangle([x + i, y + j, x + i + 15, y + j + 15], fill=(70, 70, 70) if (i + j) // 16 % 2 else (50, 50, 50))
            t = Image.open(os.path.join(OUT, e['arquivo'])).convert('RGBA'); t.thumbnail((T, T))
            sh.paste(t, (x + (T - t.width) // 2, y + (T - t.height) // 2), t)
            d.text((x, y + T + 4), f"{e['id']} ×{e['usos']}", fill=(235, 235, 235))
            for j, c in enumerate(e['cores'][:5]): d.rectangle([x + j * 22, y + T + 22, x + j * 22 + 18, y + T + 38], fill=c)
        sh.save(os.path.join(OUT, f'folha-{cat}-{n // 30 + 1}.jpg'), quality=82)

cont = {c: sum(1 for e in mem['elementos'].values() if e['categoria'] == c) for c in CATS_EXPORT}
psds = [a for a in mem['arquivos'].values() if not a.get('final')]
linhas = [f"# Memória do acervo — {time.strftime('%Y-%m-%d %H:%M')}", '',
          f"PSDs catalogados: {len(psds)} de {sum(1 for p in alvos if p.lower().endswith(('.psd', '.psb')))} encontrados · finais: {sum(1 for a in mem['arquivos'].values() if a.get('final'))}",
          'Elementos únicos: ' + ' · '.join(f'{k} {v}' for k, v in cont.items()), '',
          '## Mais reaproveitados', '| id | categoria | usos | tom/clima | cores | origem |', '|---|---|---|---|---|---|']
for e in sorted(mem['elementos'].values(), key=lambda e: -e['usos'])[:40]:
    linhas.append(f"| {e['id']} | {e['categoria']} | {e['usos']} | {e['tom']}/{e['clima']} | {' '.join(e['cores'][:3])} | {e['origens'][0]['serie']} |")
linhas += ['', '## Fontes mais usadas', '| fonte | séries |', '|---|---|']
for f, s in sorted(mem['fontes'].items(), key=lambda x: -len(x[1]))[:30]:
    linhas.append(f"| {f} | {len(s)} ({', '.join(sorted(set(s))[:4])}) |")
linhas += ['', '## Receitas por PSD (camadas visíveis, de baixo para cima)']
for k, a in sorted(mem['arquivos'].items()):
    if not a.get('final'): linhas.append(f"- **{a['serie']}** ({a['w']}×{a['h']}): {a['resumo']}")
open(os.path.join(OUT, 'indice.md'), 'w').write('\n'.join(linhas) + '\n')
print(f"\nMemória: {len(psds)} PSDs, " + ', '.join(f'{k} {v}' for k, v in cont.items()) + f" → {OUT}")
