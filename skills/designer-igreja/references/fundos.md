# Especialidade: fundos

Fundo bom + cores harmônicas + foto bem tratada = banner muito bom. O fundo é o diferencial contra o amadorismo, então a skill trata fundo como especialidade: tem repertório, receitas e régua de qualidade.

## 1. Famílias de fundo (repertório da Cidade do Amor)
| Código | Família | Receita (camadas, de trás para frente) | Clima / uso | Referências do acervo |
|---|---|---|---|---|
| **F1 palco** | Palco e luzes | foto de palco/treliça/refletores desfocada e dessaturada → color grading da paleta (overlay 40–60%) → feixes de luz (screen) → vinheta forte → grão | Quartas, cultos, homens, noite | Quartas 2023/2025, Workshop Homens |
| **F2 luz-quente** | Creme editorial com luz | gradiente creme/bege → light leak âmbar/pêssego (screen) → bokeh suave → palavra gigante em script 6–10% → grão leve | Mulheres, conferências elegantes, celebração | Conferência Mulheres, Jú Mendes, Projetando |
| **F3 papel-grunge** | Papel/textura analógica | cor base → textura de papel/concreto (multiply/overlay) → riscos, poeira, dobras → linhas topográficas ou malha 3–8% → grão forte | Vigília, cultos tipográficos, jovens | Culto de Manhã, Vigília, Julho Profético |
| **F4 editorial** | Cor sólida + retícula | blocos de cor viva → retícula halftone 8–15% → palavra gigante bold vazando da borda → fotos P&B recortadas | Conferências jovens | Raízes Profundas, Atraídos |
| **F5 aurora** | Gradiente mesh/blur | 2–3 manchas de cor bem desfocadas (blur 150–300px) → formas curvas grandes (arcos, "S") com 10–20% de diferença de tom → grão | Peças de logo, contadores, premium | Logo Ministério do Amor, Contador Sonhos, Bazar |
| **F7 colagem pop** | Blocos + xadrez + retícula | grade de blocos de cor viva (3 cores) → xadrez/padrão distorcido → fotos P&B recortadas em retângulos → retícula halftone 10–20% → grão forte | Jovens WAKE/FLY | Conexão, Conviver |
| **F8 céu** | Céu dramático + papel | foto de céu (pôr do sol, nuvens) levemente dessaturada → papel rasgado nas bordas (multiply) → luz difusa central → grão | Oração, jejum, campanhas espirituais | 40 Dias de Céus Abertos |
| **F9 fita/curva** | Forma curva gigante | fundo da paleta → 1–2 formas curvas enormes (S, fita, arco) com 8–20% de diferença de tom e degradê interno → bokeh/brilhos pequenos → grão | Mulheres, homenagens, conferências femininas | Conferência Sonhos, Esposa do Pastor |
| **F6 objeto** | Foto temática com profundidade | foto de objeto com profundidade de campo → gradiente da paleta sobre metade da imagem (onde vai o texto) → grão | Ações sociais, bazar, jantar | Ação com Amor, Bazar, Jantar |

No render: campo `"fundo": "palco" | "luz-quente" | "papel-grunge" | "editorial" | "aurora" | "objeto"` + `fundo_url` (foto/textura do acervo, quando a família pede) + `marca_dagua` (palavra gigante de fundo).

## 2. Como escolher
1. Inspiração enviada → identifique a família mais próxima e siga a receita.
2. Sem inspiração → padrão por contexto: Quartas/cultos noturnos → F1 ou F2 (luz-quente laranja, como Quartas MAR 2026); Mulheres/AMA → F2 ou F9; Vigília/oração/jejum → F1, F3 ou F8; Jovens WAKE/FLY → F4 ou F7; Homens/ensino → F5 azul; logo/contador/premium → F5; ação social → F6.
3. Série recorrente → mantenha a família da edição anterior e mude a paleta (identidade da série + novidade do mês).

## 3. Régua de qualidade do fundo (medida no acervo)
Rode `python3 scripts/estudo_acervo.py <pasta-com-as-pecas> <saida>` nas peças geradas e compare:
- **grão ≥ 2,5** (acervo 2022–26: 2,5–10; peças de 2026: mediana ~6 → mire 4–8)
- **profundidade de fundo ≥ 19** (acervo: 19–76) — abaixo disso é fundo chapado. Exceção: F7 colagem pop (cor chapada é estilo, mas exige retícula + grão ≥ 6)
- fundo não pode competir com o rosto: o ponto mais claro/saturado do fundo fica atrás ou ao lado do assunto, não sobre o texto
- LED: fundo mais escuro nas áreas de texto; nada de textura fina e contrastada atrás de letras pequenas

## 4. Banco de fundos (o que guardar)
Cada fundo extraído/criado vai para `Comunicação/Elementos/fundos/<família>/` com registro no catálogo:
`{ "arquivo": "...", "familia": "F1 palco", "cores": ["#..."], "tom": "escuro", "origem": "PSD/serie/ano | banco livre (licença)", "formatos": ["LED","stories"], "notas": "treliça à esquerda, luz central" }`
Fundos reais já catalogados a partir das finais 2026 (cores medidas): Manhã com Deus ABR F1/F2 escuro quente #0C0605→#D48B76 · Quartas MAR F2 sol laranja em creme #FDECE5/#D29177 · Sonhos F9 caramelo #7A472B→#BC8263 · Rede de Homens F5 azul #031534→#5E7FAD · Código do Crescimento F1 frio #011738/#5C6C95 · Esposa do Pastor F9 coral #F67D6C/#F14B5A · 40 Dias F8 céu #DECEBB/#F0B787 · Um Ato de Amor F6 vermelho #9F001C · Festa das Águas F4 creme + fotos azuis duotone #09273F · Conviver/Conexão F7.
Prioridade de captação:
1. **`Gradients LED.psd`** (Drive, 2026, ~1,5 GB) — provavelmente já é uma biblioteca de gradientes da casa (F5). Primeiro da fila.
2. Camadas de fundo dos PSDs grandes de 2025–2026 (Quartas, Manhã com Deus, Conferência Sonhos, Vigília Céus Abertos, Código do Crescimento).
3. Fotos de palco/plateia da própria igreja (F1) — já existem ≈90 em `SONHOS 2026/FOTOS` (ex.: IMG_1707, palco roxo com refletores, 2048 px) — melhores que banco de imagem porque são reais.
4. Texturas livres (papel, grão, poeira, light leaks, bokeh) de fontes com licença clara.

## 5. Erros de fundo que denunciam amadorismo
Cor única sem luz · gradiente linear "de PowerPoint" com duas cores saturadas · foto de banco genérica nítida competindo com o preletor · textura em 100% de opacidade · luz que não conversa com a luz da foto · fundo de uma família + elementos de outra (ex.: aurora com rasgos de papel).

## Biblioteca de elementos da casa (levantamento dos banners 2025–2026)
- Fundos prontos: `05. Inspiração - Banners 2025-2026/00. Elementos da casa` (16 gradientes LED com grão, BG gradient vertical/horizontal, FLY gradient/BG/wallpaper, letras "S" da Conf. Sonhos).
- Elementos mais usados nos finais, em ordem: grão (quase todas), gradiente vinho→laranja→pêssego, letra-fantasma gigante, foto de palco/luz, sparkle 4/8 pontas, pílulas de data, papel/tecido, halftone, bokeh, círculos concêntricos.
- Lista completa com prioridade e termos de busca: Google Doc `LISTA - Elementos para baixar (análise banners 2025-2026)` na mesma pasta.
