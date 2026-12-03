# DNA visual da Cidade do Amor — estudo do acervo

> Base: 18 banners finais (2022–2026) analisados visualmente e por métricas (`scripts/estudo_acervo.py`), cobrindo Manhã com Deus, Quartas Proféticas, Vigília, Julho Profético, Projetando, Conferência Atraídos, Conferência de Mulheres Sonhos (AMA), Raízes Profundas, Culto de Manhã, Workshop de Homens, Jantar dos Namorados, Ação com Amor, Bazar Amor Premium, peças de logo e contador.
> Atualize este arquivo a cada novo lote estudado (ver `estudo-acervo.md`). É a principal referência de estilo: **parta daqui antes de criar qualquer coisa**.

## 1. Nível de referência
O acervo é de nível profissional (agência). O padrão a perseguir é esse — não "um banner bonito genérico". Uma peça nova deve parecer da mesma família das melhores peças de 2024–2026.

## 2. Assinaturas presentes em praticamente todas as peças
| Assinatura | Como aparece | Régua medida |
|---|---|---|
| **Grão/ruído de filme** | Sempre, do sutil ao forte | índice de grão 2,5–9,4 (só peça de logo pura < 1) |
| **Fundo com profundidade** | Luz central, gradiente, foto desfocada ou textura — nunca cor única "lisa" | profundidade de fundo 23–58 |
| **Foto tratada** | P&B ou com grading da paleta; contraste alto; pessoas se fundem ao fundo na base | — |
| **Luz** | Light leaks, bokeh, refletores de palco, halo atrás das pessoas | vinheta/centro iluminado na maioria |
| **Subtítulo em caixa alta muito espaçada** | "RAÍZES PROFUNDAS", "PALAVRAS QUE LIBERAM MILAGRES", "SERVINDO VIDAS COM AMOR" | tracking ~0,3–0,5em |
| **Data/hora em pílula ou caixa** | Cápsulas arredondadas, caixas escuras translúcidas ou contornadas | — |
| **Versículo** | Pequeno, em canto ou na vertical (ex.: "EZEQUIEL 37:4-6", "JEREMIAS 17:8") | — |
| **Palavra gigante de fundo (marca d'água)** | Título repetido em script ou bold com baixa opacidade atrás de tudo ("Conferência", "Manhã com Deus", "RAÍZES", "CONF") | opacidade 5–15% |

## 3. Tipografia (três famílias de uso)
1. **Serifa display de alto contraste** — dominante desde 2023 (SONHOS, PROJETANDO, DEUS, PROFÉTICAS 2023, BAZAR AMOR, contador "30"). Clima: elegante, editorial, celebrativo.
2. **Grotesca/condensada pesada** — energia e impacto (VIGÍLIA, HOMENS, ATRAÍDOS, PROFÉTICAS 2025, RAÍZES).
3. **Script/caligráfica como acento** — uma palavra só ("com Deus", "dos", "com", nomes de preletores em 2022, marca d'água).
Combinação típica: display (1 ou 2) + subtítulo espaçado sans + no máximo 1 acento script.
Nomes das fontes exatas: ler nas camadas de texto dos PSDs grandes quando estudados (pendente). Equivalentes Google Fonts para o render: serifa → "Bodoni Moda"/"Playfair Display"; grotesca → "Anton"/"Archivo Black"/"Bebas Neue"; sans de apoio → "Montserrat"/"Inter"; script → "Mrs Saint Delafield"/"Allison".

## 4. Layouts recorrentes (LED 1920×1080 é o formato principal)
> Versão detalhada, com proporções e posições medidas: `composicao.md` (D1–D10). Equivalências: L1→D1, L2→D2/D3, L3→D4, L4/L6→D8, L5→D5, L7/L9→D9, L8→D7.
| Código | Layout | Quando usar | Exemplos |
|---|---|---|---|
| **L1 Grade de preletores** | Grupo de pessoas recortadas no centro; colunas laterais com data + nome; título grande embaixo no centro | Séries mensais com vários preletores | Quartas Proféticas, Manhã com Deus DEZ, Projetando |
| **L2 Pessoa + título** | 1–3 pessoas de um lado, título e infos do outro | Evento com preletor principal | Jú Mendes/Sonhos, Workshop Homens, Julho Profético, Vigília |
| **L3 Tipográfico puro** | Só tipografia + textura + logo | Peça "LOGO" de loop no telão, contador, culto sem preletor | Culto de Manhã, Contador Sonhos |
| **L4 Grade editorial** | Blocos de cor + fotos P&B em grid, anotações à mão, setas | Conferências jovens | Atraídos |
| **L5 Objeto temático** | Foto de objeto/cena (mãos com coração, cabides, corações 3D) + título | Ações sociais, bazares, eventos temáticos | Ação com Amor, Bazar, Jantar |

## 5. Paletas por clima (observadas)
| Clima | Cores (aprox.) | Onde |
|---|---|---|
| Creme quente editorial | #FBF3E7 #F6E4D3 #D6C09F #7C5A53 #7D3A1E | Mulheres/Sonhos, Projetando |
| Marrom/caramelo premium | #532702 #8D5934 #B57F5B #FAE3D1 | Contador Sonhos 2026, Bazar, Manhã DEZ |
| Palco frio (teal) | #0C1415 #243034 #3D5155 + destaque menta | Quartas 2023, Workshop Homens |
| Noite roxo + laranja | #1A121C #4A2F47 #946C77 + gradiente roxo→laranja no título | Quartas 2025 |
| Vermelho/brasa | #3C0D0E #560E15 #E28563 / #6B161C #D34A49 | Manhã com Deus 2022, Jantar Namorados, Ação com Amor |
| P&B + vermelho editorial | #171718 #EE391A #C0BEBE | Atraídos, Vigília |
| Lima elétrico + preto | #B0E249 #16171A | Raízes Profundas (jovens) |
| Verde-oliva + âmbar | #2B3B2A #3B5337 #C4974A | Peça de logo (acervo antigo) |
Padrão: 1 cor dominante + 1 destaque; foto P&B ou tingida para não brigar com a paleta.

## 6. Marca
- Igreja: **CIDADE DO AMOR** (nome a usar sempre). O acervo traz os nomes antigos "Ministério do Amor" e, até 2023, "AD Ministério do Amor" — não reproduzir. Instagram: confirmar.
- Símbolo: casa + coração + mão. Arquivo limpo extraído: `assets/marca/logo-simbolo.png` (preto, transparente — o render tinge com a paleta).
- Sub-marcas vistas: **AMA** (mulheres — Conferência Sonhos), **Homens Fortes** (homens), **WAKE** e **FLY** (aparecem em conferências jovens). Confirmar com a equipe.
- No acervo a logo costuma vir com o nome ao lado; a **regra nova** (`logo.md`) é usar só o símbolo, tingido — já praticado em Projetando (símbolo dourado na base central) e Ação com Amor (símbolo dentro do "O").

## 7. Convenção de entregáveis (ler nos nomes dos arquivos)
`<Série>-<MÊS>-LED-00-GERAL` (todos os preletores) · `-LED-01-LOGO` (só título, loop do telão) · `-LED-<DIA>` (um por data/preletor) · `-SOCIAL-00-GERAL` · `-SOCIAL-<DIA>` · `Contador-<N>` (contagem regressiva).
→ Série mensal = 1 GERAL + 1 LOGO + 1 peça por data, em LED e SOCIAL. A skill deve oferecer esse pacote completo.

## 8. Pontos fracos encontrados (o que a skill deve evitar/corrigir)
- **Erros de grafia publicados**: "ofmtalmológicas" (oftalmológicas) e "corte femino" (feminino) em Ação com Amor 2026; "ATM PRASE" (verificar: "ATM Praise"?) em Raízes Profundas. → revisão ortográfica obrigatória no checklist.
- **Blocos de texto longos no LED** (versículo de 9 linhas em Manhã com Deus DEZ) — ilegível a distância. LED: versículo só a referência ou 1 linha.
- **Muitos nomes/datas numa peça** (Projetando: 6 preletores + 6 datas) funciona no LED, mas não em stories — no stories, dividir em peças por dia.
- Endereço completo em LED ocupa espaço nobre; preferir no social/legenda.
Dias da semana conferidos nas peças estudadas: todos corretos.

## 9. Segunda rodada do estudo (2026-12-03) — 12 peças de 2026 + banco de elementos
Peças: Manhã com Deus ABR, Quartas Proféticas MAR, Conferência Sonhos (LED e lançamento stories), Rede de Homens, Conexão, Dia da Esposa de Pastor, Curso Festa das Águas, Conviver, Código do Crescimento, 40 Dias de Céus Abertos, Um Ato de Amor.

**O que se confirmou (assinaturas da casa)**
- Grão em tudo (2026: 4–10, mediana ~6). Fundo nunca chapado.
- Título display gigante ocupando 40–55% da largura no LED; palavra quebrada em sílabas ("SON/HOS", "PROFÉ/TICAS", "CRESCI/MENTO", "CONE/XÃO") é recurso recorrente.
- **Grade de preletores** com "data + nome" em bloco (L1) é o padrão das séries mensais (Manhã com Deus, Quartas).
- Fotos sempre com o mesmo grading da paleta (laranja nas séries quentes, azul em Código do Crescimento) e base dissolvendo no fundo.
- Símbolo da logo usado como ornamento dentro do título (Quartas MAR: dentro do "O") — confirma que a regra "só símbolo" já é linguagem da casa.

**Layouts novos identificados**
- **L6 colagem jovem**: grade de blocos de cor chapada + fotos P&B + xadrez/halftone + palavra vertical na borda (Conexão, Conviver). Exclusivo WAKE/FLY: aqui cor chapada é estilo, não defeito — desde que haja retícula/grão e variação de bloco.
- **L7 céu/papel rasgado**: foto de céu em pôr do sol + papel rasgado nas bordas + serifada de alto contraste em degradê (40 Dias). Para campanhas de oração/jejum.
- **L8 fita/curva**: grande forma curva ("S" da Sonhos, fitas da Esposa do Pastor) atravessando a peça e ligando foto e título.
- **L9 tipográfico repetido**: palavra repetida em contorno com brilho (Rede de Homens) + objeto-ícone dentro da letra (globo no "O").

**Erros encontrados nesta rodada (QA real)**
| Peça | Erro | Correção |
|---|---|---|
| Conferência Sonhos LED-00-GERAL | "INCRIÇÕES LIMITADAS" | INSCRIÇÕES |
| Dia da Esposa de Pastor LED | "Provérbios 19:40" (Pv 19 tem 29 versículos; o texto é Pv 19:14) | Provérbios 19:14 |
| Um Ato de Amor LED | CNPJ/PIX "64 542 034 0001 90" sem pontuação | 64.542.034/0001-90 (e conferir com a tesouraria) |
| Curso Festa das Águas LED | traço/vírgula solto colado ao "F" de FESTA | remover o elemento ou justificar |
| Dia da Esposa de Pastor | título "esposa **de** pastor" vs. arquivo "Esposa **do** Pastor" | padronizar o nome da campanha |
| 40 Dias (stories) | Nome da igreja duas vezes (texto no topo + logo), e com o nome antigo | manter só o símbolo; se houver texto, "CIDADE DO AMOR" |
Padrão dos erros: **digitação em informação secundária** (selo, versículo, chave PIX) — exatamente onde ninguém revisa. Por isso o checklist §1b de `qualidade.md`.

**Banco de inspiração (`04. Banco de Elementos`)**: 279 pins classificados (153 A, 70 B, 56 R; temas: culto 57, geral 53, conferência 50, natal 40, jovens 25, série 18, páscoa 18, palco 18). Os achados do `LEIAME.md` (fundo escuro + brilho laranja atrás da pessoa em 90 de 136; título condensado gigante + serifada/script pequeno + mono miúda) batem com o acervo da igreja. Use pins nota **A** como referência e **R** como "o que não fazer".
