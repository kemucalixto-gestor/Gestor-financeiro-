# QA e entrega — igreja

## Checklist (antes de dizer "pronto")
- [ ] `ffprobe -v error -show_entries stream=codec_name,pix_fmt,width,height,color_range,r_frame_rate` → H.264 **yuv420p, color_range tv**, AAC 48 kHz, resolução/fps corretos.
- [ ] Loudness e pico no alvo (telão −16 a −18 LUFS; redes −14). Grave controlado, voz inteligível.
- [ ] Música sem parada seca, sem troca perceptível, sem letra sobreposta; SFX baixos.
- [ ] Folha de quadros a cada 2 s **olhada de verdade**: nada escuro demais, estourado, parado ou quadro preto entre cortes.
- [ ] Texto: grande, centralizado, legível, contraste com o fundo, nunca sobre rosto/ação, sai no tempo certo, nada cortado na borda, nada espelhado.
- [ ] Pessoas: cabeça inteira, centralizadas, nome fora do rosto, fotos ocupando a tela, sem laterais escuras.
- [ ] Logo certa (Ministério do Amor, não AMA), sem escrita, no tom da peça.
- [ ] Versículos e termos corretos ("ordenação pastoral"); Caio confere versículos.
- [ ] Marcação técnica **só** na versão ensaio.
- [ ] Loop fecha sem salto (welcome, loop final, loop de cerimônia).
- [ ] Declarar o que **não** foi verificado (ex.: áudio medido, não ouvido).

## Comandos-base
Final para telão:
```bash
ffmpeg -i in.mp4 -vf "scale=in_range=full:out_range=tv,format=yuv420p" \
  -c:v libx264 -profile:v high -crf 18 -preset slow \
  -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart NOME_1080p.mp4
```
Versão celular: `-vf "scale=1280:-2,format=yuv420p" -crf 26 -preset veryfast -b:a 160k` → `NOME_celular.mp4` (≤ 30 MiB).
Rascunho: 540×960 ou 1280×720, `-r 15`, crf 28.

## Versões e nomes
- Iterações: `NOME_vN.mp4`, `PREVIA_N_rascunho_celular.mp4`, `NOME_RASCUNHO_vN`.
- Final aprovado: "dê um nome diferente pra separar bem" → `TITULO__VERSAO_IGREJA__FINAL_DD-MM_1080p.mp4` + `_celular.mp4`.
- Motion: `video/saida/PROJETO_DD-MM_MOTION_vN.mp4` (ex.: `LIDERANCA_10-12_MOTION_v1.mp4`, `AMOR_NEWS_PLANTAO_v5.mp4`).

## Pacote de culto (quando houver banda/ministração)
`1_CULTO_boas-vindas_e_filme_FullHD.mp4` · `2_filme_sem_boas-vindas_FullHD.mp4` · `3_ENSAIO_com-marcacao.mp4` · `4_LOOP_final_FullHD.mp4` (sem som) · áudios isolados (narração, trilha, SFX, master) · `timeline.json` · `GUIA_TECNICO.md` (BPM, tom, ponto de entrada da banda, sugestão de luz).

## Organização de projeto (curta)
`01_ORIGINAIS` (intactos) · `02_AUDITORIA` · `03_ROTEIRO` · `04_NARRACAO` · `05_TRILHA` · `06_SOUND_DESIGN` · `07_TIMELINE` · `08_TEXTOS` · `09_PREVIAS` · `10_EXPORTACAO_FINAL` + `PRIMEIRA_ENTREGA.md` (auditoria, decupagem, timeline por segundo, mapa de sincronia, storyboard dos versículos) antes da voz definitiva e do render.

## Entrega
1. Mandar no chat (versão celular).
2. Drive: Meu Drive → "Vídeos Igreja Cidade do Amor" → subpasta do projeto → **trazer o link**.
3. Commit por versão; vídeos pesados não vão para o Git (travam o push).
4. Lembrar: testar no telão e nas caixas antes do culto; obter permissão escrita de música e imagem.

## Armadilhas conhecidas
- yuvj420p (faixa "pc") não abre no celular → reencodar.
- Arquivo > 30 MiB não chega ao celular.
- Mix ótima no fone/celular estoura no PA → sempre aplicar a receita anti-grave.
- Clipes quadrados de IA → pedir ao Caio versão 16:9 em vez de esticar/desfocar laterais.
- Render final lento para achar correções → usar modo rascunho (`--rapido`, `--trecho`, `--so-audio`).
