# Fidelidade à inspiração: medir, não interpretar

Quando o pedido traz uma inspiração ("refaça inspirando nesse"), a peça precisa reproduzir os **elementos**, os **tons** e as **proporções** dela. Só o conteúdo muda: textos, pessoa e marca da Cidade do Amor.

Interpretar "no clima" da referência não serve. O erro mais comum é trocar os elementos por parecidos: fundo preto no lugar do palco esfumado, laranja rosado no lugar do laranja queimado, bloco 2× maior, fonte menos condensada.

**Regra:** medir → montar com as medidas → comparar → ajustar até passar.

---

## Passo 1. Medir os tons
```bash
python3 -I scripts/ficha_inspiracao.py <inspiracao.jpg> <pasta>
```
O script gera:
- a paleta (k-means, com % de área e papel de cada cor);
- o acento saturado (cor do título e do bloco);
- o claro de texto (creme);
- as cores por região (cantos, centro, faixa de texto);
- a luminância, a saturação e a temperatura;
- `*_grade.png` com a grade de 5%, para medir proporções.

**Use os hex medidos.** Não arredonde para "um laranja qualquer". Se a referência for #D44823, a peça usa #D44823.

## Passo 2. Preencher a ficha (proporções e elementos)
Com a `*_grade.png` aberta, anote tudo em **% da largura (L) e da altura (A)** da inspiração:

| Item | O que medir |
|---|---|
| Área de conteúdo | x e y onde começa e termina o texto. É a "margem" da inspiração |
| Título | x, topo de cada linha, altura de caixa-alta (% A), largura (% L), entrelinha, nº de linhas, cor de cada linha |
| Fonte do título | Razão largura/altura da palavra. Teste candidatas (ver abaixo) e escolha a mais próxima |
| Textos de apoio | Posição, altura de caixa-alta, tracking (espaçamento ≈ em), família (sans, mono, serif), cor e opacidade |
| Blocos e pílulas | x, y, largura e altura em %, cor, cor do texto, padding |
| Pessoa | Topo da cabeça, queixo (altura da cabeça em % A), centro do rosto (% L), onde corta e por onde sangra |
| Elementos gráficos | Cada linha (posição, comprimento, espessura, opacidade, se passa atrás ou na frente da pessoa), círculos (centro e raio), cruzes |
| Luz | Formas de luz (arcos, rastros, manchas): onde estão, espessura, cor do núcleo e da borda, se ficam atrás ou NA FRENTE da pessoa |
| Textura | Grão (forte ou fraco), vinheta, desfoque do fundo |
| Hierarquia | Ordem de leitura e o que é maior que o quê, em razão (ex.: título 8× o rótulo) |

**Inventário de elementos:** liste **todos**, inclusive os pequenos (cruzes nos cruzamentos, traço sob o nome, rodapé em mono). Elemento da inspiração que falta na peça é defeito.

## Passo 3. Montar com as medidas
- **Converta as coordenadas da inspiração para a área segura do formato.** Não use a borda da tela.
  - `left = x0 + (X − Xc)·k` e `top = y0 + (Y − Yc)·ky`.
  - `(Xc, Yc)` é o canto da área de conteúdo da inspiração.
  - `k` = largura segura ÷ largura de conteúdo da inspiração.
  - `ky` é o mesmo cálculo na vertical.
  - Assim, a margem segura (formatos.md) continua valendo e as proporções se mantêm.
  - Para inspirações 3:4 ou 4:5, o feed e o stories mapeiam quase sem distorção.
- **O LED (paisagem) é recomposto:**
  - mesma ordem e mesmos elementos;
  - coluna de texto à esquerda e pessoa à direita (ou o espelho da inspiração);
  - **mínimos de leitura do LED valem mais que a proporção.** Info com caixa-alta ≥ 3,5% A. Rótulos de apoio (nome da igreja, "MINISTRAÇÃO") com ≥ 2,5% A.
- **Palavra maior que a da inspiração** (ex.: "CELEBRAÇÃO" × "MOTION"):
  - mantenha a **largura** do título em % L e reduza o corpo;
  - nunca invada o rosto;
  - se ficar < 70% da altura original, considere quebrar a linha ou empurrar a pessoa para a borda.
- **Foto diferente da inspiração** (luz do dia × palco): faça o grading na direção da referência (brilho, contraste, saturação, aquecimento) e use luz NA FRENTE da pessoa para integrar.
- O modelo `editorial` já trabalha assim: `data-r="X,Y,L,A"` em px da inspiração, e `data-led` com a recomposição do LED.

### Fontes condensadas: razão largura/altura de "MOTION" (caixa-alta = 1)
| Fonte | Razão | Caixa-alta (em) |
|---|---|---|
| League Gothic | 2,74 | 0,74 |
| Antonio 700 | 3,11 | 0,86 |
| Bebas Neue | 3,20 | 0,70 |
| Anton | 3,22 | 0,86 |
| Big Shoulders 800 | 3,29 | 0,80 |
| Fjalla One | 3,34 | 0,84 |
| Oswald 700 | 3,78 | 0,81 |

Meça a mesma palavra na inspiração e escolha a fonte de razão mais próxima.

**Meça também o PESO** (fração de tinta dentro da caixa da palavra). A proporção sozinha engana: na v3 a League Gothic tinha a proporção certa (2,72) mas só 60% de tinta, contra 69% da referência, e o título ficou sem presença.

| Fonte (MOTION) | Razão L/A | Tinta |
|---|---|---|
| **Referência "Faith in Motion"** | **2,37** | **0,69** |
| League Gothic | 2,72 | 0,60 |
| Anton | 3,17 | 0,71 |
| Anton −0,02em | 3,06 | 0,74 |
| Antonio 700 | 3,03 | 0,55 |
| Bebas Neue | 3,10 | 0,57 |
| Saira Extra Condensed 900 | 3,44 | 0,72 |
| Big Shoulders Display 900 | 3,46 | 0,64 |
| Barlow Condensed 900 | 3,88 | 0,73 |
| Anybody 900 (wdth 50) | 3,36 | 0,87 |
| Archivo 900 (wdth 62) | 4,15 | 0,69 |

Nenhuma fonte gratuita bate **condensada + pesada** ao mesmo tempo (as da referência costumam ser pagas, tipo Druk). Caminhos, do mais fiel ao menos:
1. **Anton comprimida** (`titulo_escala_x` 0,8 → razão ≈ 2,5, tinta ≈ 0,71). Mais presença com a mesma largura. Não passe de 0,78, senão as hastes verticais afinam demais.
2. **League Gothic + contorno** na mesma cor (`titulo_traco` 0,03em): ganha peso sem alargar.
3. **Anton pura:** pesada, porém mais larga, então o título fica mais baixo.

No modelo `editorial`: `titulo_fonte`, `titulo_peso`, `titulo_traco`, `titulo_escala_x`, `titulo_tracking`, `titulo_entrelinha` e **`titulo_largura`** (largura-alvo em px da inspiração; o corpo se ajusta sozinho, então trocar de fonte não invade o rosto).

## Passo 4. Comparar e iterar
```bash
python3 -I scripts/comparar_inspiracao.py <inspiracao> <peca.png> <lado-a-lado.png>
```

| Métrica | Meta |
|---|---|
| ΔE da paleta (Lab, ponderado pela área) | ≤ 12 |
| Δ luminância média | ≤ 12 |
| Δ saturação | ≤ 0,08 |
| Δ mapa de luz 4×4 | ≤ 18 |

- O script lista as **cores da inspiração sem par** na peça e o mapa de onde falta ou sobra luz.
- Valor negativo numa célula = a peça está mais escura ali. Exemplo: arco de luz ausente no canto superior direito.
- Abra o **lado a lado com grade** e confira as proporções célula por célula: título, bloco, rótulos, cabeça, linhas.
- **Rode o comparativo em feed e stories.** O LED se confere visualmente com a ficha.
- **Só entregue com "FIEL ✅" e o lado a lado conferido.** Na entrega, informe os números e o que ficou diferente de propósito (ex.: título 25% menor por causa da palavra longa).

## Exemplo registrado: "Faith in Motion" → Culto de Celebração (2026-12)
| | Inspiração | Peça |
|---|---|---|
| Fundo | Palco esfumado oliva/marrom #211F1B #2D2B22 #3D2E25, névoa bege #B68669 embaixo à esquerda | Igual (camadas `bg` + `mancha`) |
| Acento | #D44823 (título linha 2, bloco), luz #F2925A | Igual |
| Creme | #F3DCBC | Igual |
| Título | Condensado, 2 linhas, caixa-alta 12,5% A cada, x 4,7% L, topo 14,5% A, largura 42% L | League Gothic; corpo reduzido (palavra de 10 letras), mesma largura máxima antes do rosto |
| Rótulos | Inter 500, caixa-alta ~0,8% A, tracking 0,42em, creme 80% | Igual |
| Nome | Mono bold, tracking 0,4em, traço curto embaixo | Roboto Mono 700 |
| Bloco data | Laranja sólido, x 6,9–31,8% L, y 76,8–85,7% A, mono 500 escuro | Igual, sem ano (padrão da casa) |
| Grade | Linha do topo na altura do rótulo; verticais em 4,7%, 40% e 91% L; horizontais em 63% e 92% A; círculo com centro (63%, 38%) e r ≈ 34% L | Igual |
| Luz | Arco grosso laranja no canto superior direito (atrás) + rastro na base (na frente da pessoa) | Anéis com gradiente radial + máscara |
| Resultado | | ΔE 6,9 · mapa de luz 11,8 · FIEL ✅ |
