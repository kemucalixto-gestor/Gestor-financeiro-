# Formatos: as duas famílias de banner

A skill trabalha com **duas famílias**, que têm destino, tamanho e regras diferentes. Todo pedido começa classificando em qual família (ou nas duas) a peça entra.

| Família | Para quê | Formatos | Onde aparece |
|---|---|---|---|
| **A. Banners para as REDES SOCIAIS** | Divulgar fora do culto | **Stories** 1080×1920 (9:16) + **Feed** 1080×1350 (4:5) | Instagram (stories e feed), Reels-capa, status do WhatsApp, grupos |
| **B. Banner para a IGREJA (LED)** | Exibir no telão / painel de LED durante cultos e eventos | **LED** 1920×1080 (16:9) | Painel de LED do templo |

**Pacote final de um evento** = Feed + Stories + LED. Gere só uma família se o pedido disser (ex.: "só pro telão" → LED; "só pro Instagram" → Stories + Feed).

**Ordem de produção (pedido do responsável pela comunicação):** **1º só o FEED** → aprovação → **depois Stories e LED**, derivados do feed aprovado (mesmos textos, tons, elementos e hierarquia). O `render.mjs` gera só o feed por padrão; `--todos` gera o pacote.

**Nomes de saída:**
- `AAAA-MM-DD_ministerio_evento_stories.png`
- `..._feed.png`
- `..._led.png`

---

## A. Redes sociais

**Regra de ouro:** **toda informação fica dentro da margem segura.**
- Informação = título, nomes, data, hora, local, endereço, chamada, logo.
- O fundo, as fotos e os elementos decorativos podem sangrar até a borda.
- Texto e logo nunca saem da margem.
- O `render.mjs` mede isso e avisa "fora da margem segura". Peça com esse aviso não é entregue.

### A1. Stories: 1080×1920
| Margem | px | Por quê |
|---|---|---|
| Topo | **250** | Barra de progresso, foto de perfil e nome do app |
| Base | **340** | Campo "Enviar mensagem", figurinhas de link/CTA |
| Laterais | **64** | Respiro e botões laterais |

- **Área de informação:** 952 × 1330 px, de x 64–1016 e y 250–1580.
- **Distribuição da casa** (ver `composicao.md` §4):
  - cabeçalho (logos ou nomes) a 16–25% A;
  - pessoa a 22–60%;
  - título a 45–75%;
  - datas a 70–80%;
  - endereço e logo a 79–82%.
- **Título:** 80–88% da largura útil. A maior linha mede ≈ 10–13% da altura.
- O endereço completo cabe aqui (no LED, não).

### A2. Feed: 1080×1350
| Margem | px | Por quê |
|---|---|---|
| Laterais | **100** | A grade do perfil mostra o post em 3:4 e corta ≈ 34 px de cada lado. Somados aos 64 px de respiro, dão 100 px |
| Topo e base | **64** | Respiro |

- **Área de informação:** 880 × 1222 px, de x 100–980 e y 64–1286.
- **O título precisa ser legível na miniatura da grade.** Maior linha ≥ 9% da altura (≈ 120 px). No máximo 2–3 linhas.
- **Montagem a partir do stories:** mesma hierarquia, mas comprimida.
  - A pessoa ocupa 40–55% da altura (em cima ou de lado).
  - O título fica no terço central e inferior.
  - Datas em linha única ou pílula.
  - Endereço só em 1 linha curta, ou fica na legenda.
- **Série com 4+ preletores:** no feed, a banda de datas vira 2 linhas de 2. Se não couber legível, faça um post GERAL e um post por data.

### Quadrado 1080×1080 (opcional, só se pedirem)
Margem de 64 px. Mesmas regras do feed.

---

## B. Igreja: painel de LED 1920×1080

| Margem | px | Por quê |
|---|---|---|
| Laterais | **96** (5% L) | Bordas do painel e cantos menos legíveis |
| Topo e base | **54** (5% A) | Idem |

- **Resolução:** 1920×1080 é o padrão da casa. Confirme a resolução física do painel (`identidade.md`) e exporte na resolução nativa. Nunca amplie depois.
- **Lido à distância, no salão:**
  - **texto mínimo** com altura de cap ≥ 3,5% A (≈ 38 px) para info (data, hora, nome do pregador quando é rótulo de apoio) e ≥ 6% A para nomes quando são o destaque (grade de preletores); rótulos de apoio (nome da igreja no topo, "MINISTRAÇÃO") ≥ 2,5% A;
  - título com 12–20% A na maior linha;
  - nada de linha fina < 2 px;
  - nada de corpo de texto longo;
  - versículo só com a referência ou em 1 linha.
- **Sem endereço** (o público já está na igreja). Data, hora e, se preciso, sala ou local interno.
- **Fundo preferencialmente escuro ou médio,** porque branco chapado ofusca no LED. Contraste alto texto/fundo.
- **Peças extras de LED nas séries:**
  - `LED-00-GERAL` (todos os preletores);
  - `LED-01-LOGO` (só título, para o loop do telão);
  - `LED-<DIA>` (uma por data);
  - `Contador-<N>` (contagem regressiva).
- Disposições: `composicao.md` §2 (D1–D10).

---

## Diferenças que não podem ser esquecidas
| Item | Stories | Feed | LED |
|---|---|---|---|
| Endereço | Sim (2 linhas) | 1 linha ou legenda | **Não** |
| Versículo | Curto, no cabeçalho | Só a referência | Só a referência / 1 linha |
| Nº máx. de preletores numa peça | 4 (+ banda de datas) | 4 (2×2) | 8 (colunas laterais) |
| Margem informação | 250 / 340 / 64 | 64 / 64 / 100 | 54 / 54 / 96 |
| Logo (só símbolo) | Base, dentro da margem (≥ 340 px do fundo) | Base, dentro da margem | Base ou fim da linha de info |

## Prática encontrada no acervo (2025–2026)
- Os finais antigos usavam **um único vertical 1080×1920 (SOCIAL)** para feed e stories, e no feed ele era cortado.
- A partir de agora, a regra é a deste arquivo: **stories e feed são peças separadas**, cada uma com a sua margem.
