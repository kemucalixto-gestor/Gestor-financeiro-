# Voz e áudio

## Provedor
- **ElevenLabs API direta, sempre.** Não perguntar qual provedor usar. Vibi só se ElevenLabs indisponível (e então acelerar ~1,18×).
- Chave fica em `.env` do projeto (`motor\.env`). **Nunca exibir, copiar ou commitar.** Conta é compartilhada entre sessões: saldo atrasa, rate limit com várias sessões simultâneas.

## Vozes por projeto
| Projeto | Voz | Modelo | Ajustes |
|---|---|---|---|
| Mundo em Camadas (padrão) | **Will** `CstacWqMhJQlnfLPxRG4` | `eleven_v4` | D-015: stability 0,12 · similarity 0,75 · style 0,65 · speed 1,05 → pós: atempo 1,10 + cortar pausas > 0,35 s (−35 dB) |
| Stickman / longos | Will | **v4 Turbo** + tags de emoção | metade do custo |
| Cliente / homenagem | Will | eleven_v4 | speed 1,0, **sem** 1,10× |
| Série 3D bíblica | Will (tom pastoral) | eleven_v3/v4 | mesmos parâmetros D-015 |
| Curta da igreja (narrador) | **Lucas – Deep & Profound** `GIuLCSVfgJaUuh7hYOY8` | eleven_multilingual_v2 | similarity 0,8; madura, profunda, natural; contemplativa → intensidade profética; pausas; última frase lenta; **não acelerar** |
| Fora de Cena | Raú Ferrero – Firm | eleven_v4 | ou voz clonada do próprio Caio |
| Caramelo | voz fixa da série | — | gerar 1× após "pode gerar" |

Não trocar de voz sem ordem. Voz de narrador de igreja: "não publicitária, não voz de trailer, não teatral".

## Emoção
- **Tags de emoção obrigatórias** (grito, sussurro, suspiro, risada, ênfase). "A narração tá sem emoção… você não colocou as tags, né?"
- Frases-chave podem pedir "voz bem forte e com a frase escrita na tela".

## Fluxo de crédito
1. Roteiro aprovado.
2. Teste de 1 frase → "voz aprovada".
3. Corpo gerado **uma vez** (script que nunca sobrescreve arquivo existente).
4. Transcrição (faster-whisper medium int8 → `palavras.json`, `transcricao.txt`) para conferir pronúncia e gerar legenda.
5. Registrar gasto de créditos no `andamento.md`.
- Se o Caio já disse "Aprovado / Voz autorizada" (ou é lote delegado), **não perguntar de novo** — ele se irrita.
- Se ele recusar regravar ("não precisa, apenas equalizar"), resolver na mix.

## Pronúncia — conferir na transcrição
"para" vs "pra" (voz troca), siglas ("CPF" → "cê pê éfe"), estrangeirismos (Pix, token, Tchernóbil), artigos extras. Declarar que a conferência foi por transcrição, não por escuta.

## Loudness por destino
- Redes: **−14 LUFS, −1,5 dBTP**, loudnorm 2 passadas. Voz ≥ 20 dB acima do pior efeito.
- Longo YouTube: −14 a −16 LUFS; trilha ~20 dB abaixo da fala.
- Igreja/PA: −16 a −18 LUFS, sem loudnorm achatando, EQ anti-grave (receita em `igreja.md`).

## Trilha e SFX
- Música sempre presente em peça emocional; nunca parar seca (descer lentamente).
- Whoosh discreto em corte de 0,4–0,5 s (VMC); "tuk/plug" em entrada de informação (motion igreja). Nada de whoosh genérico/impacto de trailer em peça emocional.
- Fontes: própria, licenciada, autorizada pelo Caio ou CC0/CC BY com créditos. Avisar risco de silenciamento no Instagram para música comercial.
