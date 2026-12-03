#!/usr/bin/env python3
"""Lista e extrai camadas de PSDs do acervo. Requer: pip install psd-tools
Uso:
  python3 psd_extrair.py arquivo.psd --listar
  python3 psd_extrair.py arquivo.psd --exportar pasta/ [--filtro luz,fogo] [--incluir-texto]
Camadas de texto são ignoradas por padrão (o texto deve ser refeito). Grupos são exportados como um elemento só."""
import sys, re, json, os
from psd_tools import PSDImage

arq = sys.argv[1]; psd = PSDImage.open(arq)
args = sys.argv[2:]
filtro = []
if '--filtro' in args: filtro = [f.strip().lower() for f in args[args.index('--filtro') + 1].split(',')]
texto = '--incluir-texto' in args

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-') or 'camada'

def andar(camadas, nivel=0):
    for c in camadas:
        yield c, nivel
        if c.is_group(): yield from andar(c, nivel + 1)

if '--listar' in args:
    print(f'{arq}: {psd.width}x{psd.height}')
    for c, n in andar(psd):
        print(f"{'  ' * n}- [{c.kind}] {c.name}  {c.width}x{c.height}{'  (oculta)' if not c.visible else ''}  blend={c.blend_mode.name.lower() if hasattr(c.blend_mode, 'name') else c.blend_mode}")
    sys.exit()

if '--exportar' in args:
    pasta = args[args.index('--exportar') + 1]; os.makedirs(pasta, exist_ok=True)
    feitos = []
    for c, n in andar(psd):
        if n > 1 or c.width < 20 or c.height < 20: continue
        if c.kind == 'type' and not texto: continue
        if filtro and not any(f in c.name.lower() for f in filtro): continue
        try:
            im = c.composite()
        except Exception as e:
            print('pulei', c.name, e); continue
        if im is None: continue
        nome = f'{slug(os.path.splitext(os.path.basename(arq))[0])}__{slug(c.name)}.png'
        im.save(os.path.join(pasta, nome))
        feitos.append({'arquivo': nome, 'origem': arq, 'camada': c.name, 'tipo_camada': c.kind,
                       'blend': str(getattr(c.blend_mode, 'name', c.blend_mode)).lower(), 'tags': []})
        print('✔', nome)
    with open(os.path.join(pasta, '_extraidos.json'), 'w') as f: json.dump(feitos, f, ensure_ascii=False, indent=2)
    print(f'{len(feitos)} elementos. Complete tipo/tags em _extraidos.json e junte ao catálogo.')
