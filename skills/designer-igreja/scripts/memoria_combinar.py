#!/usr/bin/env python3
"""Monta combinações novas a partir da memória do acervo (gerada por memoria_acervo.py).
Uso:
  python3 memoria_combinar.py <pasta-memoria> --cores "#141414,#FF6B2C,#F5F1EA" [--tom escuro] [--clima quente]
         [--familia F1] [--tags palco,luz] [--n 3] [--json saida.json]

Para cada categoria (fundo, textura, luz, forma, elemento) ranqueia os itens por: proximidade de cor com a paleta,
tom, clima, família (F1–F9, se já marcada), tags e reaproveitamento (usos). Depois monta N combinações
(1 fundo + 1 textura + até 2 luzes + até 2 elementos), evitando repetir a mesma origem em todas as camadas,
para a peça nova não ser cópia de um banner antigo. Cada camada vem com blend/opacidade sugeridos (os do PSD
original) e o comando de recolorir para a paleta quando a cor estiver longe."""
import sys, os, json, itertools

a = sys.argv[1:]
if not a: print(__doc__); sys.exit(1)
MEM = a[0]
def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
paleta = [c.strip() for c in (opt('--cores', '') or '').split(',') if c.strip()]
tom, clima, familia = opt('--tom'), opt('--clima'), opt('--familia')
tags = [t.strip().lower() for t in (opt('--tags', '') or '').split(',') if t.strip()]
N = int(opt('--n', 3))
mem = json.load(open(os.path.join(MEM, 'memoria.json')))
els = list(mem['elementos'].values())

def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def dist(c1, c2): return sum((x - y) ** 2 for x, y in zip(rgb(c1), rgb(c2))) ** .5
def dist_paleta(cores):
    if not paleta or not cores: return 0
    return sum(min(dist(c, p) for p in paleta) for c in cores[:3]) / min(len(cores), 3)

def nota(e):
    s = 0.0
    s -= dist_paleta(e['cores']) / 441 * (4 if e['categoria'] == 'fundo' else 1.5)  # textura/luz recolorem fácil
    if tom and e['tom'] == tom: s += 1.5
    if clima and e['clima'] == clima: s += 1
    if familia and e.get('familia', '').upper().startswith(familia.upper()): s += 3
    if tags: s += sum(1 for t in tags if t in e['tags'] or any(t in o['camada'].lower() for o in e['origens']))
    s += min(e['usos'], 5) * .15  # aprovado várias vezes pela equipe
    if e.get('nota') == 'evitar': s -= 10
    return s

rank = {c: sorted([e for e in els if e['categoria'] == c], key=nota, reverse=True) for c in ('fundo', 'textura', 'luz', 'forma', 'elemento')}

def camada(e):
    d = dist_paleta(e['cores'])
    r = {'id': e['id'], 'arquivo': os.path.join(MEM, e['arquivo']), 'blend': e['blend_original'],
         'opacidade': e['opacidade_original'], 'origem': e['origens'][0]['serie'], 'cores': e['cores'][:3]}
    if paleta and d > 90:
        escuro = min(paleta, key=lambda c: sum(rgb(c))); claro = max(paleta, key=lambda c: sum(rgb(c)))
        r['recolorir'] = f'python3 scripts/recolorir.py "{r["arquivo"]}" saida.png "{escuro}" "{claro}"'
    return r

combos = []
fundos = rank['fundo'][:max(N * 2, 4)]
for i, f in enumerate(fundos):
    if len(combos) >= N: break
    usadas = {f['origens'][0]['psd']}
    def pega(cat, k):
        out = []
        for e in rank[cat]:
            if len(out) >= k: break
            if e['origens'][0]['psd'] in usadas and len(rank[cat]) > k + 1: continue
            out.append(e)
        return out
    tex = pega('textura', 1); luz = pega('luz', 2); el = pega('elemento', 2) + pega('forma', 1)
    combos.append({'fundo': camada(f), 'textura': [camada(e) for e in tex], 'luz': [camada(e) for e in luz],
                   'elementos': [camada(e) for e in el],
                   'ordem': 'fundo → textura → luz → elementos → (foto do ministrante) → grão → textos → logo'})
    # rotaciona para variar entre combinações
    for c in ('textura', 'luz', 'elemento', 'forma'):
        if rank[c]: rank[c] = rank[c][1:] + rank[c][:1]

for k, c in enumerate(combos, 1):
    print(f"\n=== Combinação {k} ===")
    print(f"fundo    {c['fundo']['id']}  ({c['fundo']['origem']})  cores {' '.join(c['fundo']['cores'])}")
    for nome in ('textura', 'luz', 'elementos'):
        for e in c[nome]:
            print(f"{nome:<10} {e['id']}  blend={e['blend']} op={e['opacidade']}  ({e['origem']})" + ('  ↻ recolorir' if 'recolorir' in e else ''))
if not combos: print('Memória sem fundos ainda — rode memoria_acervo.py primeiro.')
if opt('--json'):
    json.dump(combos, open(opt('--json'), 'w'), ensure_ascii=False, indent=2); print('\n→', opt('--json'))
print('\nNo render: fundo_url = arquivo do fundo; demais camadas em "elementos" com blend/opacidade acima. Depois, nota de qualidade.')
