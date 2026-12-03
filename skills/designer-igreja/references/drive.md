# Google Drive — o banco de dados da igreja

Pasta oficial: **"MINSTERIO DO AMOR"** (id `1MOOyEkGMWLd7fkKx9m1dOrRFvpwoR5GH`). Tudo começa aqui. O mesmo Drive tem arquivos de outros negócios — ignore o que estiver fora desta pasta (exceto a pasta sincronizada "MINISTERIO DO AMOR - LED", id `1vK2y9g7Vy0tN0PCuUu3IidI_0iDlMvfS`).

## Estrutura (mapeada em 2026-12-03)
| Pasta | id | Conteúdo | Uso pela skill |
|---|---|---|---|
| `00. PSD` | `1nri1fL-7z4VzwAQtZAuqGhp31zlO0xtt` | Partes 01/02/03 → uma pasta por série com o PSD **e os PNGs finais exportados** (`<Série>-LED-…`, `-SOCIAL-…`, `-Contador-…`, `-PERFIL-…`, `-ELEMENTO-…`). 200+ PSDs, quase todos 30 MB–2,3 GB | Finais = referência de estilo e QA. PSDs grandes só com acesso local (ver estudo-acervo.md) |
| `01. Pregadores (PNG)` | `16Ega7z2MJulhWRQjQPQjHrhPrZ9bUTms` | ~110 fotos `Nome Sobrenome [n].png` (maioria recortada, algumas JPG/fundo branco), 0,5–22 MB | Fonte nº 1 da foto do ministrante |
| `02. Logos` | `1v2MgDrCOgSnJLM3ufuz8DHI5VlZfvMeE` | Subpastas: Ministério do Amor, AMA, Homens, WAKE, FLY, KIDS, Ignição, Grupos da Cidade | Símbolo oficial e logos de sub-ministério |
| `03. Fontes` | `1UNSmGVNI5btfcMfTitAbx9IW5Vzs3o-U` | 30 zips Google Fonts + packs (Definitive Fonts Pack, Pack de Designers, Envato, Datas sazonais, Outros) | Tipografia (ver identidade.md) |
| `04. Banco de Elementos` | `1Ul-j5hp_8u2wtdWZoOpZlEefLB2Pryqn` | `LEIAME.md` (síntese de 136 pins), `paletas.csv` (6 paletas), `fontes.csv` (41 famílias com papel), `pins_pinterest.csv` (279 pins com nota A/B/R e tema), `galeria_pinterest.html`, `fontes_google_parte1-3.zip` | Banco de inspiração + regras de tipografia/paleta |
| `05. Inspiração - Banners 2025-2026` | `10ESMeFn2Q_vPkF7CFZ8_qA_aIb4BjfwO` | Cópias dos finais 2025 (`1CdRNvrFrpX65BVo2AZuZIVtZWe9NrSWe`) e 2026 (`1gnV1QFQQgjD1zMn6Lw3WAmZP4uJkMoFv`); `00. Elementos da casa` (`1z0aa9u1Jupj4AdpRRqqQS7mZ7YBJIgry`: 16 Gradients LED, BGs, elementos S, FLY); doc `LISTA - Elementos para baixar` | Primeira parada para inspiração interna e fundos prontos; a lista diz o que falta baixar |
| `BANNERS 2026` | `1a30Nz0NC6yG_bqmrbWr5R0vo4cC6jNoF` | MANHÃ COM DEUS, QUARTAS (Thumb + SM por preletor) | Finais de redes/YouTube |
| `SONHOS 2026` | `1BjVwMXhV2xdnffrmCH3VYHdikUSm2FGr` | FOTOS (≈90 fotos do evento), MATERIAIS | Fotos reais de palco/plateia para fundos F1 |
| JUNHO, THUMBNAIL, Social Media | — | Peças por mês/canal | Referência |

Logos oficiais (pasta `02. Logos/Ministério do Amor`, id `1N6KY3odzw3GpmX-vyg9JCzqfP_vNGEpm`):
- `APP-ADAMOR-LOGO-5-SYMBOL-DARK.png` (id `1luNerGAlhcVef9s6e0e-PeHGwoON1UQ6`) — **símbolo sem escrita**, base do `assets/marca/logo-simbolo.png`.
- `APP-ADAMOR-LOGO-4-SYMBOL-LIGHT.png`, versões com escrita (`LOGO-0…3`), `Logo_ADMinistAMOR_*` (vetor CDR/PDF na subpasta antiga).
- AMA tem versões "**sem Escrita**" prontas (pasta AMA, id `11KC0ZburdDxaqkWiaq1PZ8AZDpdIL9eu`).

## Buscar a foto do ministrante
1. `search_files` com `parentId = '16Ega7z2MJulhWRQjQPQjHrhPrZ9bUTms' and title contains '<Sobrenome>'`. Tente nome, sobrenome, sem acento, apelido ("Jú Mendes").
2. Vários arquivos da mesma pessoa (`Nome 0/1/2…`): baixe os ≤ 10 MB e escolha pelo `analisar_foto.py --led` (resolução, recorte, enquadramento) + olhar de retocador.
3. Arquivo > 10 MB: o conector não baixa — peça ao usuário o arquivo ou use uma versão menor.
4. Nada encontrado → pedir upload e sugerir salvar em `01. Pregadores (PNG)` como `Nome Sobrenome.png` (recortado, ≥ 2000 px de altura).
5. Também procure fotos de palco em `SONHOS 2026/FOTOS` e pastas de eventos — para fundo F1 e para preletores sem foto recortada.

## Problemas já encontrados no banco de pregadores (2026-12-03)
- `Weder Ribeiro 01.png` — **não está recortada** (fundo branco) e 1024 px: remover fundo e preferir `Weder Ribeiro 00.png`.
- `Rodolpho Bernardes 3.png` — 960×1280: fraca para LED; preferir `Rodolpho Bernardes 0.png`.
- `Philipe Guedes.png` — pessoa ocupa 21% do arquivo e há resíduo de chão/reflexo sob os sapatos: cortar o canvas e limpar.
- Arquivos acima de 10 MB (ex.: `Glênia Calixto.png` 22 MB, `Iraídes Calixto 0.png` 17 MB) não passam pelo conector.

## Salvar entregas
Siga a convenção da casa: `<Série>-<MÊS>-LED-00-GERAL.png`, `-LED-01-LOGO`, `-LED-<DIA>`, `-SOCIAL-00-GERAL`, `-SOCIAL-<DIA>`, `-Contador-<N>`, na pasta da série. Sem Drive conectado, entregue os arquivos e diga onde salvar.
