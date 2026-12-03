# Estudo do acervo — como fazer e manter

## Objetivo
Antes de criar, conhecer tudo o que a igreja já produziu: estilo, fundos, tipografia, layouts, paletas, convenções e erros. O resultado vive em `dna-visual.md`, `fundos.md` e no catálogo (`assets/acervo/catalogo-estudo.json`).

## Onde está o acervo (Google Drive)
- PSDs: ~150+ arquivos (2022–2026). Os de 2025–2026 são grandes (100 MB–1,7 GB) e são os mais ricos em elementos.
- Finais: PNGs ~4–5 MB com nomes `<Série>-LED-…`, `…-SOCIAL-…`, `…-Contador-…`.
- O mesmo Drive mistura arquivos de outros negócios (ex.: loja). Filtre por séries da igreja.

## Limites técnicos (importante)
- Conector Google Drive desta sessão: **máximo 10 MB por arquivo**. Dá para estudar todos os PNGs finais e os PSDs pequenos (2022–2023). **Não** dá para os PSDs grandes.
- PSDs grandes → rodar o estudo onde o Drive está sincronizado (computador com Google Drive para Desktop ou exportação local), com os mesmos scripts.

## Procedimento
1. **Inventário**: listar PSDs e finais (busca no Drive por mimeType e pelas séries). Registrar id, nome, série, ano, tamanho.
2. **Lote de finais**: baixar e nomear `AAAA-MM_serie_FORMATO.png` numa pasta; rodar
   `python3 scripts/estudo_acervo.py <pasta> <saida>` → métricas + folhas de contato.
3. **Análise visual**: olhar as folhas de contato e cada peça marcante; classificar layout (L1–L5), família de fundo (F1–F6), tipografia, paleta, tratamento de foto, erros.
4. **PSDs → memória**: `python3 scripts/memoria_acervo.py <pasta-PSDs> <Memoria-Acervo> --limite 10` (ver memoria-acervo.md) — cataloga toda camada, exporta fundos/texturas/luzes/elementos sem duplicar e grava receitas e fontes. Alternativa rápida para um PSD só: rodar o mesmo script numa pasta de PSDs — ele lista camadas e exporta candidatas a fundo para `<saida>/fundos/`. Revisar visualmente, descartar o que for foto de pessoa ou cor lisa, catalogar o resto em `fundos.md` §4.
5. **Síntese**: atualizar `dna-visual.md` (o que mudou, novas assinaturas, novos erros) e `aprendizados.md`.
6. **Manutenção**: a cada mês, estudar as peças novas (incremental). O estudo nunca termina — ele acompanha a igreja.

## Status
- 2026-12-03 (rodada 1): 18 finais (amostra 2022–2026) + 1 PSD pequeno. Símbolo extraído de uma peça.
- 2026-12-03 (rodada 2): pasta oficial "MINSTERIO DO AMOR" mapeada (ver drive.md). Estudados: Banco de Elementos inteiro (LEIAME, 6 paletas, 41 fontes, 279 pins), 12 finais de 2026, 2 PSDs pequenos (molde Live com box PIX/QR; 70×40 com logo Celebração 4 anos), 3 fotos de pregadores + 1 foto de evento, **logo oficial** (substituiu o símbolo extraído). Total estudado: 30 finais.
- Bloqueios: PSDs de 30 MB a 2,3 GB (≈95% do acervo de PSD) não passam pelo conector (limite 10 MB); imagens do Pinterest bloqueadas pela rede desta sessão (o `LEIAME.md` resume os pins).
- Próximos: (1) PSDs grandes via computador com Drive sincronizado — começar por `Gradients LED.psd` (1,5 GB), `Conferência Sonhos.psd`, `Quartas Proféticas ABR.psd`, `Manhã com Deus ABR.psd`; alternativa: parceira Canva `separate-image-layers` sobre os PNGs finais; (2) rodar `analisar_foto.py --led` nos ~110 pregadores e gerar ranking "melhor foto por pessoa"; (3) catalogar as ≈90 fotos de `SONHOS 2026/FOTOS` como fundos F1.
- 2026-12-03: motor da memória criado e testado (`memoria_acervo.py` + `memoria_combinar.py`) nos 3 PSDs pequenos — já extrai receitas e fontes reais (Montserrat, Italianno, Druk, Neue Haas Display, Myriad). Falta rodar nos ≈200 PSDs grandes onde o Drive está sincronizado.
