---
name: video-motion-igreja
description: Padrões de vídeo e motion da Igreja Cidade do Amor / Ministério do Amor — specs de telão/painel LED, identidade visual (logo, paletas, fontes), linguagem de motion, curtas cinematográficos, áudio para o PA da igreja, narração, música, aprovação e entrega, tudo já validado pelo Caio em produções reais (Welcome, Esteja Inteiro, Quarta Profética, Amor News, Liderança, O Preço da Unção, Ordenação Pastoral, Geografia Bíblica 3D). Use SEMPRE que a tarefa for vídeo, motion, vinheta, abertura/boas-vindas de culto, loop de telão, banner animado, stories/reels da igreja, curta, clipe de ordenação/consagração, vídeo bíblico 3D ou mix de áudio para o culto — mesmo que o pedido não cite a skill.
---

# Vídeo & Motion — Igreja Cidade do Amor / Ministério do Amor

Destilado das sessões reais de motion e vídeo da igreja (nov–dez/2026). Cada regra veio de uma correção, aprovação ou pedido do Caio. **Não reabrir decisões já tomadas.**

Projetos no Mac: `/Users/caiofabio/Documents/Igreja Cidade do Amor/` → `video/<projeto>/`, saídas em `video/saida/`, banners em `docs/banners/`, banco de elementos em `docs/pesquisa_banners/banco_elementos/`. Skill irmã para peças estáticas: `.claude/skills/design-motion/`.

## Referências (ler conforme a tarefa)
- `references/igreja.md` — specs, identidade visual, linguagem de motion, curta cinematográfico, pacote de culto. **Ler sempre.**
- `references/voz-e-audio.md` — narração, música, **áudio para as caixas da igreja**.
- `references/qa-e-entrega.md` — checklist, comandos, versões, Drive.
- `references/rejeitados.md` — tudo que o Caio já reprovou. **Ler sempre.**
- `references/ferramentas.md` — Remotion, HyperFrames, ffmpeg, Blender (3D bíblico).

## 1. Papéis (inegociável)
- **Caio dirige, Claude executa tudo.** Ele aprova, rejeita ou escolhe direção. Só pedir a ele: login, gasto, aprovação, arquivos que só ele tem (clipes de IA, fotos, logo).
- Ele é leigo em computação: português simples, **sempre mostrar imagem/vídeo no chat** (ele vê pelo celular).
- Retorno dele vem com minutagem ("1:33", "38 a 41 s") → responder ponto a ponto.
- Quando pede análise ("como diretor/espectador no telão, o que melhoraria?") → **listar numerado e NÃO alterar** até ele escolher.
- Informar andamento em tarefas longas; ele reclama de demora ("está demorando muito", "?").
- Às vezes ele encerra cedo ("Já está bom… não precisa mexer mais") — respeitar.

## 2. Fluxo padrão
1. Briefing → direção artística (paleta, fontes, referências) → **styleframes**. "Não avance para animação completa antes da validação da direção artística."
2. **Rascunho rápido** (540×960 @15 fps ou 1280×720) — "Antes de render completo, traga rascunhos." Pode ser só um trecho ("faz só os últimos 25 s").
3. Versões numeradas v1…vN com cópia leve no chat.
4. Narração paga só depois do roteiro aprovado.
5. "Aprovada" / "faça o render final" → final 1080p + celular, **com nome distinto**.
6. QA completo (`qa-e-entrega.md`) + "review completo, corrija erros, bugs" quando pedido; crítica por "agente diretor de arte" independente quando pedido.
7. Drive ("Vídeos Igreja Cidade do Amor" → projeto) **com link** + commit por versão (pesados só no Drive).
8. **Teste real no telão e nas caixas da igreja antes do culto.**

## 3. Regras-mãe de estética
- **"Nunca colocar um texto sem um fundo animado com elementos… fica cara de amador."** Sempre camadas e vários elementos em movimento. Nada de "só entrando letra", "cara ChatGPT", "cara de Canva".
- Editorial, sofisticado, **multigeracional** (nem adolescente, nem infantil), grão e textura, luz atmosférica, espaço negativo.
- Transições suaves e motivadas (match cut, máscara, nuvem, dissolve 1 s). **Proibido:** flash branco, glitch, giro, zoom exagerado, slide, confete, neon, 3D metálico, emojis, cruz/pomba clichê, riser/impacto de trailer, fade longo para preto, logo/créditos no fim do vídeo de culto.
- Texto grande, centralizado, legível; nunca sobre rosto ou sobre a ação principal; nunca no mesmo tom do fundo.
- Pessoas (pastores): nunca cabeça cortada, nome nunca sobre o rosto, centralizado, foto ocupando a tela, nunca estática.
- **Logo oficial sem escrita** (casinha + coração na mão), pequena, no tom da peça; coração nunca vermelho puro. Não confundir com a logo do AMA.
- Música carrega a emoção; nunca para seca.

## 4. Áudio — alvos
| Destino | Loudness | Pico |
|---|---|---|
| **Telão / caixas da igreja** | **−16 a −18 LUFS**, grave cortado, médio/agudo realçados | ≤ −1,5 dBTP |
| Stories/Reels da igreja | −14 LUFS | −1,5 dBTP |

"No celular ficou muito bom, mas nas caixas da igreja ficou estourando." Receita completa em `voz-e-audio.md`.

## 5. Entrega — formato base
- H.264 **yuv420p faixa tv (bt709)** + AAC 48 kHz, `+faststart`. Nunca yuvj420p.
- Telão 1920×1080 16:9 · Social 1080×1920 9:16.
- Final sempre em **2 versões**: `_1080p` (crf 18–19) e `_celular` (1280×720, ≤ 30 MiB).

## 6. Ao terminar
Relatório curto: arquivo(s), duração, link do Drive, loudness/pico, o que mudou, **o que não foi verificado** (ex.: "não ouvi, só medi"), pontos fracos. Se o Caio corrigiu algo que não está neste skill, propor acrescentar em `references/rejeitados.md`.
