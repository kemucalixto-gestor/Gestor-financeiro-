# QA e entrega

## Checklist de QA (rodar antes de dizer "pronto")
- [ ] `ffprobe -v error -show_entries stream=codec_name,pix_fmt,width,height,color_range,r_frame_rate` → H.264 **yuv420p, color_range tv**, AAC, resolução e fps corretos.
- [ ] Loudness e pico no alvo do destino (ver `voz-e-audio.md`). VMC: `qa_video.py` = **PASSA**.
- [ ] Voz × pior efeito ≥ 20 dB (redes).
- [ ] **Brilho:** luminância média (YAVG) — reprovar se escuro (< ~45). Cenas escuras clareadas com gama e re-render só do trecho.
- [ ] Folha de quadros a cada 2 s (`folha_quadros.py --projeto`) sem PRETO / ESTOURADO / PARADO, **olhada de verdade**, plano a plano.
- [ ] `validar_angulos.mjs --falhar` OK (motor-v2).
- [ ] Legenda = fala (palavra por palavra, erros do Whisper corrigidos).
- [ ] Nada cortado na borda, texto não sobre rosto/ação, rótulos sem sobreposição, nada espelhado, sem cartela em inglês.
- [ ] Sem trecho final mudo; sem frases emendadas; sem quadro preto entre cortes.
- [ ] Gancho visível no 1º segundo; CTA presente e forte.
- [ ] Capa dentro do recorte 3:4.
- [ ] Duração dentro da faixa do formato.
- [ ] Declarar o que **não** foi verificado (ex.: áudio não ouvido).

Revisão cega opcional (quando pedido ou peça importante): agente novo sem contexto assiste "como um humano", com olhar de hook viral, copyright e design, lista pontos a melhorar → corrigir → veredito do Caio.

## Comandos-base
Reencode seguro para celular (resolve "não abre"):
```bash
ffmpeg -i in.mp4 -vf "scale=in_range=full:out_range=tv,format=yuv420p" \
  -c:v libx264 -profile:v high -level 4.1 -crf 18 -preset slow \
  -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4
```
Cópia leve ≤ 30 MiB: mesmo comando com `-crf 27 -preset veryfast -b:a 128k` (ou `scale=1280:-2` / 720p).

Loudnorm 2 passadas (redes): 1ª `loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json`, 2ª com `measured_*` + `linear=true`.

Cortar pausas e acelerar voz: `silencedetect=noise=-35dB:d=0.35` → remover trechos → `atempo=1.10`.

## Versões e nomes
- Iterações: `NOME_vN.mp4` (+ `_previa_celular`), `PREVIA_N_rascunho_celular.mp4`. Guardar versões antigas em `_trabalho\_vN`.
- Final aprovado: nome distinto, ex. `TITULO__VERSAO_IGREJA__FINAL_DD-MM_1080p.mp4` + `_celular.mp4`.

## Entrega
1. Mandar o arquivo no chat (cópia leve se > 30 MiB).
2. Subir no Drive (pasta do projeto) e **trazer o link**; conferir tamanho/SHA.
3. Atualizar `andamento.md` / registro de decisões.
4. Postar/agendar **só com ordem**. Cliente nunca.
5. Relatório final curto (arquivo, duração, gancho, QA, custos, Drive, fila, pontos fracos, não verificado).

## Armadilhas conhecidas
- **yuvj420p / faixa "pc"** sai do pipeline e o vídeo não abre no celular → sempre reencodar para yuv420p tv.
- Arquivo > 30 MiB não chega ao celular.
- API do Instagram não fixa comentário; YouTube privado também não → manual.
- TikTok por script pode dar timeout de 30 s → repostar só o TikTok.
- Fila: backup antes; manter indentação; gravar `agendado` no mesmo processo (senão a agenda posta antes); item travado em "postando".
- Disco C: cheio por pastas `remotion-webpack-bundle-*` → limpar.
- Whisper sem memória com muitas sessões → rodar só a transcrição de novo.
- Fontes marcadas CONFERIR não podem ir ao ar sem checagem.
- Push de Git travado por vídeo grande → pesados no Drive, não no repo.
- Link colado com token (`mcp_token`, `fbclid`) → avisar para não compartilhar.
