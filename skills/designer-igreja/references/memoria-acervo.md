# Memória do acervo — fundos e elementos para combinar

A memória é o "estoque" da casa: cada fundo, textura, luz, forma e elemento já usado em algum PSD da igreja, catalogado uma vez e reaproveitável em combinações novas. Ela é o que impede a skill de criar do zero (e de cair no amadorismo).

## Onde fica
`Comunicação/Memoria-Acervo/` no Drive (ou a pasta que a equipe definir) com:
- `memoria.json` — fonte da verdade: `arquivos` (cada PSD com receita de camadas, fontes, tamanho), `elementos` (itens únicos com cores, tom, clima, transparência, blend/opacidade originais, tags, origens, usos, família, nota), `fontes` (fonte → séries que a usaram).
- `fundo/ textura/ luz/ forma/ elemento/` — PNGs exportados (máx. 2400 px), nome `<id>__<série>__<camada>.png`.
- `folha-<categoria>-N.jpg` — folhas de contato para revisão visual.
- `indice.md` — resumo: mais reaproveitados, fontes mais usadas, receita de cada PSD.

## Como construir (uma vez) e manter (incremental)
Onde os PSDs estão acessíveis por inteiro (computador com o Drive sincronizado; o conector do Drive só passa arquivos ≤ 10 MB):
```
pip install psd-tools numpy pillow
python3 scripts/memoria_acervo.py "<pasta 00. PSD>" "<pasta Memoria-Acervo>" --limite 10
```
- Rode em lotes (`--limite 10`) — ele salva a cada PSD e **retoma de onde parou**; PSD já catalogado e não alterado é pulado.
- Comece pelos mais ricos: `Gradients LED.psd`, Conferência Sonhos, Quartas Proféticas, Manhã com Deus, Código do Crescimento, Vigília Céus Abertos.
- `--max-mb 1500` pula os gigantes se a máquina tiver pouca RAM (regra prática: RAM livre ≥ 3× o tamanho do PSD); rode os gigantes depois, sozinhos.
- `--finais` também registra paleta/tom dos PNGs finais.
- Todo mês: rode de novo na pasta — só os PSDs novos/alterados são processados.

## Revisão visual (obrigatória, depois de cada lote)
O script classifica por nome de camada, modo de mesclagem, tamanho e heurística de pele — acerta a maioria, não tudo. Abra as folhas de contato e, no `memoria.json`:
- preencha `familia` (F1–F9 de `fundos.md`) nos fundos e texturas;
- marque `nota: "evitar"` no que for fraco (fundo chapado, textura feia, elemento datado) — o combinador passa a ignorar;
- mova para a categoria certa o que veio errado (ex.: foto de pessoa classificada como elemento → apagar o PNG e marcar `evitar`);
- registre em `aprendizados.md` qualquer padrão novo ("Quartas sempre usa luz-0007 em screen 60%").
Nunca exportar: fotos de pessoas (ficam em `01. Pregadores`), textos (refeitos por código), QR/PIX/contatos (categoria `info`, mudam com o tempo).

## Como usar para combinar
```
python3 scripts/memoria_combinar.py "<Memoria-Acervo>" --cores "#141414,#FF6B2C,#F5F1EA" --tom escuro --clima quente --familia F1 --tags palco --n 3 --json combos.json
```
Devolve N combinações (fundo + textura + luzes + elementos) ranqueadas por cor, tom, clima, família, tags e reaproveitamento, **evitando que todas as camadas venham do mesmo banner** (combinação nova, não cópia). Cada camada vem com blend/opacidade do PSD original e, se a cor estiver longe da paleta, o comando de `recolorir.py`.
No `render.mjs`: `fundo_url` = fundo escolhido; textura/luz/elementos em `elementos` com `blend` e `opacidade`. Depois, nota de qualidade normal.

## Receitas (o ouro escondido)
A `receita` de cada PSD (pilha de baixo para cima: categoria, blend, opacidade, área) mostra **como** os designers da casa constroem profundidade — ex.: `cor → fundo(normal) → textura(overlay 35%) → luz(screen 70%) → foto → ajuste(gradientmap) → texto`. Ao criar um modelo HTML novo, copie a receita da série, não só os arquivos.
