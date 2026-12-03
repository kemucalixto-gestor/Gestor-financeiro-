---
name: video-motion
description: Padrões de vídeo e motion do Caio — specs, estética, voz, QA, aprovação e entrega já validados em ~50 produções (canal Mundo em Camadas, Igreja Cidade do Amor / Ministério do Amor, Stickman "E se…", Fora de Cena, formato caramelo/memes, trabalhos de cliente). Use SEMPRE que a tarefa envolver criar, editar, revisar, renderizar, narrar, legendar, fazer capa, postar ou planejar qualquer vídeo, Reel, Short, TikTok, vinheta, motion graphics, abertura de culto, loop de telão/painel LED, curta-metragem, animação 3D (Blender, three.js, Remotion, HyperFrames) ou trilha/mix de áudio — mesmo que o pedido não diga "skill" nem cite o projeto.
---

# Vídeo & Motion — o jeito Caio

Destilado de ~50 sessões reais (nov–dez/2026). Cada regra aqui veio de uma correção, aprovação ou bronca do Caio. **Não reabrir decisões já tomadas.**

## 0. Antes de qualquer coisa: qual projeto?

| Sinal no pedido | Projeto | Ler |
|---|---|---|
| curiosidade, física, "você construiu", bunker, VMC, fila, Drive "00 - Motor 3D", Shorts/Reels do canal | **Mundo em Camadas** | `references/mundo-em-camadas.md` |
| culto, telão, LED, pastor, versículo, ordenação, Quarta Profética, Amor News, welcome, banner animado | **Igreja Cidade do Amor / Ministério do Amor** | `references/igreja.md` |
| Stickman, Wallisson, Marvel/Dr. Destino, Fora de Cena, caramelo, memes, "TikTok criminoso", cliente | **Formatos avulsos** | `references/formatos-avulsos.md` |

Sempre ler também: `references/voz-e-audio.md`, `references/qa-e-entrega.md`, `references/rejeitados.md`. Ferramentas e comandos: `references/ferramentas.md`.

Se o projeto não estiver claro, pergunte em uma linha — não presuma.

## 1. Papéis (inegociável)

- **Caio dirige, Claude executa tudo.** Ele só aprova, rejeita ou escolhe direção. Só pedir a ele: login, gasto de dinheiro/crédito, aprovação.
- Português simples, direto. Ele vê tudo **pelo celular**: mande o vídeo/imagem no chat, roteiro inteiro no chat (não só em arquivo).
- Ele dá retorno com minutagem ("1:33", "38 a 41 s"). Responda com o que mudou em cada ponto.
- Quando ele pede análise ("como diretor, o que melhoraria?") → **liste numerado e NÃO altere** até ele escolher os números.
- Informe andamento em tarefas longas (% ou etapa). Ele reclama de silêncio ("eai??", "?").
- Ele aceita bug pequeno ("ficou bom, por mais que teve alguns bugs") — não trave entrega por perfeccionismo, mas **registre a lição**.

## 2. Fluxo padrão de produção (todos os projetos)

1. **Briefing/roteiro** → no chat, com fatos e fontes. Aprovação explícita.
2. **3 ganchos** (A Impacto / B Conflito / C Curiosidade) com recomendação → ele escolhe. (Exceto lote delegado.)
3. **Prévia leve muda ou com voz de teste curta** (540×960 vertical / 1280×720 horizontal, fps reduzido ok). Nunca render final antes de "aprovado".
4. **Voz paga só depois do "sim"** — teste de 1 frase → "voz aprovada" → corpo gerado **uma vez**. Nunca regerar sem pedido.
5. Correções por trecho (re-render só a faixa de quadros afetada).
6. **"Aprovo, renderize"** → render final.
7. **QA completo** (ver `qa-e-entrega.md`) + revisão cega por agente novo sem contexto quando ele pedir ("como se fosse um humano", com olhar de hook/copyright/design).
8. Entrega: arquivo no chat (cópia ≤30 MiB) + Drive com link + registro.
9. **Postar/agendar só com ordem explícita.** Trabalho de cliente nunca vai para canal/fila.

Exceção: **lote delegado** (ex.: Lote 12, D-080) — sem paradas de aprovação, salvo item proibido ou fato central sem fonte.

## 3. Regras-mãe de estética

- **Gancho no 1º segundo**, com ação já no quadro 0, legível sem som. Nada de "Você sabia / Hoje vamos / Neste vídeo".
- **Nunca escuro.** Prévias escuras são reprovadas na hora (YAVG alvo ≥ ~45, ideal ~60+).
- **Nunca texto sozinho em fundo parado** — "cara de amador / ChatGPT / Canva". Sempre fundo vivo, camadas, elementos em movimento.
- **Câmera calma e contínua** (voo tipo drone, sem cortes bruscos), mas sem excesso de movimento ("pode ficar enjoado"). Planos de 3–7 s; nunca câmera sempre de frente.
- Transições suaves e motivadas (match cut, máscara, fade 0,35 s). **Proibido:** flash branco, glitch, giro, zoom exagerado, efeito de slide, riser/impacto de trailer em peça emocional.
- Texto nunca sobre rosto ou sobre a ação principal; nunca cortado na borda; rótulos não se sobrepõem.
- Números com fonte; nenhum número inventado.
- Humor/meme só se fizer sentido com a fala anterior. Absurdo e sinistro: sim. Ensinar crime/perigo real: não.

## 4. Voz — resumo (detalhe em `voz-e-audio.md`)

- **ElevenLabs direto, sempre.** Não perguntar provedor ("Usar a porra do elevenlabs toda vez"). Vibi só como reserva.
- **Voz padrão: Will** (`CstacWqMhJQlnfLPxRG4`). Não trocar sem ordem ("A voz do will porra").
- **Tags de emoção obrigatórias** — narração "seca/igual/sem emoção" é reprovada.
- Vozes grátis/locais (Mac, Kokoro, TTS local) são rejeitadas até em rascunho.
- Clonar só a voz do próprio Caio, nunca voz de biblioteca.
- Nunca exibir/copiar chave de API (fica em `.env`).

## 5. Áudio — alvos

| Destino | Loudness | Pico | Observação |
|---|---|---|---|
| Redes (Reels/Shorts/TikTok) | −14 LUFS | −1,5 dBTP | voz ≥ 20 dB acima do pior efeito |
| YouTube longo / Stickman | −14 a −16 LUFS | −1,5 dBTP | trilha ~20 dB abaixo da fala |
| **Telão/PA da igreja** | **−16 a −18 LUFS** | −1,5 dBTP ou menos | **cortar grave**, realçar médio/agudo; receita em `igreja.md` |

## 6. Entrega — formato base

- Vídeo: H.264 **yuv420p faixa tv (bt709)** + AAC, `+faststart`. **Nunca yuvj420p** (não abre no celular dele).
- Vertical 1080×1920 (redes) · Horizontal 1920×1080 (telão/YouTube longo).
- Se > 30 MiB: mandar cópia leve (crf 27 ou 720p) no chat e o arquivo cheio no Drive.
- Nomes versionados `NOME_vN.mp4`; final aprovado com nome distinto (`..._FINAL_DD-MM_1080p.mp4` + `_celular.mp4`).

## 7. Ao terminar cada vídeo

- Relatório curto: arquivo, duração, gancho, QA (LUFS/pico/brilho), gasto de voz/GPU, Drive, fila/agendado, **pontos fracos**, e **o que NÃO foi conferido** (ex.: "não ouvi o áudio, só transcrição").
- Registrar lições novas: se o Caio corrigiu algo que não está neste skill, proponha adicionar em `references/rejeitados.md`.
