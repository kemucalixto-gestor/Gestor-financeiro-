# Mundo em Camadas (VMC) — canal de curiosidades 3D

## Regras de operação vigentes
- **D-074:** um vídeo por pauta, sem trial/teste A/B de vídeo, **uma sessão por vídeo**. Os 3 ganchos servem só para escolher a abertura.
- **D-080 (lotes delegados):** quando o dono delega o lote inteiro, não parar para aprovação, salvo item proibido ou fato central sem fonte.
- **D-044:** nenhuma melhoria visual relevante sem referência profissional + medida antes/depois.
- **D-084:** grade de **4 posts/dia — 9h, 12h, 16h, 20h** (desde 27/11). Extras fora da grade = teste (ex.: 15:17).
- Só decisão APROVADA vira regra. Registrar cada vídeo em `Editorial\REGISTRO_DECISOES.md` (bloco `*D-0XX · NN Tema:*`, só acrescentar no fim).
- Evitar: só trocar o objeto de um hit, "engenhoca antiga", repostar hit, vários vídeos do mesmo tema na mesma semana, tema sem dor universal. Família nuclear/bunker saturada (D-046).

## Formato e specs
- 1080×1920, **24 fps**, H.264 yuv420p tv bt709, AAC, ≤ 90 s.
- Durações: virais "Você construiu" 72–87 s · leva padrão 45–78 s (~13–15 falas, ~180 palavras, ~930 caracteres) · física curta 42–58 s.
- Longo YouTube: 1920×1080 24 fps (ex.: 11:47), sobe por `postar_longo.py`, fora da fila de Shorts. Capa longo 1672×941 < 2 MB; até 3 capas no "Testar e comparar" do YouTube, título fixo (D-068).
- Prévia: 540×960. Cópia celular ≤ 30 MiB (crf 27).

## Estrutura editorial
**Gancho (0–3 s):** contradição/falha, ≤ 12 palavras, 1 evento na tela, funciona sem som. Ex.: "Esse gelo pega fogo. E tem dele no mar do Brasil." · "Seu avião está apontando pra grama. E vai pousar certinho na pista."

**Receita A — "Você construiu" (a campeã, base poço canadense):**
"Se você… → Mas… → Então você… → Esse é o [nome]" · 4–7 peças, cada uma com analogia doméstica · erro mostrado em imagem · rehook no meio ("Parece estranho, mas…") · número com fonte · fecho "Parabéns! Você construiu…" · último quadro = primeiro (loop).

**Receita B — revelação/zoom:** régua de escala + número chocante + CTA dizendo para quem mandar o vídeo (gera envio ~3%).

**Receita C — "Três dias sem…":** lista cronológica em 1ª pessoa, números pessoais (R$ 12, 30% de bateria), dilema final.

O que performa: dor/medo universal; ~2–3% de envio; tempo médio 44–51 s.

**Fatos:** nenhum número sem fonte (USGS, manuais, normas, Inmetro); números falados por extenso; siglas por extenso; rótulo ESTIMATIVA quando couber; não afirmar potabilidade/segurança sem norma; sem isca de comentário dentro do vídeo. Fontes ficam no `andamento.md`, **nunca no post**. Não misturar fenômenos diferentes.

**Segurança:** nunca incentivar fogo/gás em casa; nada de perigo a passageiro; selos "RECRIAÇÃO EM 3D", "ESQUEMA SIMPLIFICADO", avisos tipo "METANO É INFLAMÁVEL", "siga a Defesa Civil".

## Estilo visual
**"Você construiu" (Blender — pedir explicitamente; o CLAUDE.md do Motor 3D usa motor-v2 por padrão):**
maquete low poly, cores chapadas, pouco brilho; mundo fechado com casa de tijolo; corte lateral do terreno só quando a fala é sobre o subsolo; cada peça cresce do zero com quique no segundo em que é nomeada; fluxo em bolinhas, canos semitransparentes; **código de cor:** amarelo = peça, vermelho = falha, azul = água, roxo = bactéria; sem humano; câmera nunca sempre de frente.

**Motor-v2 (three.js + Remotion):** sombras, N8AO, ACES; cores reais saturadas; sem contorno preto, sem cel-shading, sem cena escura. Objeto principal = coisa mais colorida da cena (excesso de cor vira "cara de criança").

**Câmera:** calma, plano-sequência ou cortes a cada ~3,5 s no longo; fade 0,35 s em cortes (sem quadro preto); planos concretos > globo/mapa.

**Legenda:** palavra por palavra, 1–2 palavras, centro, Montserrat ExtraBold branca com contorno preto, nomes de peça em amarelo, rótulo amarelo no topo ("DRENO"). Corrigir à mão erros do Whisper em `palavras.json`.

**CTA final:** cartão centralizado + seta para baixo, ≥ 5 s segurando o último quadro; selo de reforço ~60 s; objeto do kit aparece na tela quando citado ("COMENTA LANTERNA").

**Cena — erros que o dono já apontou:** objeto dentro de outro, escala errada, parede piscando, entrada sem porta, ✓ fora do quadro, sistema sem saída de ar, CTA fraco, prévia escura, rosto 3D realista feio (MPFB rejeitado).

## Capa
- Molde `capa.html` + `capa.js` (CONFIG: fundo, título 3 linhas, círculos c1/c2, setas, ✗/✓) → `capa_print.py` (Edge headless) → `capa.png` 1080×1920 + `previa_3x4.jpg`.
- Título 3–4 palavras CAIXA ALTA em 3 linhas curtas, ✗ no erro e ✓ no certo, **tudo dentro do recorte 3:4**. Ex.: "ELE POUSA / TORTO / DE PROPÓSITO".
- Juntar os elementos mais chamativos na capa.

## post.txt (mesmo texto em todas as redes)
- 100–200 caracteres (`len()`), 1 frase sobre o vídeo + chamada para comentar ("Comenta aqui 👇") + até 5 hashtags do assunto (volume medido no TikTok Studio) na linha seguinte.
- Sem fontes, normas, dados ou avisos.
- Comentário: curto, dinâmico, só pergunta/CTA ("…? 👇 SIM ou NÃO"), sem teoria. **Não fixar no YouTube**; fixar no IG é manual (API não permite).

## Distribuição
- Drive: `G:\Meu Drive\00 - Motor 3D\NN - <título-frase>` (conferir número livre; SHA local = Drive).
- Fila: backup `fila.json.bak_<dd-mm>_antes_<NN>` → `fila_add.py "<pasta>"` → regravar `agendado` no mesmo processo Python → conferir outros itens intactos, manter indentação original. Avisar se ≤ 6 pendentes.
- IG/FB/YouTube automáticos. **TikTok manual** (entregar vídeo, capa, descrição; ficha `tiktok_hoje.md`).
- Tarefa única no Agendador do Windows quando necessário (copiar modelo `MundoEmCamadas-<Tema>-DD-MM-HHMM`). PC precisa estar ligado/suspenso com internet.
- Métricas em 24 h / 72 h / 7 d (`coletar_tudo.py`, `tiktok_coleta.js` só leitura) → `REGISTRO_DESEMPENHO.csv`.

## Pastas
- Projeto: `E:\Estudio Viral\Mundo em Camadas\` (`CLAUDE.md`, `CORRECOES.md`, `Editorial\REGISTRO_DECISOES.md`, `CENTRAL_DE_OPERACOES.md`, `Editorial\ROTEIRO_<TEMA>_V2.md`).
- Motor: `C:\Users\Usuario\Documents\Motor 3D\` (`motor\pipeline\`, `motor\docs\03-estilo-visual.md`, `12-vmc-receita-do-no1.md`); vídeos reais em `E:\Redes\Motor 3D\videos\vmc_<tema>\` (junção no C:, regra do SSD).
- Referência do poço canadense: `Motor 3D - Arquivo\poco_canadense`.
- Postagem: `E:\00 - VS CODE\postar\` (`agenda.py`, `postar.py`, `fila.json`, `LEIA.md`).

## Entregáveis por vídeo (pasta `vmc_<tema>\`)
`roteiro.txt`, `roteiro_fala.txt`, `ganchos.md`, `andamento.md` (histórico, fontes, gasto de voz, conferências, pontos fracos), `voz\` (bruto, `narracao_110.mp3`, `palavras.json`, `transcricao.txt`), `_trabalho\` (frames, `_capa`, versões antigas, `_qa`), `final\<nome>.mp4`, `final\capa.png`, `final\post.txt`, `final\previa.mp4`, `folha_2s.jpg`.
